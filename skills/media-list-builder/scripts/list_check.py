"""Check a media list before anyone pitches from it. Standard library only.

    python scripts/list_check.py assets/sample-media-list.csv
    python scripts/list_check.py list.csv --today 2026-12-26 --months 6

Reads the columns of assets/media-list-template.csv. It counts and compares.
It opens no web page, so it cannot tell whether a person or a piece is real.
Exit code 1 means at least one row must not be pitched yet.
"""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from datetime import date

STATUSES = {"new", "pitched", "followed up", "replied", "covered", "declined", "do not contact"}
TIERS = {"national", "trade", "regional", "independent"}
FREE_MAIL = re.compile(r"@(gmail|googlemail|yahoo|hotmail|outlook|icloud|proton(mail)?|aol)\.", re.I)
GENERIC = re.compile(r"\b(info|news|newsdesk|editor|editorial|press|contact|hello|tips)@", re.I)
NOT_A_PERSON = re.compile(r"\b(editor|team|staff|newsroom|news ?desk|admin|tbc|unknown)\b", re.I)


def day(text):
    try:
        return date.fromisoformat((text or "").strip())
    except ValueError:
        return None


def check_row(row, today, max_days):
    """Return (stops, notes) for one row."""
    get = lambda key: (row.get(key) or "").strip()
    stops, notes = [], []
    name, status = get("name"), get("status").lower()
    if not name:
        stops.append("no name")
    elif NOT_A_PERSON.search(name):
        stops.append(f"'{name}' is a desk or a role, not a person")
    if status == "do not contact":
        stops.append("marked do not contact")
    elif status not in STATUSES:
        notes.append(f"status '{get('status')}' is not one of the seven in use")
    if get("tier").lower() not in TIERS:
        notes.append(f"tier '{get('tier')}' is not one of the four in use")
    dates = []
    for n in "123":
        url, when = get(f"evidence_{n}"), get(f"evidence_{n}_date")
        if url and not url.startswith("http"):
            notes.append(f"evidence {n} is not a web address")
        if url and not when:
            notes.append(f"evidence {n} has no date")
        if when and not day(when):
            notes.append(f"evidence {n} date '{when}' is not written as 2026-12-31")
        if url and day(when):
            if day(when) > today:
                notes.append(f"evidence {n} is dated in the future")
            else:
                dates.append(day(when))
    if not any(get(f"evidence_{n}") for n in "123"):
        stops.append("no evidence")
    elif not dates:
        stops.append("no dated evidence")
    elif (today - max(dates)).days > max_days:
        stops.append(f"newest evidence is {(today - max(dates)).days} days old, find a newer piece or drop the row")
    checked = day(get("verified"))
    if not checked:
        stops.append("not verified")
    elif (today - checked).days > 90:
        notes.append(f"last verified {(today - checked).days} days ago, open the pages again")
    route = get("contact_route")
    if not route:
        stops.append("no contact route")
    else:
        if FREE_MAIL.search(route):
            notes.append("free mail address, use it only if they publish it for work")
        if GENERIC.search(route):
            notes.append("general inbox")
        if not get("contact_source"):
            notes.append("the route has no source, so it may be a guess")
    if len(get("why_this_story").split()) < 5:
        notes.append("why this story is empty or too thin to write a pitch from")
    if not get("time_zone"):
        notes.append("no time zone")
    return stops, notes


def main():
    ap = argparse.ArgumentParser(description="Check a media list CSV.")
    ap.add_argument("csv_file")
    ap.add_argument("--today", help="date to measure from, as 2026-12-31")
    ap.add_argument("--months", type=int, default=6, help="hold a row when its newest evidence is older than this many months. A starting value, default 6")
    args = ap.parse_args()
    today = day(args.today) if args.today else date.today()
    if not today:
        sys.exit("--today must be written as 2026-12-31")
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
    except (OSError, UnicodeDecodeError) as err:
        sys.exit(f"Could not read the list. {err}")
    if not rows:
        sys.exit("The list has no rows.")
    missing = {"outlet", "name", "evidence_1", "status", "verified"} - set(rows[0])
    if missing:
        sys.exit("Missing columns. " + ", ".join(sorted(missing)))

    people, outlets, reasons = defaultdict(list), defaultdict(list), defaultdict(list)
    ready = held = 0
    for n, row in enumerate(rows, start=2):
        stops, notes = check_row(row, today, args.months * 31)
        label = f"Row {n}  {(row.get('name') or 'no name').strip()}, {(row.get('outlet') or 'no outlet').strip()}"
        people[(row.get("name") or "").strip().lower()].append(n)
        if (row.get("status") or "").strip().lower() != "do not contact":
            outlets[(row.get("outlet") or "").strip().lower()].append(n)
        reasons[(row.get("why_this_story") or "").strip().lower()].append(n)
        held, ready = held + bool(stops), ready + (not stops)
        if stops:
            print(f"HOLD  {label}. {'. '.join(stops)}")
        if notes:
            print(f"NOTE  {label}. {'. '.join(notes)}")
    for title, groups in (("Same name", people), ("Same outlet", outlets), ("Same reason word for word", reasons)):
        for key, found in groups.items():
            if key and len(found) > 1:
                print(f"NOTE  {title} on rows {', '.join(map(str, found))}")
    print()
    tiers = Counter((r.get("tier") or "none").strip().lower() for r in rows)
    print("Tiers    " + ", ".join(f"{k} {v}" for k, v in tiers.most_common()))
    print(f"Result   {ready} of {len(rows)} rows can go to a human read, {held} on hold")
    return 1 if held else 0


if __name__ == "__main__":
    sys.exit(main())
