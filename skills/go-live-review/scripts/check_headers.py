#!/usr/bin/env python3
"""Passive check of HTTPS and security headers for one URL.

Usage: python3 check_headers.py https://example.com [more URLs]
Makes one GET per URL (plus one http:// request to test the HTTPS redirect).
Standard library only.
"""
import sys
import urllib.error
import urllib.parse
import urllib.request

CHECKS = {
    "content-security-policy": "A14 CSP",
    "strict-transport-security": "A13 HSTS",
    "x-content-type-options": "A14 nosniff",
    "referrer-policy": "A14 Referrer-Policy",
    "permissions-policy": "A14 Permissions-Policy",
}
UA = {"User-Agent": "go-live-review-header-check/1.1"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetch(url, follow=True):
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(NoRedirect)
    try:
        return opener.open(urllib.request.Request(url, headers=UA), timeout=15)
    except urllib.error.HTTPError as e:
        return e


def check(url):
    print(f"\n== {url}")
    r = fetch(url)
    h = {k.lower(): v for k, v in r.headers.items()}
    print(f"status {r.status if hasattr(r, 'status') else r.code}, final URL {r.geturl()}")

    for name, label in CHECKS.items():
        print(f"{'PASS' if name in h else 'MISS'}  {label}: {h.get(name, '-')[:120]}")

    frame = "x-frame-options" in h or "frame-ancestors" in h.get("content-security-policy", "")
    print(f"{'PASS' if frame else 'MISS'}  A14 clickjacking (X-Frame-Options or frame-ancestors)")

    csp = h.get("content-security-policy", "")
    if "'unsafe-eval'" in csp or ("script-src" in csp and "'unsafe-inline'" in csp.split("script-src", 1)[1].split(";")[0]):
        print("WARN  A14 CSP allows unsafe script execution")

    for c in r.headers.get_all("set-cookie") or []:
        flags = c.lower()
        missing = [f for f in ("secure", "httponly", "samesite") if f not in flags]
        if missing:
            print(f"WARN  D05 cookie {c.split('=')[0]} missing {', '.join(missing)}")

    for leak in ("server", "x-powered-by"):
        if leak in h and any(ch.isdigit() for ch in h[leak]):
            print(f"INFO  A15 {leak} reveals a version: {h[leak]}")

    host = urllib.parse.urlsplit(r.geturl()).netloc
    try:
        plain = fetch(f"http://{host}/", follow=False)
        loc = plain.headers.get("location", "")
        ok = plain.code in (301, 302, 307, 308) and loc.startswith("https://")
        print(f"{'PASS' if ok else 'MISS'}  A13 http:// redirects to https:// ({plain.code} {loc[:80]})")
    except Exception as e:
        print(f"INFO  A13 http:// not reachable ({type(e).__name__}), which is fine if HSTS is preloaded")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for u in sys.argv[1:]:
        check(u if "://" in u else f"https://{u}")
