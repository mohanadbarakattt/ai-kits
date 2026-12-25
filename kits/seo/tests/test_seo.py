"""python -m unittest discover tests. No internet needed: the tests run their own small site and fake suggestion boxes."""
import contextlib
import io
import json
import sys
import tempfile
import threading
import unittest
import urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, str(next(Path(__file__).resolve().parents[1].glob("skills/seo-geo/scripts"))))
import keywords  # noqa: E402
import importlib.util  # noqa: E402

spec = importlib.util.spec_from_file_location("site_check", Path(keywords.__file__).with_name("site.py"))
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)

TEXT = "We train dogs in small groups and tell you the price first. " * 8


def page(path, title, body=TEXT, head="", h1="Dogs"):
    return f'<!doctype html><html lang="en"><head><title>{title}</title><meta name="description" content="About {title}"><meta property="og:image" content="/a.png"><link rel="canonical" href="{{root}}{path}">{head}</head><body><h1>{h1}</h1><p>{body}</p><a href="/">Home</a><a href="/classes">Classes</a></body></html>'


@contextlib.contextmanager
def serve(pages, missing=404):
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            root = f"http://127.0.0.1:{self.server.server_port}"
            body = pages.get(self.path)
            self.send_response(200 if body is not None else missing)
            self.send_header("Content-Type", "text/plain" if self.path.endswith(".txt") else "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write((pages["/"] if body is None and missing == 200 else body or "gone").replace("{root}", root).encode())

        def log_message(self, *a):
            pass
    server = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()


GOOD = {"/": page("/", "Dog school"), "/classes": page("/classes", "Puppy classes", TEXT + "Classes last an hour."), "/robots.txt": "User-agent: *\nAllow: /\nSitemap: {root}/sitemap.xml", "/sitemap.xml": "<urlset><url><loc>{root}/</loc></url><url><loc>{root}/classes</loc></url></urlset>"}


class Site(unittest.TestCase):
    def titles(self, pages, **k):
        with serve(pages, **k) as root:
            r = site.check(root)
        return r, {f["title"]: f for f in r["findings"]}

    def test_a_good_site_only_hears_about_https(self):
        r, t = self.titles(GOOD)
        self.assertEqual([f["title"] for f in r["findings"] if f["level"] != site.LATER], ["The site does not use https"])
        self.assertEqual(r["checked"], 2)

    def test_a_javascript_shell_is_caught(self):
        shell = '<html><head><title>App</title><link rel="canonical" href="{root}/"></head><body><div id="root"></div><script>var a = "many words that a person never sees"</script></body></html>'
        r, t = self.titles({"/": shell, "/classes": shell, "/about": shell, "/sitemap.xml": "<urlset><loc>{root}/classes</loc><loc>{root}/about</loc></urlset>"}, missing=200)
        for start in ("3 addresses send exactly", "3 pages are almost empty", "2 pages say another address", "Missing pages answer 200"):
            self.assertTrue(any(k.startswith(start) and f["level"] == site.FIRST for k, f in t.items()), start)

    def test_blocked_search_bots_are_a_fault_and_training_bots_a_choice(self):
        r, t = self.titles({**GOOD, "/robots.txt": "User-agent: OAI-SearchBot\nDisallow: /\n\nUser-agent: GPTBot\nDisallow: /"})
        self.assertIn("robots.txt shuts out OAI-SearchBot", t)
        self.assertFalse(r["training_bots"]["GPTBot"])
        self.assertFalse(any("GPTBot" in k for k in t))

    def test_dead_links_and_one_way_languages(self):
        r, t = self.titles({**GOOD, "/": page("/", "Dog school", TEXT + '<a href="/gone">x</a>', '<link rel="alternate" hreflang="ar" href="{root}/classes">')})
        self.assertIn("1 links or sitemap entries lead to an error", t)
        self.assertIn("linked from /", t["1 links or sitemap entries lead to an error"]["pages"][0])
        self.assertIn("Language links do not point back", t)

    def test_broken_structured_data(self):
        r, t = self.titles({**GOOD, "/": page("/", "Dog school", head='<script type="application/ld+json">{"@type": "Organization",}</script>'), "/classes": page("/classes", "Puppy classes", TEXT + "One.", '<script type="application/ld+json">{"@graph": [{"@type": "Product"}]}</script>')})
        self.assertIn("1 pages have broken structured data", t)
        self.assertEqual(r["structured_data"], {"Product": 1})


def fake(url):
    if "duckduckgo" in url:
        raise urllib.error.HTTPError(url, 429, "slow down", {}, None)
    if "client=chrome" in url:
        return json.dumps(["q", ["dog trainer price", "dog trainer salary", "http://dogs.example", "best dog trainer"], [], [], {"google:suggesttype": ["QUERY", "QUERY", "NAVIGATION", "QUERY"]}])
    return json.dumps(["q", ["Dog  Trainer price"]])


class Keywords(unittest.TestCase):
    def run_it(self, *extra, fetch=fake):
        out = Path(tempfile.mkdtemp()) / "k.csv"
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            rows = keywords.main(["dog trainer", "--country", "gb", "-o", str(out), *extra], fetch)
        return {r["phrase"]: r for r in rows}, said.getvalue(), out.read_text("utf-8-sig")

    def test_joins_engines_and_admits_what_failed(self):
        rows, said, saved = self.run_it()
        self.assertEqual(set(rows), {"dog trainer price", "dog trainer salary", "best dog trainer"})
        self.assertEqual(rows["dog trainer price"]["engines"], {"Google", "YouTube", "Bing"})
        self.assertGreater(rows["dog trainer price"]["signal"], rows["best dog trainer"]["signal"])
        self.assertIn("DuckDuckGo failed", said)
        self.assertIn("not a search volume", said)
        self.assertIn("unknown", said)

    def test_what_people_want(self):
        for phrase, want in {"dog trainer price": "buy", "dog trainer salary": "job", "best dog trainer": "compare", "how to train a dog": "learn", "dog trainer course price": "learn", "سعر تصميم موقع": "buy", "كيف اصمم موقع": "learn", "راتب مصمم مواقع": "job", "dog trainer": "unclear"}.items():
            self.assertEqual(keywords.intent(phrase), want, phrase)

    def test_same_wish_same_page(self):
        rows = [{"phrase": p, "intent": keywords.intent(p)} for p in ("web design company egypt", "web design companies in egypt", "web design company dubai", "web design salary egypt")]
        keywords.group(rows)
        self.assertEqual([r["page"] for r in rows], ["web design company egypt", "web design company egypt", "web design company dubai", "web design salary egypt"])

    def test_reads_both_google_exports(self):
        folder = Path(tempfile.mkdtemp())
        planner, console = folder / "planner.csv", folder / "Queries.csv"
        planner.write_bytes("Keyword Stats\nJan 1\nKeyword\tCurrency\tAvg. monthly searches\ndog trainer price\tGBP\t1,300\n".encode("utf-16"))
        console.write_text("Top queries,Clicks,Impressions,CTR,Position\nDog trainer price,4,210,1.9%,8.2\n", "utf-8")
        self.assertEqual(keywords.volumes(planner), ("monthly searches", {"dog trainer price": 1300}))
        self.assertEqual(keywords.volumes(console), ("impressions", {"dog trainer price": 210}))
        rows, said, saved = self.run_it("--volumes", str(planner))
        self.assertEqual(rows["dog trainer price"]["number"], 1300)
        self.assertIn("1,300", said)

    def test_nothing_found_is_an_error_not_an_empty_success(self):
        def down(url):
            raise OSError("offline")
        with self.assertRaises(SystemExit) as e:
            self.run_it(fetch=down)
        self.assertIn("Failed requests", str(e.exception))


if __name__ == "__main__":
    unittest.main()
