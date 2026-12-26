"""Check a media pitch, a follow up, a journalist request answer or a link request before it is sent.

Standard library only. The file is plain text. A first line that starts with "Subject:" is read as the subject.

  python pitch_check.py my-pitch.txt
  python pitch_check.py my-answer.txt --kind request
  python pitch_check.py - --kind followup < followup.txt
"""
import argparse
import re
import sys

LIMITS = {"pitch": 200, "followup": 100, "request": 150, "link": 120}
NEEDS_SUBJECT = {"pitch", "followup", "link"}

HYPE = ["revolutionary", "revolutionize", "revolutionise", "game changing", "game-changing", "game changer",
        "disruptive", "groundbreaking", "ground breaking", "cutting edge", "cutting-edge", "world class",
        "world-class", "best in class", "best-in-class", "leading provider", "industry leading",
        "industry-leading", "innovative", "synergy", "state of the art", "state-of-the-art",
        "next generation", "next-generation", "seamless", "robust", "leverage", "excited to announce",
        "thrilled", "delighted to", "proud to announce", "one of a kind", "must read", "must-read"]
FILLER = ["i hope this email finds you well", "hope this finds you well", "hope you are well",
          "hope you're well", "i wanted to reach out", "just reaching out", "just checking in",
          "circling back", "bumping this", "touching base", "as per my last email", "quick question",
          "my name is", "i know you are busy", "i know you're busy", "sorry to bother"]
MASS = ["dear sir", "dear madam", "to whom it may concern", "hi there", "dear editor", "dear journalist",
        "hello team", "dear team", "dear reporter", "hi all", "greetings"]
LINK_ASK = ["dofollow", "do-follow", "do follow", "followed link", "follow link", "backlink",
            "link back to", "link to our", "link to my", "anchor text", "include a link"]
PAYMENT = ["we can pay", "happy to pay", "will pay", "payment", "for a fee", "compensat", "gift card",
           "in exchange", "in return for", "free product", "sponsored post", "paid placement"]
ATTACH = ["attached", "attachment", "see the attached", "i have attached", "i've attached"]
ASK = ["?", "available for", "available to", "happy to send", "can send", "would you", "let me know",
       "interested", "exclusive", "embargo", "can share", "glad to share", "can talk", "is free"]
LINK_REQUEST = ["?", "could replace", "replace the dead link", "could you", "would you", "if you are able",
                "consider", "be a fit", "add the link", "add a link", "update it", "update the link", "add us"]


def find(text, phrases):
    low = text.lower()
    return [p for p in phrases if p in low]


def words(text):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'%.,/-]*", text)


def main():
    ap = argparse.ArgumentParser(description="Check a pitch before it is sent.")
    ap.add_argument("file", help="text file with the pitch, or - to read from standard input")
    ap.add_argument("--kind", choices=sorted(LIMITS), default="pitch",
                    help="pitch (200 words), followup (100), request for a journalist request answer (150), link for a link request (120)")
    ap.add_argument("--limit", type=int, help="word limit, if you want your own")
    ap.add_argument("--strict", action="store_true", help="exit with code 1 when something needs fixing")
    a = ap.parse_args()

    try:
        raw = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    except OSError as err:
        sys.exit(f"Could not read the file. {err}")
    raw = raw.replace("\r\n", "\n").strip()
    if not raw:
        sys.exit("The file is empty.")

    subject = ""
    body = raw
    first = raw.split("\n", 1)
    if first[0].lower().startswith("subject:"):
        subject = first[0].split(":", 1)[1].strip()
        body = first[1].strip() if len(first) > 1 else ""

    limit = a.limit or LIMITS[a.kind]
    fixes, notes, passes = [], [], []
    n = len(words(body))

    (passes if n <= limit else fixes).append(f"Length is {n} words. The limit for this kind is {limit}.")

    if a.kind in NEEDS_SUBJECT:
        if not subject:
            fixes.append('No subject line. Put it on the first line as "Subject: ...".')
        else:
            sw = len(words(subject))
            if sw > 10 or len(subject) > 70:
                fixes.append(f"Subject is {sw} words and {len(subject)} characters. Keep it to 10 words and 70 characters.")
            else:
                passes.append(f"Subject is {sw} words and {len(subject)} characters.")
            if re.match(r"(?i)\s*(re|fw|fwd)\s*:", subject) and a.kind != "followup":
                fixes.append("Subject starts with Re or Fwd on a first email. That reads as a trick.")
            if subject.isupper() or "!" in subject:
                fixes.append("Subject is in capitals or has an exclamation mark.")
            if a.kind == "pitch" and not re.search(r"\d", subject):
                notes.append("Subject has no number. A figure lets the journalist judge the story at a glance.")

    hype = find(raw, HYPE)
    if hype:
        fixes.append("Hype words to cut. " + ", ".join(hype) + ".")
    filler = find(raw, FILLER)
    if filler:
        fixes.append("Filler to cut. " + ", ".join(filler) + ".")
    mass = [m for m in find(body[:80], MASS)]
    if mass:
        fixes.append("Opens like a mass email. " + ", ".join(mass) + ". Use the person's name.")
    left = re.findall(r"\[[^\]]{1,40}\]|\{\{[^}]{1,40}\}\}", raw)
    if left:
        fixes.append("Placeholders still in the text. " + ", ".join(left[:6]) + ".")

    asks = find(raw, LINK_ASK)
    if asks and a.kind in ("pitch", "followup", "request"):
        fixes.append("Asks for a link. " + ", ".join(asks) + ". Never ask a journalist for a link in a pitch.")
    elif a.kind == "link" and find(raw, ["dofollow", "do-follow", "do follow", "anchor text"]):
        fixes.append("Asks for a followed link or names the anchor text. Ask for the link and leave the wording to them.")
    pay = find(raw, PAYMENT)
    if pay:
        fixes.append("Offers something in return. " + ", ".join(pay) + ". That turns a request into a paid link.")
    if a.kind in ("pitch", "link") and find(raw, ATTACH):
        fixes.append("Mentions an attachment. Link to the material on the first email.")
    if "!" in body:
        notes.append(f"{body.count('!')} exclamation mark(s) in the body.")

    urls = re.findall(r"https?://\S+", raw)
    if a.kind == "pitch":
        if not urls:
            notes.append("No link to the proof. Add the page with the method or the data.")
        elif len(urls) > 3:
            fixes.append(f"{len(urls)} links. Keep it to one or two.")
        else:
            passes.append(f"{len(urls)} link(s) to supporting material.")
        opening = " ".join(words(body)[:70])
        if re.search(r"\d", opening):
            passes.append("A figure appears in the opening lines.")
        else:
            fixes.append("No figure in the first 70 words. Lead with the finding and its number.")
    if a.kind == "request" and not re.search(r"\d", body):
        notes.append("No number anywhere. One specific figure or example from real experience makes an answer usable.")

    paras = [p for p in re.split(r"\n\s*\n", body) if p.strip()]
    start = paras[1] if len(paras) > 1 and len(words(paras[0])) <= 4 else (paras[0] if paras else "")
    start = re.sub(r"^(hi|hello|dear)\s+[^,\n]*,\s*", "", start.strip(), flags=re.I)
    if a.kind != "request" and re.match(r"(?i)(we|our|i am|i'm|my company|my name)\b", start):
        fixes.append("Opens with you or the company. Open with their work or with the finding.")
    longest = max((len(words(p)) for p in paras), default=0)
    if longest > 70:
        notes.append(f"One paragraph runs to {longest} words. Break it up.")
    if a.kind == "pitch":
        (passes if find(raw, ASK) else fixes).append(
            "A clear ask or offer is present." if find(raw, ASK) else "No clear ask. Say what you are offering. An interview, the full data, an exclusive.")
    elif a.kind == "link":
        (passes if find(raw, LINK_REQUEST) else fixes).append(
            "A clear request is present." if find(raw, LINK_REQUEST) else "No clear request. Say the one thing you would like them to do.")

    for label, items in (("PASS", passes), ("NOTE", notes), ("FIX ", fixes)):
        for item in items:
            print(f"{label}  {item}")
    print()
    if fixes:
        print(f"Verdict  Fix {len(fixes)} thing(s) before sending.")
    else:
        print("Verdict  Ready for a human read. Check the facts and the name, then send.")
    if a.strict and fixes:
        sys.exit(1)


if __name__ == "__main__":
    main()
