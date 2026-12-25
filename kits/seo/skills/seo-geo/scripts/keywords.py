"""Collects the searches people really make about a subject, from the free suggestion boxes of Google, YouTube, Bing and DuckDuckGo.

  python keywords.py "web design company" "شركة تصميم مواقع" --country eg -o keywords.csv
  python keywords.py "dog trainer" --country us --deep --volumes "Keyword Stats.csv"

Only needs Python 3.9+. It prints a table, and writes every phrase to the CSV. The "signal" is NOT a search volume: it says how
readily the suggestion boxes offer a phrase. For real numbers add a Google Keyword Planner or Search Console export with --volumes.
"""
import argparse
import csv
import io
import json
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date

WORDS = {  # what is typed around each phrase, and the words that give away what the person wants
    "en": {
        "around": ["{} price", "{} cost", "{} services", "{} company", "{} for", "{} near me", "{} vs", "{} free", "best {}", "how to {}", "what is {}", "how much {}", "why {}", "is {}"],
        "letters": "abcdefghijklmnopqrstuvwxyz",
        "buy": "price prices pricing cost costs quote hire buy order company companies agency agencies service services consultant near quotes package packages shop",
        "compare": "best top vs versus alternative alternatives review reviews compare comparison cheapest reddit",
        "learn": "how what why when who which guide tutorial example examples meaning definition learn course is are can does ideas",
        "study": "course courses tutorial tutorials beginners learn meaning definition examples example guide explained template model",
        "job": "salary salaries job jobs career careers internship vacancy vacancies",
        "free": "free cracked download apk template templates",
        "skip": "a an the in on of for to and or with at by from my your i me",
    },
    "ar": {
        "around": ["سعر {}", "أسعار {}", "تكلفة {}", "أفضل {}", "{} في", "{} مجاني", "كيف {}", "ما هو {}", "هل {}", "{} بالذكاء الاصطناعي"],
        "letters": "ابتجحخدرزسشصطعغفقكلمنهوي",
        "buy": "سعر أسعار اسعار تكلفة شركة شركات خدمة خدمات عرض حجز شراء مكتب متجر باقات",
        "compare": "أفضل افضل احسن أحسن مقارنة مقابل بديل بدائل تقييم",
        "learn": "كيف كيفية ما ماذا لماذا هل متى شرح تعلم معنى مثال أمثلة دورة طريقة",
        "study": "شرح تعلم دورة كورس معنى مثال أمثلة للمبتدئين",
        "job": "راتب رواتب وظيفة وظائف توظيف تدريب",
        "free": "مجاني مجانا مجانًا تحميل تنزيل قالب قوالب",
        "skip": "في من على الى إلى عن مع و او أو",
    },
}
ENGINES = {
    "Google": lambda q, l, c: f"https://suggestqueries.google.com/complete/search?client=chrome&hl={l}&gl={c}&q={q}",
    "YouTube": lambda q, l, c: f"https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl={l}&gl={c}&q={q}",
    "Bing": lambda q, l, c: f"https://api.bing.com/osjson.aspx?market={l}-{c.upper()}&query={q}",
    "DuckDuckGo": lambda q, l, c: f"https://duckduckgo.com/ac/?type=list&kl={c}-{l}&q={q}",
}


def language(text):
    return "ar" if re.search(r"[\u0600-\u06ff]", text) else "en"


def clean(text):
    return re.sub(r"\s+", " ", re.sub(r"[\u064b-\u0652\u200e\u200f]", "", text)).strip().lower()


def read(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (keyword research script)"})
    with urllib.request.urlopen(request, timeout=12) as r:
        return r.read().decode(r.headers.get_content_charset() or "utf-8", "replace")


class Collector:
    """Asks politely: a few at a time, a short rest between, and it stops asking an engine that refuses."""

    def __init__(self, country, lang=None, fetch=read, rest=0.12):
        self.country, self.lang, self.fetch, self.rest = country, lang, fetch, rest
        self.found, self.refused, self.failed, self.asked, self.lock = {}, set(), {}, 0, threading.Lock()

    def ask(self, job):
        engine, query, seed, direct = job
        if engine in self.refused:
            return
        lang = self.lang or language(seed)
        try:
            data = json.loads(self.fetch(ENGINES[engine](urllib.parse.quote(query), lang, self.country)))
            phrases = data[1]
            kinds = data[4].get("google:suggesttype", []) if len(data) > 4 and isinstance(data[4], dict) else []
        except urllib.error.HTTPError as e:
            with self.lock:
                self.failed[engine] = self.failed.get(engine, 0) + 1
                if e.code in (403, 429):
                    self.refused.add(engine)
            return
        except (OSError, ValueError, IndexError, KeyError):
            with self.lock:
                self.failed[engine] = self.failed.get(engine, 0) + 1
            return
        with self.lock:
            self.asked += 1
            for place, phrase in enumerate(phrases):
                if place < len(kinds) and kinds[place] == "NAVIGATION":
                    continue
                phrase = clean(phrase)
                if not phrase or phrase.startswith("http"):
                    continue
                row = self.found.setdefault(phrase, {"phrase": phrase, "seed": seed, "engines": set(), "direct": set(), "best": 99, "times": 0})
                row["engines"].add(engine)
                row["best"], row["times"] = min(row["best"], place + 1), row["times"] + 1
                if direct:
                    row["direct"].add(engine)
        time.sleep(self.rest)

    def run(self, seeds, deep=False):
        jobs = []
        for seed in map(clean, seeds):
            words = WORDS.get(self.lang or language(seed), {"around": [], "letters": ""})
            jobs += [(e, seed, seed, True) for e in ENGINES]
            jobs += [(e, p.format(seed), seed, False) for p in words["around"] for e in ("Google", "Bing")]
            if deep:
                jobs += [("Google", f"{seed} {letter}", seed, False) for letter in words["letters"]]
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(self.ask, jobs))
        return list(self.found.values())


def intent(phrase):
    tokens = set(phrase.split())
    words = WORDS[language(phrase)]
    for kind in ("job", "free", "study", "compare", "buy", "learn"):
        if tokens & set(words[kind].split()):
            return "learn" if kind == "study" else kind
    return "unclear"


def signal(row):
    """0 to 100. Offered for the plain phrase counts most, then how many engines offer it, how high, how often."""
    return min(100, 14 * len(row["direct"]) + 7 * len(row["engines"]) + max(0, 11 - row["best"]) + min(6, row["times"]))


def core(phrase):
    words = WORDS[language(phrase)]
    drop = set(" ".join(words[k] for k in ("skip", "buy", "compare", "learn", "free")).split())
    root = lambda w: w[2:] if language(w) == "ar" and w.startswith("ال") and len(w) > 4 else w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w
    kept = {root(w) for w in phrase.split() if w not in drop}
    return kept or {root(w) for w in phrase.split()}


def group(rows):
    """Phrases that ask for the same thing belong on one page."""
    groups = []
    for row in rows:
        mine = core(row["phrase"])
        for g in groups:
            same_wish = row["intent"] == g["intent"] or "unclear" in (row["intent"], g["intent"])
            if same_wish and len(mine & g["core"]) / len(mine | g["core"]) >= 0.75:
                row["page"] = g["name"]
                break
        else:
            groups.append({"name": row["phrase"], "core": mine, "intent": row["intent"]})
            row["page"] = row["phrase"]
    return groups


def number(text):
    m = re.search(r"\d[\d,.\s]*", str(text or ""))
    if not m:
        return None
    return int(float(re.sub(r"[,\s]", "", m[0]).rstrip(".") or 0))


def volumes(path):
    """Reads a Google Keyword Planner or Search Console export. Returns (kind, {phrase: number})."""
    raw = open(path, "rb").read()
    text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig", "replace")
    lines = text.splitlines()
    names = {"keyword": "monthly searches", "top queries": "impressions", "query": "impressions"}
    for i, line in enumerate(lines):
        head = [h.strip().lower() for h in next(csv.reader([line], delimiter="\t" if "\t" in line else ","), [])]
        key = next((h for h in head if h in names), None)
        value = next((h for h in head if h.startswith("avg. monthly searches") or h == "impressions"), None)
        if key and value:
            rows = csv.reader(io.StringIO("\n".join(lines[i + 1:])), delimiter="\t" if "\t" in line else ",")
            k, v = head.index(key), head.index(value)
            return names[key], {clean(r[k]): number(r[v]) for r in rows if len(r) > max(k, v) and number(r[v]) is not None}
    raise SystemExit(f"{path}: no keyword and number columns found. Export from Google Keyword Planner or Search Console as CSV.")


def topic(name, lang, fetch=read):
    """Interest in a subject over two years, from Wikipedia's public page views. For direction only."""
    today = date.today()
    first, last = f"{today.year - 2}{today.month:02}0100", f"{today.year}{today.month:02}0100"
    base, span = "https://wikimedia.org/api/rest_v1/metrics/pageviews", f"monthly/{first}/{last}"
    views = [i["views"] for i in json.loads(fetch(f"{base}/per-article/{lang}.wikipedia/all-access/user/{urllib.parse.quote(name.replace(' ', '_'), safe='')}/{span}"))["items"]]
    if len(views) < 24:
        return f"{name}: only {len(views)} months of Wikipedia views, not enough to compare"
    change = lambda v: sum(v[-12:]) / max(1, sum(v[-24:-12])) - 1
    whole = [i["views"] for i in json.loads(fetch(f"{base}/aggregate/{lang}.wikipedia/all-access/user/{span}"))["items"]]
    return f"{name}: {sum(views[-12:]):,} Wikipedia views in the last 12 months, {change(views):+.0%} on the 12 before. All of {lang}.wikipedia: {change(whole):+.0%}. Judge the difference between the two"


def main(argv=None, fetch=read):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("phrases", nargs="+", help="what you sell or write about, in the words a customer would use")
    p.add_argument("--country", default="us", help="two letters, such as eg, ae, gb (default us)")
    p.add_argument("--lang", help="two letters; found from the phrase for English and Arabic")
    p.add_argument("--deep", action="store_true", help="also try every letter after each phrase (about 25 more requests each)")
    p.add_argument("--volumes", help="CSV export from Google Keyword Planner or Search Console")
    p.add_argument("--topic", action="append", default=[], help="a Wikipedia article title, to see if interest is rising")
    p.add_argument("--top", type=int, default=40, help="rows to print")
    p.add_argument("-o", "--out", default="keywords.csv")
    a = p.parse_args(argv)
    if len(a.phrases) > 12:
        p.error("give at most 12 phrases at a time, to stay polite to the free services")
    c = Collector(a.country.lower(), a.lang, fetch)
    rows = c.run(a.phrases, a.deep)
    if not rows:
        raise SystemExit(f"No suggestions came back. Failed requests: {c.failed or 'none'}. Try shorter, more common phrases, or later.")
    kind, numbers = volumes(a.volumes) if a.volumes else ("", {})
    for r in rows:
        r.update(intent=intent(r["phrase"]), signal=signal(r), number=numbers.get(r["phrase"]))
    rows.sort(key=lambda r: (-(r["number"] if r["number"] is not None else -1), -r["signal"], r["phrase"]))
    pages = group(rows)
    with open(a.out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["phrase", "page", "wants", "signal (not volume)", kind or "volume (unknown)", "engines", "found from"])
        safe = lambda s: "'" + s if s[:1] in "=+-@" else s
        for r in rows:
            w.writerow([safe(r["phrase"]), safe(r["page"]), r["intent"], r["signal"], "" if r["number"] is None else r["number"], " ".join(sorted(r["engines"])), safe(r["seed"])])
    print(f"{len(rows)} phrases in {len(pages)} page ideas, {a.country.upper()}, {date.today()}. All of them: {a.out}")
    print(f"Signal is how readily suggestion boxes offer a phrase. It is not a search volume.{f' Numbers are {kind} from your export.' if kind else ' No volumes: none were given.'}\n")
    print(f"| Phrase | Wants | Signal | {kind.capitalize() or 'Volume'} | Engines |\n|---|---|---|---|---|")
    for r in rows[: a.top]:
        print(f"| {r['phrase'].replace('|', '/')} | {r['intent']} | {r['signal']} | {'unknown' if r['number'] is None else format(r['number'], ',')} | {len(r['engines'])} of {len(ENGINES)} |")
    for t in a.topic:
        try:
            print("\n" + topic(t, a.lang or language(t), fetch))
        except (OSError, ValueError, KeyError):
            print(f"\n{t}: no Wikipedia article with exactly this title")
    if c.failed:
        print("\nIncomplete: " + ", ".join(f"{e} failed {n} times{' and was left alone' if e in c.refused else ''}" for e, n in c.failed.items()))
    return rows


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    main()
