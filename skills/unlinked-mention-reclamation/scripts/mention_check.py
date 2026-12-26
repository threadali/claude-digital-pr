"""Check pages for a brand mention and for a link to your site, and say which are worth a request.

Standard library only. Each source is a web address or a saved HTML file.

  python mention_check.py --brand "Brightside Kitchens" --domain example.com page.html
  python mention_check.py --brand "Brightside" --domain example.com --list pages.txt --csv result.csv
"""
import argparse
import csv
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urlparse

AGENT = "Mozilla/5.0 (compatible; mention-check/1.0)"
SKIP = {"script", "style", "noscript", "template", "svg"}
MAX_BYTES = 3_000_000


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
        elif tag in ("p", "br", "div", "li", "h1", "h2", "h3", "h4", "td", "blockquote"):
            self.text.append("\n")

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


def link_type(rel):
    tokens = set(re.split(r"[\s,]+", rel.strip())) if rel else set()
    for name in ("sponsored", "nofollow", "ugc"):
        if name in tokens:
            return name
    return "followed"


def on_domain(href, domain):
    host = (urlparse(href if "//" in href else "//" + href).hostname or "").lower()
    return host == domain or host.endswith("." + domain)


def check(source, brands, domain, timeout):
    row = {"source": source, "mentions": 0, "links": 0, "link_type": "", "anchor": "", "link_url": "", "context": ""}
    try:
        html = load(source, timeout)
    except (OSError, urllib.error.URLError, ValueError) as err:
        row["verdict"] = f"Could not read. {str(err)[:60]}"
        return row
    page = Page()
    try:
        page.feed(html)
    except Exception as err:  # a broken page should not stop the run
        row["verdict"] = f"Could not parse. {str(err)[:60]}"
        return row
    text = re.sub(r"[ \t\r\f\v]+", " ", "".join(page.text))
    for brand in brands:
        for m in re.finditer(r"(?<!\w)" + r"\s+".join(map(re.escape, brand.split())) + r"(?!\w)", text, re.I):
            row["mentions"] += 1
            if not row["context"]:
                start = max(text.rfind("\n", 0, m.start()), text.rfind(". ", 0, m.start())) + 1
                ends = [e for e in (text.find("\n", m.end()), text.find(". ", m.end())) if e != -1]
                end = min(ends) + 1 if ends else len(text)
                row["context"] = " ".join(text[start:end].split())[:220]
    ours = [l for l in page.links if l["href"] and on_domain(l["href"], domain)]
    row["links"] = len(ours)
    if ours:
        types = sorted({link_type(l["rel"]) for l in ours})
        row["link_type"] = " and ".join(types)
        row["anchor"] = " | ".join(l["text"] or "(image or empty)" for l in ours[:3])
        row["link_url"] = " | ".join(l["href"] for l in ours[:3])
        if "followed" in types:
            row["verdict"] = "Linked. Nothing to ask."
        else:
            row["verdict"] = "Linked and marked " + row["link_type"] + ". Leave it. Never ask for that to change."
    elif row["mentions"]:
        row["verdict"] = "Mention with no link. Worth a polite request."
    else:
        row["verdict"] = "No mention found in the page source. Open it by hand."
    return row


def main():
    ap = argparse.ArgumentParser(description="Find brand mentions that carry no link.")
    ap.add_argument("sources", nargs="*", help="web addresses or saved HTML files")
    ap.add_argument("--brand", action="append", required=True, help="brand name as written (repeat for other spellings)")
    ap.add_argument("--domain", required=True, help="your domain, such as example.com")
    ap.add_argument("--list", help="a text file with one address or file path per line")
    ap.add_argument("--csv", help="write the full result to this CSV file")
    ap.add_argument("--timeout", type=int, default=15, help="seconds to wait for each page (default 15)")
    a = ap.parse_args()

    sources = list(a.sources)
    if a.list:
        try:
            with open(a.list, encoding="utf-8") as fh:
                sources += [l.strip() for l in fh if l.strip() and not l.startswith("#")]
        except OSError as err:
            sys.exit(f"Could not read the list. {err}")
    if not sources:
        sys.exit("Give at least one web address or file, or a list with --list.")
    domain = re.sub(r"^(https?://)?(www\.)?", "", a.domain.strip().lower()).split("/")[0]

    rows = [check(s, a.brand, domain, a.timeout) for s in sources]
    width = min(48, max(len(r["source"]) for r in rows))
    print(f"{'Source':<{width}}  Mentions  Links  Verdict")
    for r in rows:
        name = r["source"] if len(r["source"]) <= width else "..." + r["source"][-(width - 3):]
        print(f"{name:<{width}}  {r['mentions']:>8}  {r['links']:>5}  {r['verdict']}")
        if r["verdict"].startswith("Mention with no link") and r["context"]:
            print(f"{'':<{width}}  Where     \"{r['context']}\"")
    ask = sum(r["verdict"].startswith("Mention with no link") for r in rows)
    linked = sum(r["verdict"].startswith("Linked") for r in rows)
    print()
    print(f"Pages checked {len(rows)}. Worth a request {ask}. Already linked {linked}. Other {len(rows) - ask - linked}.")
    if a.csv:
        fields = ["source", "mentions", "links", "link_type", "anchor", "link_url", "verdict", "context"]
        with open(a.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        print(f"Full result written to {a.csv}")


if __name__ == "__main__":
    main()
