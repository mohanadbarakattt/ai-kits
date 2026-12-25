"""Reads a site the way a crawler without JavaScript does, and lists what stops it from being found.

  python site.py https://example.com
  python site.py https://example.com --max 100 --json report.json

Only needs Python 3.9+. It only reads pages, one site at a time, and never sends a form. Use it on sites you may test.
"""
import argparse
import gzip
import hashlib
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser

AGENT = "Mozilla/5.0 (compatible; seo-geo-check/1.0)"
SEARCH_BOTS = {"Googlebot": "Google", "Bingbot": "Bing and Copilot", "OAI-SearchBot": "ChatGPT search", "ChatGPT-User": "ChatGPT, when a person asks", "Claude-SearchBot": "Claude search", "Claude-User": "Claude, when a person asks", "PerplexityBot": "Perplexity"}
TRAINING_BOTS = {"GPTBot": "OpenAI training", "ClaudeBot": "Anthropic training", "Google-Extended": "Gemini training", "CCBot": "Common Crawl"}
FIRST, NEXT, LATER = "Fix first", "Fix next", "Nice to have"


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.title, self.meta, self.canonical, self.h1, self.lang = "", {}, [], [], ""
        self.links, self.langs, self.data, self.words, self.no_alt, self.images = [], {}, [], [], 0, 0
        self.inside, self.quiet, self.buffer = [], 0, ""
        self.feed(source)
        self.close()
        self.text = " ".join(" ".join(self.words).split())
        self.count = len(self.text.split())

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "meta" and "content" in a:
            self.meta.setdefault((a.get("name") or a.get("property") or "").lower(), a["content"].strip())
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonical.append(a.get("href", ""))
            if "alternate" in rel and a.get("hreflang"):
                self.langs[a["hreflang"].lower()] = a.get("href", "")
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "img":
            self.images += 1
            self.no_alt += "alt" not in a
        if tag in ("script", "style", "template", "svg", "noscript"):
            self.quiet += 1
        if tag in ("title", "h1") or (tag == "script" and "ld+json" in a.get("type", "")):
            self.inside.append(tag)
            self.buffer = ""

    def handle_endtag(self, tag):
        if tag in ("script", "style", "template", "svg", "noscript") and self.quiet:
            self.quiet -= 1
        if self.inside and self.inside[-1] == tag:
            self.inside.pop()
            text = self.buffer.strip()
            if tag == "title" and not self.title and not self.quiet:
                self.title = " ".join(text.split())
            elif tag == "h1":
                self.h1.append(" ".join(text.split()))
            elif tag == "script":
                self.data.append(text)

    def handle_data(self, data):
        if self.inside:
            self.buffer += data
        if not self.quiet and "title" not in self.inside:
            self.words.append(data)


class Stay(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        return None


def get(url, follow=True, agent=AGENT):
    """Returns status, final address, headers, text and seconds. Status 0 means no answer."""
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(Stay)
    start = time.time()
    try:
        r = opener.open(urllib.request.Request(url, headers={"User-Agent": agent, "Accept-Encoding": "gzip"}), timeout=20)
    except urllib.error.HTTPError as e:
        r = e
    except (OSError, ValueError) as e:
        return 0, url, {}, str(e), time.time() - start
    try:
        body = r.read(6_000_000)
        if r.headers.get("Content-Encoding") == "gzip" or body[:2] == b"\x1f\x8b":
            body = gzip.decompress(body)
    except OSError:
        body = b""
    return r.status if hasattr(r, "status") else r.code, r.geturl(), r.headers, body.decode(r.headers.get_content_charset() or "utf-8", "replace"), time.time() - start


def plain(url):
    p = urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path.rstrip("/") or "/", p.query, ""))


def types(blocks):
    """Kinds of structured data on a page, and whether any block is broken."""
    found, broken = [], 0

    def walk(x):
        if isinstance(x, list):
            [walk(i) for i in x]
        elif isinstance(x, dict):
            t = x.get("@type")
            found.extend(t if isinstance(t, list) else [t] if t else [])
            [walk(v) for v in x.values() if isinstance(v, (dict, list))]
    for b in blocks:
        try:
            walk(json.loads(b))
        except ValueError:
            broken += 1
    return found, broken


def sitemap(url, depth=0):
    status, _, _, text, _ = get(url)
    if status != 200 or "<" not in text:
        return []
    found = [html.unescape(u.strip()) for u in re.findall(r"<loc>\s*(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?\s*</loc>", text, re.S)]
    if "<sitemapindex" in text and depth < 2:
        return [p for child in found[:20] for p in sitemap(child, depth + 1)]
    return found


def check(start, limit=40):
    findings = []

    def add(level, title, why, pages=()):
        findings.append({"level": level, "title": title, "why": why, "pages": sorted(set(pages))})
    status, home, headers, text, _ = get(start if "://" in start else "https://" + start)
    if status != 200:
        raise SystemExit(f"{start} answered {status or text}. Check the address, or whether the site blocks scripts.")
    base = urllib.parse.urlsplit(home)
    root = f"{base.scheme}://{base.netloc}"
    short = lambda u: u[len(root):] or "/" if u.startswith(root) else u

    # Doors: robots.txt, sitemap, https, missing pages
    r_status, _, _, robots, _ = get(root + "/robots.txt")
    rules = urllib.robotparser.RobotFileParser()
    has_robots = r_status == 200 and "<html" not in robots[:500].lower()
    rules.parse(robots.splitlines() if has_robots else [])
    shut = [b for b in SEARCH_BOTS if not rules.can_fetch(b, home)]
    if shut:
        add(FIRST, "robots.txt shuts out " + ", ".join(shut), "They cannot show your pages to people. " + "; ".join(f"{b}: {SEARCH_BOTS[b]}" for b in shut))
    training = {b: rules.can_fetch(b, home) for b in TRAINING_BOTS}
    maps = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", robots) if has_robots else []
    listed = [p for m in (maps or [root + "/sitemap.xml"]) for p in sitemap(m)]
    if not listed:
        add(NEXT, "No sitemap found", "It helps search engines find new and changed pages. Name it in robots.txt.")
    if base.scheme != "https":
        add(FIRST, "The site does not use https", "Browsers warn people, and search engines prefer secure pages.")
    else:
        s, final, *_ = get("http://" + base.netloc)
        if s and not final.startswith("https://"):
            add(FIRST, "http does not move to https", "The same page lives at two addresses.")
    missing = get(root + "/this-page-should-not-exist-4c1f")
    if missing[0] == 200:
        add(FIRST, "Missing pages answer 200 instead of 404", "Search engines may store endless copies of nothing. Send a real 404 status.")

    # Pages, breadth first
    queue, seen, pages, status_of, linked = [plain(home)] + [plain(u) for u in listed if u.startswith(root)], set(), {}, {}, defaultdict(set)
    order = list(dict.fromkeys(queue))
    while order and len(seen) < limit:
        batch = [u for u in order if u not in seen][: min(6, limit - len(seen))]
        if not batch:
            break
        seen.update(batch)
        with ThreadPoolExecutor(6) as pool:
            answers = list(pool.map(get, batch))
        for u, (s, final, h, body, seconds) in zip(batch, answers):
            status_of[u] = s
            if s != 200 or "html" not in h.get("Content-Type", "html"):
                continue
            page = Page(body)
            page.final, page.seconds, page.header_robots = plain(final), seconds, h.get("X-Robots-Tag", "")
            page.mark = hashlib.sha256((page.title + page.text).encode()).hexdigest()
            pages[u] = page
            for href in page.links:
                v = urllib.parse.urljoin(final, href)
                p = urllib.parse.urlsplit(v)
                if p.scheme in ("http", "https") and p.netloc == base.netloc and not re.search(r"\.(png|jpe?g|webp|gif|svg|pdf|zip|mp4|mp3|css|js|xml|txt|ico|json)$", p.path, re.I) and rules.can_fetch("*", v):
                    linked[plain(v)].add(u)
                    order.append(plain(v))
        order = list(dict.fromkeys(u for u in order if u not in seen))
    left = len(order)
    hidden = lambda p: "noindex" in (p.meta.get("robots", "") + p.meta.get("googlebot", "") + p.header_robots).lower()
    open_pages = {u: p for u, p in pages.items() if not hidden(p) and p.final == u}

    # What a reader without JavaScript gets
    marks = Counter(p.mark for p in open_pages.values())
    same = [u for u, p in open_pages.items() if marks[p.mark] > 1]
    empty = [u for u, p in open_pages.items() if p.count < 50]
    if len(same) > 1:
        add(FIRST, f"{len(same)} addresses send exactly the same page", "Each address needs its own title and text in the HTML itself. Common cause: the pages are only drawn by JavaScript.", map(short, same))
    if empty:
        add(FIRST, f"{len(empty)} pages are almost empty without JavaScript", "Google can run JavaScript, but many AI crawlers and link previews do not. Send the text in the HTML.", (f"{short(u)} ({open_pages[u].count} words)" for u in empty))
    wrong = [u for u, p in open_pages.items() if p.canonical and plain(urllib.parse.urljoin(u, p.canonical[0])) != u]
    if wrong:
        add(FIRST, f"{len(wrong)} pages say another address is the real one", "Their canonical link points away, which asks search engines to drop them. Right only for true copies.", (f"{short(u)} -> {open_pages[u].canonical[0]}" for u in wrong))
    if hidden(pages.get(plain(home), Page(""))):
        add(FIRST, "The home page is marked noindex", "Search engines are told to leave it out.")
    bad = {u: s for u, s in status_of.items() if s >= 400 or s == 0}
    if bad:
        add(FIRST if len(bad) > 2 else NEXT, f"{len(bad)} links or sitemap entries lead to an error", "People and crawlers hit a dead end.", (f"{short(u)} ({s or 'no answer'})" + (f", linked from {short(sorted(linked[u])[0])}" if linked[u] else ", in the sitemap") for u, s in bad.items()))
    in_map = {plain(u) for u in listed}
    odd = [u for u in in_map if u in pages and (hidden(pages[u]) or pages[u].final != u)]
    if odd:
        add(NEXT, f"{len(odd)} sitemap pages are hidden or moved", "List only final addresses you want found.", map(short, odd))

    # Each page's own basics
    def each(level, title, why, test):
        hit = [u for u, p in open_pages.items() if test(p)]
        if hit:
            add(level, f"{len(hit)} pages {title}", why, map(short, hit))
    each(NEXT, "have no title", "It is the line people click.", lambda p: not p.title)
    each(NEXT, "have no description", "Search engines then pick any text they like.", lambda p: not p.meta.get("description"))
    each(NEXT, "have no main heading (h1)", "Say what the page is about in one clear heading.", lambda p: not p.h1)
    each(NEXT, "have no canonical link", "It settles which address counts when one page has several.", lambda p: not p.canonical)
    each(NEXT, "have broken structured data", "It is not valid JSON, so it is ignored.", lambda p: types(p.data)[1])
    each(NEXT, "have images with no alt attribute", 'Describe the picture, or use alt="" if it is only decoration.', lambda p: p.no_alt)
    each(NEXT, "took over 2 seconds to answer", "Measured once, from this computer.", lambda p: p.seconds > 2)
    each(LATER, "have a title over 65 characters", "The end is often cut off. Put the important words first.", lambda p: len(p.title) > 65)
    each(LATER, "have no share picture (og:image)", "Links to them look bare in chats and posts.", lambda p: not p.meta.get("og:image"))
    each(LATER, "do not name their language", "Add lang to the html tag.", lambda p: not p.lang)
    for field, get_field in (("title", lambda p: p.title), ("description", lambda p: p.meta.get("description", ""))):
        n = Counter(filter(None, (get_field(p) for p in open_pages.values())))
        twins = [u for u, p in open_pages.items() if n[get_field(p)] > 1 and u not in same]
        if twins:
            add(NEXT, f"{len(twins)} pages share a {field} with another page", "Give each its own.", map(short, twins))
    oneway = [f"{short(u)} -> {lang}: {href}" for u, p in open_pages.items() for lang, href in p.langs.items() if (v := plain(urllib.parse.urljoin(u, href))) in pages and v != u and u not in {plain(urllib.parse.urljoin(v, h)) for h in pages[v].langs.values()}]
    if oneway:
        add(NEXT, "Language links do not point back", "Each language version must name the others, or the links are ignored.", oneway)
    lonely = [u for u in open_pages if u in in_map and not (linked[u] - {u}) and u != plain(home)]
    if lonely:
        add(NEXT, f"{len(lonely)} pages are in the sitemap but no checked page links to them", "Link to them from a related page.", map(short, lonely))
    kinds = Counter(t for p in open_pages.values() for t in set(types(p.data)[0]))
    if not kinds:
        add(LATER, "No structured data", "It tells machines who you are and what a page is. It does not raise a ranking by itself.")
    level = {FIRST: 0, NEXT: 1, LATER: 2}
    findings.sort(key=lambda f: level[f["level"]])
    table = [{"page": short(u), "status": status_of[u], "words": p.count, "title": p.title, "hidden": hidden(p)} for u, p in pages.items()]
    return {"site": root, "checked": len(seen), "not_checked": left, "findings": findings, "pages": table, "structured_data": dict(kinds), "search_bots_let_in": [b for b in SEARCH_BOTS if b not in shut], "training_bots": training}


def show(r):
    more = f", {r['not_checked']} more left out (raise --max)" if r["not_checked"] else ""
    print(f"# {r['site']}\n\n{r['checked']} addresses read without JavaScript{more}.\n")
    last = ""
    for f in r["findings"]:
        if f["level"] != last:
            print(f"{chr(10) if last else ''}## {f['level']}\n")
            last = f["level"]
        print(f"- **{f['title']}.** {f['why']}")
        for p in f["pages"][:6]:
            print(f"  - {p}")
        if len(f["pages"]) > 6:
            print(f"  - and {len(f['pages']) - 6} more")
    if not r["findings"]:
        print("Nothing found by these checks.")
    print("\n## What was read\n\n| Page | Words | Title |\n|---|---|---|")
    for p in r["pages"][:40]:
        print(f"| {p['page']}{' (hidden)' if p['hidden'] else ''} | {p['words']} | {p['title'].replace('|', '/')} |")
    print("\nSearch bots let in by robots.txt: " + (", ".join(r["search_bots_let_in"]) or "none"))
    print("Training bots, your choice: " + ", ".join(f"{b} {'allowed' if ok else 'blocked'}" for b, ok in r["training_bots"].items()))
    print("Structured data: " + (", ".join(f"{k} on {n}" for k, n in r["structured_data"].items()) or "none"))
    print("\nNot checked: rankings, traffic, links from other sites, speed on real phones, firewalls that block bots, wildcards in robots.txt.")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("site")
    p.add_argument("--max", type=int, default=40, help="most addresses to read (default 40)")
    p.add_argument("--json", help="also write everything to this file")
    p.add_argument("--strict", action="store_true", help="exit with an error if anything must be fixed first, for use in CI")
    a = p.parse_args()
    report = check(a.site, a.max)
    show(report)
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
    if a.strict and any(f["level"] == FIRST for f in report["findings"]):
        sys.exit(1)
