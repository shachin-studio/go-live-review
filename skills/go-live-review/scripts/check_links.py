#!/usr/bin/env python3
"""Polite crawl of one site: broken internal links, titles, descriptions, basics.

Usage: python3 check_links.py https://example.com [--max 150] [--external]
Stays on the same host, waits between requests, and reads at most --max pages.
External links are only checked with --external (one HEAD or GET each).
Standard library only.
"""
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = {"User-Agent": "go-live-review-link-check/1.1"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids, self.title, self.desc, self.h1 = [], set(), "", None, 0
        self.viewport, self.noindex, self._in_title = False, False, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag in ("img", "script", "link") and (a.get("src") or (tag == "link" and a.get("rel") in ("icon", "stylesheet") and a.get("href"))):
            self.links.append(a.get("src") or a.get("href"))
        elif tag == "title":
            self._in_title = True
        elif tag == "h1":
            self.h1 += 1
        elif tag == "meta":
            name = (a.get("name") or "").lower()
            if name == "description":
                self.desc = a.get("content", "")
            elif name == "viewport":
                self.viewport = True
            elif name == "robots" and "noindex" in (a.get("content") or "").lower():
                self.noindex = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data.strip()


def get(url, method="GET"):
    req = urllib.request.Request(url, headers=UA, method=method)
    try:
        r = urllib.request.urlopen(req, timeout=15)
        return r.status, r.headers.get("content-type", ""), r.read() if method == "GET" else b""
    except urllib.error.HTTPError as e:
        return e.code, "", b""
    except Exception as e:
        return type(e).__name__, "", b""


def main():
    start = sys.argv[1]
    max_pages = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 150
    host = urllib.parse.urlsplit(start).netloc
    queue, seen, status, pages, external, anchors = [start], set(), {}, {}, set(), []

    while queue and len(pages) < max_pages:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        code, ctype, body = get(url)
        status[url] = code
        if code != 200 or "text/html" not in ctype:
            continue
        p = Page()
        p.feed(body.decode("utf-8", "replace"))
        pages[url] = p
        for href in p.links:
            if href.startswith(("mailto:", "tel:", "javascript:", "data:")):
                continue
            if href.startswith("#"):
                if len(href) > 1 and href[1:] not in p.ids:
                    anchors.append(f"{url} → {href}")
                continue
            full = urllib.parse.urljoin(url, href).split("#")[0]
            if urllib.parse.urlsplit(full).netloc == host:
                if full not in seen:
                    queue.append(full)
            elif full.startswith("http"):
                external.add(full)
        time.sleep(0.3)

    print(f"Crawled {len(pages)} pages on {host}\n")
    broken = {u: c for u, c in status.items() if c != 200 and not (isinstance(c, int) and 300 <= c < 400)}
    print(f"Q03 broken internal URLs: {len(broken)}")
    for u, c in broken.items():
        print(f"  {c}  {u}")
    print(f"Q17 anchors pointing to missing ids: {len(anchors)}")
    for a in anchors[:30]:
        print(f"  {a}")

    titles = {}
    for u, p in pages.items():
        titles.setdefault(p.title, []).append(u)
        problems = []
        if not p.title:
            problems.append("no <title>")
        if not p.desc:
            problems.append("no meta description")
        if p.h1 != 1:
            problems.append(f"{p.h1} h1 tags")
        if not p.viewport:
            problems.append("no viewport meta")
        if p.noindex:
            problems.append("noindex")
        if problems:
            print(f"Q08/Q09/Q18  {u}: {', '.join(problems)}")
    for t, us in titles.items():
        if t and len(us) > 1:
            print(f"Q08 duplicate title '{t[:60]}' on {len(us)} pages")

    code, _, robots = get(urllib.parse.urljoin(start, "/robots.txt"))
    print(f"Q18 /robots.txt: {code}")
    text = robots.decode("utf-8", "replace") if code == 200 else ""
    if any(l.strip().lower() == "disallow: /" for l in text.splitlines()):
        print("Q18 WARNING: robots.txt contains 'Disallow: /'")
    maps = [l.split(":", 1)[1].strip() for l in text.splitlines() if l.lower().startswith("sitemap:")]
    for sm in maps or [urllib.parse.urljoin(start, "/sitemap.xml")]:
        print(f"Q18 sitemap {sm}: {get(sm)[0]}")
    code, _, _ = get(urllib.parse.urljoin(start, "/this-page-should-not-exist-404-check"))
    print(f"Q11 unknown path returns: {code} (should be 404)")

    if "--external" in sys.argv:
        print(f"\nExternal links: {len(external)}")
        for u in sorted(external):
            code, _, _ = get(u, "HEAD")
            if code in (405, 403):
                code, _, _ = get(u)
            if code != 200:
                print(f"  {code}  {u}  (403/429 can mean the site blocks bots; check by hand)")
            time.sleep(0.3)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main()
