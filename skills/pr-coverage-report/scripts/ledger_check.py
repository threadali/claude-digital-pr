"""Check a coverage and link ledger (CSV) for gaps and contradictions before you report from it.

Standard library only. It reads the file and changes nothing. Row numbers match the lines in a spreadsheet,
so the first row under the header is row 2.

  python ledger_check.py ledger.csv --domain example.com
  python ledger_check.py ledger.csv --domain example.com --start 2026-10-01 --end 2026-12-31 --strict
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from datetime import date
from urllib.parse import parse_qsl, urlparse

LIVE = {"live", "placed", "covered", "published"}
STATUSES = LIVE | {"contacted", "followed up", "follow-up", "followup", "replied", "declined", "no answer", "no reply"}
NO_LINK = {"none", "no link", "unlinked", "mention", "unlinked mention"}
LINK_TYPES = NO_LINK | {"followed", "nofollow", "sponsored", "ugc"}
TIERS = {"national", "trade", "regional", "independent"}
TRACKING = ("utm_", "fbclid", "gclid")


def host(url):
    try:
        name = urlparse(url if "//" in url else "//" + url).hostname or ""
    except ValueError:
        return ""
    return re.sub(r"^www\.", "", name.lower())


def page_key(url):
    """The same page, whatever the scheme, www, trailing slash or tracking code."""
    p = urlparse(url if "//" in url else "//" + url)
    query = "&".join(f"{k}={v}" for k, v in sorted(parse_qsl(p.query)) if not k.lower().startswith(TRACKING))
    return host(url) + (p.path.rstrip("/") or "/") + ("?" + query if query else "")


def as_date(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def main():
    ap = argparse.ArgumentParser(description="Check a coverage and link ledger before reporting from it.")
    ap.add_argument("ledger", help="the ledger as a CSV file")
    ap.add_argument("--domain", default="", help="your domain, such as example.com")
    ap.add_argument("--start", help="first day of the period, as year-month-day")
    ap.add_argument("--end", help="last day of the period, as year-month-day")
    ap.add_argument("--strict", action="store_true", help="exit with code 1 when something needs fixing")
    a = ap.parse_args()

    limits = {}
    for name in ("start", "end"):
        text = getattr(a, name)
        limits[name] = as_date(text) if text else None
        if text and not limits[name]:
            sys.exit(f"--{name} must be a date such as 2026-10-01.")
    domain = re.sub(r"^(https?://)?(www\.)?", "", a.domain.lower()).split("/")[0]

    try:
        with open(a.ledger, encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            rows = []
            for r in reader:
                clean = {k.strip().lower().replace(" ", "_"): (v or "").strip()
                         for k, v in r.items() if isinstance(k, str)}
                if any(clean.values()):
                    rows.append((reader.line_num, clean))
    except (OSError, UnicodeDecodeError) as err:
        sys.exit(f"Could not read the ledger. {err}")
    if not rows:
        sys.exit("The ledger has no rows.")

    fixes, notes = defaultdict(list), defaultdict(list)
    seen = defaultdict(list)
    columns = set(rows[0][1])
    today = date.today()
    live_count = 0

    for n, r in rows:
        status = r.get("status", "").lower()
        live = status in LIVE or ("status" not in columns and bool(r.get("url")))
        link = r.get("link_type", "").lower()
        target, url = r.get("target_url", ""), r.get("url", "")
        when = as_date(r.get("date", ""))

        if "date" in columns and not when:
            fixes["Date missing or not written as year-month-day"].append(n)
        if when and live and when > today:
            fixes["Marked live with a date in the future"].append(n)
        if when and ((limits["start"] and when < limits["start"]) or (limits["end"] and when > limits["end"])):
            notes["Outside the reporting period"].append(n)
        if not r.get("outlet"):
            fixes["No outlet name"].append(n)
        if "status" in columns and status not in STATUSES:
            fixes["Status is empty or not one of the known words"].append(n)
        if not live:
            if url:
                notes["Has the address of a piece and is not marked live"].append(n)
            continue

        live_count += 1
        if not url:
            fixes["Marked live with no address to prove it"].append(n)
        else:
            seen[page_key(url)].append(n)
            if domain and (host(url) == domain or host(url).endswith("." + domain)):
                fixes["Coverage address is on your own site"].append(n)
        if "link_type" in columns and link not in LINK_TYPES:
            fixes["Link type is empty or unknown. Open the piece and look"].append(n)
        if link in LINK_TYPES - NO_LINK:
            if not target:
                fixes["Has a link and no target page"].append(n)
            elif domain and host(target) != domain and not host(target).endswith("." + domain):
                fixes["Target page is not on your site"].append(n)
            if "anchor" in columns and not r.get("anchor"):
                notes["Has a link and no link text. Fine for an image link, so say so in the notes"].append(n)
        elif link in NO_LINK and (target or r.get("anchor")):
            fixes["Marked as no link and yet has a target page or link text"].append(n)
        if "tier" in columns and r.get("tier", "").lower() not in TIERS:
            notes["Tier is empty or not national, trade, regional or independent"].append(n)

        cost_text = r.get("cost", "")
        cost = re.sub(r"[^\d.]", "", cost_text)
        paid_word = "paid" in (r.get("tactic", "") + " " + r.get("type", "")).lower()
        if cost_text and not re.fullmatch(r"\d+(\.\d+)?", cost):
            fixes["Cost is not a number"].append(n)
        else:
            amount = float(cost) if cost else 0
            if paid_word and not amount:
                fixes["Called paid and has no cost"].append(n)
            if (amount or paid_word) and link in {"followed", "ugc"}:
                fixes["Paid and not marked sponsored or nofollow"].append(n)
            if amount and not paid_word:
                notes["Has a cost and is not called paid. Say what the money was for"].append(n)

    for numbers in seen.values():
        if len(numbers) > 1:
            fixes["The same piece is counted more than once"].extend(numbers)

    print(f"Rows {len(rows)}, live {live_count}")
    for label, found in (("FIX ", fixes), ("NOTE", notes)):
        for text, numbers in found.items():
            shown = ", ".join(str(x) for x in numbers[:12]) + (" and more" if len(numbers) > 12 else "")
            print(f"{label}  {text}. {len(numbers)} row(s), {shown}.")
    print()
    if fixes:
        print(f"Verdict  Fix {len(fixes)} kind(s) of problem before reporting.")
    else:
        print("Verdict  The ledger is consistent. Now open the live pieces, because this script did not.")
    if a.strict and fixes:
        sys.exit(1)


if __name__ == "__main__":
    main()
