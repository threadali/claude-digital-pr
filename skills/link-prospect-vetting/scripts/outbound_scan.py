"""Scan a page for the sites it links out to, and flag signs that the site sells links.

Standard library only. Each source is a web address or a saved HTML file.

  python outbound_scan.py https://www.example.com/some-article/
  python outbound_scan.py saved-page.html --site example.com
"""
import argparse
import re
import sys
import urllib.error
import urllib.request
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urlparse

AGENT = "Mozilla/5.0 (compatible; outbound-scan/1.0)"
SKIP = {"script", "style", "noscript", "template", "svg"}
MAX_BYTES = 3_000_000
RISKY = ["casino", "betting", "bet365", "poker", "slots", "gambling", "sportsbook", "payday", "loans",
         "cbd", "vape", "viagra", "cialis", "pills", "pharmacy", "essay writing", "write my essay",
         "escort", "adult", "porn", "crypto", "forex", "replica", "steroid", "weight loss pills"]
SELLING = ["write for us", "sponsored post", "guest post",
           "advertise with us", "submit a guest", "link insertion", "paid post", "become a contributor",
           "submit your article", "advertising rates"]
SOCIAL = ("facebook.com", "twitter.com", "x.com", "linkedin.com", "instagram.com", "youtube.com",
          "pinterest.com", "tiktok.com", "t.me", "wa.me", "whatsapp.com")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text, self.links = [], []
        self._skip, self._link = 0, None

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self._skip += 1
        elif tag == "a":
            d = dict(attrs)
            self._link = {"href": (d.get("href") or "").strip(), "rel": (d.get("rel") or "").lower(), "text": []}

    def handle_endtag(self, tag):
        if tag in SKIP and self._skip:
            self._skip -= 1
        elif tag == "a" and self._link is not None:
            self._link["text"] = " ".join("".join(self._link["text"]).split())
            self.links.append(self._link)
            self._link = None

    def handle_data(self, data):
        if self._skip:
            return
        self.text.append(data)
        if self._link is not None:
            self._link["text"].append(data)


def load(source, timeout):
    if re.match(r"(?i)^https?://", source):
        req = urllib.request.Request(source, headers={"User-Agent": AGENT, "Accept": "text/html,*/*"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(MAX_BYTES)
            charset = resp.headers.get_content_charset() or "utf-8"
        return raw.decode(charset, errors="replace")
    with open(source, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def bare(host):
    return re.sub(r"^www\.", "", (host or "").lower())


def link_type(rel):
    tokens = set(re.split(r"[\s,]+", rel.strip())) if rel else set()
    for name in ("sponsored", "nofollow", "ugc"):
        if name in tokens:
            return name
    return "followed"


def scan(source, site, timeout):
    try:
        html = load(source, timeout)
    except (OSError, urllib.error.URLError, ValueError) as err:
        print(f"{source}\n  Could not read. {str(err)[:70]}\n")
        return
    page = Page()
    page.feed(html)
    own = bare(site or urlparse(source).hostname)
    if not own:
        print(f"{source}\n  Give the site's domain with --site for a saved file.\n")
        return
    text = " ".join("".join(page.text).split())
    word_count = len(re.findall(r"[A-Za-z0-9']+", text))
    external = []
    for l in page.links:
        host = bare(urlparse(l["href"]).hostname) if re.match(r"(?i)^https?://", l["href"]) else ""
        if host and host != own and not host.endswith("." + own) and not own.endswith("." + host):
            external.append({**l, "host": host, "type": link_type(l["rel"])})
    editorial = [l for l in external if not l["host"].endswith(SOCIAL)]
    domains = Counter(l["host"] for l in editorial)
    types = Counter(l["type"] for l in editorial)
    risky = []
    for l in editorial:
        hay = (l["host"] + " " + l["text"]).lower()
        hit = next((r for r in RISKY if re.search(r"(?<![a-z])" + re.escape(r) + r"(?![a-z])", hay)), None)
        if hit:
            risky.append((hit, l))
    selling = [s for s in SELLING if s in text.lower()]
    density = len(editorial) * 1000 / word_count if word_count else 0

    print(source)
    print(f"  Words on the page          {word_count:,}")
    print(f"  Links to other sites       {len(editorial)} to {len(domains)} domains (social links left out)")
    print(f"  How they are marked        " + (", ".join(f"{n} {t}" for t, n in types.most_common()) or "none"))
    print(f"  Links per 1,000 words      {density:.1f}")
    flags = []
    if risky:
        topics = sorted({r for r, _ in risky})
        flags.append(f"FLAG  {len(risky)} link(s) to gambling, loans, pills or similar ({', '.join(topics)}).")
        for hit, l in risky[:5]:
            print(f"  Risky link                 {l['host']}  \"{l['text'][:50]}\"  {l['type']}")
    if selling:
        flags.append("NOTE  The page advertises paid or guest posts (" + ", ".join(selling) + ").")
    if len(editorial) >= 10 and density > 15:
        flags.append(f"NOTE  Heavy outbound linking for the length of the page.")
    if not editorial:
        flags.append("NOTE  No links to other sites on this page. Scan a recent article instead of a home page.")
    for f in flags:
        print("  " + f)
    if risky:
        print("  Verdict                    Likely sells links. Fail unless three other recent posts are clean.")
    elif selling:
        print("  Verdict                    Sells placements. Treat any link from here as paid and check the rest of the list.")
    elif flags:
        print("  Verdict                    Nothing risky found here. Scan three recent posts before deciding.")
    else:
        print("  Verdict                    No warning signs on this page. Scan three recent posts and finish the checklist.")
    if domains:
        print("  Most linked                " + ", ".join(f"{d} ({n})" for d, n in domains.most_common(8)))
    print()


def main():
    ap = argparse.ArgumentParser(description="See who a page links out to before you ask it, write for it or pay it.")
    ap.add_argument("sources", nargs="+", help="web addresses or saved HTML files of recent articles")
    ap.add_argument("--site", help="the site's own domain, needed for saved files")
    ap.add_argument("--timeout", type=int, default=15, help="seconds to wait for each page (default 15)")
    a = ap.parse_args()
    for s in a.sources:
        scan(s, a.site, a.timeout)


if __name__ == "__main__":
    main()
