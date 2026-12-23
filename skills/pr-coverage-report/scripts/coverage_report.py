"""Turn a coverage and link ledger (CSV) into a summary you can report from.

Standard library only. Column names are matched without regard to case. Needed: outlet or url. Used when present:
date, tier, campaign, tactic, target_url, link_type, anchor, status, cost.

  python coverage_report.py ledger.csv --brand "Brightside Kitchens" --domain example.com
  python coverage_report.py ledger.csv --brand Brightside --domain example.com --keyword "kitchen fitters sheffield"
"""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from urllib.parse import urlparse

LIVE = {"live", "placed", "covered", "published"}
CONTACTED = LIVE | {"contacted", "followed up", "follow-up", "followup", "replied", "declined", "no answer", "no reply"}
REPLIED = LIVE | {"replied", "declined"}
NO_LINK = {"", "none", "no link", "unlinked", "mention", "unlinked mention"}
GENERIC = {"here", "click here", "this", "website", "site", "read more", "source", "the study", "study",
           "this study", "report", "the report", "this report", "research", "the research", "data",
           "the data", "this guide", "guide", "link", "online", "more", "learn more", "according to", "found"}


def norm(value):
    return (value or "").strip()


def host(url):
    h = (urlparse(url if "//" in url else "//" + url).hostname or "").lower()
    return re.sub(r"^www\.", "", h)


def path(url):
    p = urlparse(url if "//" in url else "//" + url)
    return (p.path or "/") if p.hostname else (url or "(none given)")


def classify(anchor, brands, domain, keywords):
    a = anchor.lower().strip()
    if not a:
        return "empty or image"
    if any(b.lower() in a for b in brands):
        return "brand"
    if a.startswith(("http", "www.")) or (domain and domain in a):
        return "plain address"
    if a in keywords:
        return "exact keyword"
    if any(k in a for k in keywords):
        return "phrase with keyword"
    if a in GENERIC:
        return "generic"
    return "other phrase"


def share(n, total):
    return f"{100 * n / total:.0f}%" if total else "0%"


def line(label, value):
    print(f"{label:<27}{value}")


def spread(counter):
    return ", ".join(f"{k} {v}" for k, v in counter.most_common()) or "none recorded"


def main():
    ap = argparse.ArgumentParser(description="Summarise a coverage and link ledger.")
    ap.add_argument("ledger", help="the ledger as a CSV file")
    ap.add_argument("--brand", action="append", default=[], help="brand name, for sorting link text (repeat for other spellings)")
    ap.add_argument("--domain", default="", help="your domain, such as example.com")
    ap.add_argument("--keyword", action="append", default=[], help="a commercial keyword to watch for in link text (repeat)")
    a = ap.parse_args()

    try:
        with open(a.ledger, encoding="utf-8-sig", newline="") as fh:
            rows = [{norm(k).lower().replace(" ", "_"): norm(v) for k, v in r.items() if k} for r in csv.DictReader(fh)]
    except OSError as err:
        sys.exit(f"Could not read the ledger. {err}")
    rows = [r for r in rows if any(r.values())]
    if not rows:
        sys.exit("The ledger has no rows.")
    if not ({"outlet", "url"} & set(rows[0])):
        sys.exit("The ledger needs an outlet column or a url column. See the template in assets.")

    domain = re.sub(r"^(https?://)?(www\.)?", "", a.domain.lower()).split("/")[0]
    keywords = [k.lower().strip() for k in a.keyword]
    has_status = any(r.get("status") for r in rows)
    live = [r for r in rows if (r.get("status", "").lower() in LIVE) or (not has_status and (r.get("url") or r.get("outlet")))]
    dates = sorted(r["date"] for r in rows if re.match(r"\d{4}-\d{2}-\d{2}", r.get("date", "")))

    line("Ledger", f"{len(rows)} rows" + (f", {dates[0]} to {dates[-1]}" if dates else ""))
    line("Live coverage", f"{len(live)} pieces")
    if not live:
        print("Nothing is marked live yet. Set status to live when a piece is published.")
        return

    line("By tier", spread(Counter((r.get("tier") or "not set").lower() for r in live)))
    kinds = Counter()
    for r in live:
        lt = r.get("link_type", "").lower()
        kinds["no link" if lt in NO_LINK else lt] += 1
    line("By link", spread(kinds))
    linked = [r for r in live if r.get("link_type", "").lower() not in NO_LINK]
    domains = {host(r.get("url", "")) or r.get("outlet", "").lower() for r in linked}
    line("Linking sites", f"{len(domains)} separate sites from {len(linked)} links")
    if kinds["no link"]:
        line("Mentions with no link", f"{kinds['no link']}. Check each one and ask for credit where it fits.")
    if any(r.get("campaign") for r in live):
        line("By campaign", spread(Counter(r.get("campaign") or "not set" for r in live)))
    if any(r.get("tactic") for r in live):
        line("By tactic", spread(Counter(r.get("tactic") or "not set" for r in live)))

    if linked:
        print("Links by target page")
        targets = defaultdict(Counter)
        for r in linked:
            targets[path(r.get("target_url", ""))][r["link_type"].lower()] += 1
        for target, c in sorted(targets.items(), key=lambda t: -sum(t[1].values())):
            n = sum(c.values())
            print(f"  {target:<38}{n} link{'' if n == 1 else 's'} ({c.get('followed', 0)} followed)")

    flags = []
    anchored = [r for r in linked if "anchor" in r]
    if anchored:
        classes = Counter(classify(r["anchor"], a.brand, domain, keywords) for r in anchored)
        total = sum(classes.values())
        print(f"Link text across {total} links")
        for name, n in classes.most_common():
            print(f"  {name:<38}{n}  {share(n, total)}")
        exact = classes.get("exact keyword", 0)
        if total >= 5 and exact / total > 0.15:
            flags.append(f"FLAG  Exact keyword link text is {share(exact, total)} of links. Above 15 percent is a warning sign.")
        elif total >= 5 and exact / total > 0.05:
            flags.append(f"NOTE  Exact keyword link text is {share(exact, total)} of links. The guide is 5 percent or less.")
        phrases = Counter(r["anchor"].lower() for r in anchored
                          if classify(r["anchor"], a.brand, domain, keywords) in ("exact keyword", "phrase with keyword", "other phrase"))
        if phrases and total >= 5:
            top, n = phrases.most_common(1)[0]
            if n / total > 0.30:
                flags.append(f'FLAG  One phrase, "{top}", is the link text on {share(n, total)} of links. Above 30 percent is a warning sign.')
        if not a.brand:
            flags.append("NOTE  No --brand given, so brand link text could not be recognised.")

    paid = []
    for r in live:
        cost = re.sub(r"[^\d.]", "", r.get("cost", ""))
        if cost and float(cost) > 0:
            paid.append((r, float(cost)))
    if paid:
        line("Paid placements", f"{len(paid)}, total {sum(c for _, c in paid):,.0f}")
        for r, _ in paid:
            if r.get("link_type", "").lower() == "followed":
                flags.append(f"FLAG  Paid placement with a followed link at {r.get('outlet') or r.get('url')}. Paid links are marked sponsored.")

    if has_status:
        groups = defaultdict(list)
        for r in rows:
            groups[r.get("campaign") or "all outreach"].append(r.get("status", "").lower())
        shown = False
        for name, statuses in groups.items():
            contacted = sum(s in CONTACTED for s in statuses)
            replied = sum(s in REPLIED for s in statuses)
            placed = sum(s in LIVE for s in statuses)
            if contacted > placed:
                if not shown:
                    print("Outreach funnel")
                    shown = True
                print(f"  {name:<38}contacted {contacted}, replied {replied} ({share(replied, contacted)}), live {placed} ({share(placed, contacted)})")

    if not any(r.get("target_url") for r in linked) and linked:
        flags.append("NOTE  No target_url column. Add it so links can be reported by the page they point to.")
    print()
    for f in flags:
        print(f)
    if not flags:
        print("No flags.")


if __name__ == "__main__":
    main()
