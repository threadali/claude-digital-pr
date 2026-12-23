"""Check a press release against the format journalists expect.

Standard library only. The file is plain text or Markdown. The first line with text is read as the headline.

  python release_check.py my-release.txt
  python release_check.py my-release.md --strict
"""
import argparse
import re
import sys

MONTHS = r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
DATE = re.compile(rf"\b{MONTHS}\.?\s+\d{{1,2}},?\s+\d{{4}}\b|\b\d{{1,2}}\s+{MONTHS}\.?,?\s+\d{{4}}\b", re.I)
HYPE = ["revolutionary", "revolutionize", "revolutionise", "game changing", "game-changing", "disruptive",
        "groundbreaking", "cutting edge", "cutting-edge", "world class", "world-class", "best in class",
        "best-in-class", "leading provider", "industry leading", "industry-leading", "innovative",
        "synergy", "state of the art", "state-of-the-art", "next generation", "next-generation",
        "seamless", "robust", "leverage", "unique", "one of a kind", "unparalleled", "best of breed"]
EMPTY_QUOTE = ["thrilled", "excited", "delighted", "proud", "pleased to announce", "honoured", "honored"]
SAID = r"(?:said|says|added|adds|commented|explained|noted)"


def words(text):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'%.,/-]*", text)


def main():
    ap = argparse.ArgumentParser(description="Check a press release before it goes out.")
    ap.add_argument("file", help="text or Markdown file with the release, or - for standard input")
    ap.add_argument("--strict", action="store_true", help="exit with code 1 when something needs fixing")
    a = ap.parse_args()
    try:
        raw = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    except OSError as err:
        sys.exit(f"Could not read the file. {err}")
    raw = raw.replace("\r\n", "\n").strip()
    if not raw:
        sys.exit("The file is empty.")

    lines = [l.strip() for l in raw.split("\n")]
    content = [l for l in lines if l]
    label = re.compile(r"(?i)^(for immediate release|press release|news release|media release|embargoed\b.*)$")
    head_lines = [l for l in content if not label.match(l.strip("#* "))]
    headline = head_lines[0].lstrip("# ").strip("* ") if head_lines else ""
    paras = [p.strip() for p in re.split(r"\n\s*\n", raw) if p.strip()]
    fixes, notes, passes = [], [], []

    hw = len(words(headline))
    if not headline:
        fixes.append("No headline found.")
    elif hw > 16 or len(headline) > 110:
        fixes.append(f"Headline is {hw} words and {len(headline)} characters. Keep it to 16 words and 110 characters.")
    else:
        passes.append(f"Headline is {hw} words and {len(headline)} characters.")
    if headline and (headline.isupper() or "!" in headline):
        fixes.append("Headline is in capitals or has an exclamation mark.")

    date_para = next((i for i, p in enumerate(paras[:6]) if DATE.search(p)), None)
    if date_para is None:
        fixes.append("No dateline. Start the first paragraph with the place and the date.")
        lead = next((p for p in paras[1:] if len(words(p)) > 12), "")
    else:
        passes.append("Dateline found.")
        lead = paras[date_para]
        if len(words(lead)) < 12 and date_para + 1 < len(paras):
            lead = paras[date_para + 1]
    lw = len(words(lead))
    if lead:
        if lw > 50:
            fixes.append(f"The first paragraph is {lw} words. Say who, what, when and where in 50 words or fewer.")
        else:
            passes.append(f"The first paragraph is {lw} words.")

    about = next((i for i, l in enumerate(lines) if re.match(r"(?i)^[#* ]*about\s+\S", l)), None)
    main_text = "\n".join(lines[:about]) if about is not None else raw
    n = len(words(main_text)) - hw
    if n < 250:
        notes.append(f"The release runs to {n} words before the boilerplate. That is short. 300 to 500 is usual.")
    elif n > 650:
        fixes.append(f"The release runs to {n} words before the boilerplate. Cut it to 300 to 500.")
    else:
        passes.append(f"The release runs to {n} words before the boilerplate.")

    quotes = re.findall(r"[\"\u201c]([^\"\u201d]{30,})[\"\u201d]", raw)
    if not quotes:
        fixes.append("No quote found. Add one from a named person who approved it.")
    else:
        if re.search(SAID, raw, re.I):
            passes.append(f"{len(quotes)} quote(s) with a speaker.")
        else:
            fixes.append("A quote has no speaker. Name the person and their role.")
        empty = sorted({w for q in quotes for w in EMPTY_QUOTE if w in q.lower()})
        if empty:
            fixes.append("A quote only says how someone feels (" + ", ".join(empty) + "). Rewrite it to say something a reader can use.")
        if len(quotes) > 3:
            notes.append(f"{len(quotes)} quotes. Two is usually enough.")

    (passes if about is not None else fixes).append(
        "Boilerplate found." if about is not None else 'No boilerplate. End with a short "About" paragraph.')
    contact = re.search(r"(?i)(media|press)\s+(contact|enquiries|inquiries)|^contact\b", raw, re.M)
    reach = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+|\+?\d[\d ()-]{7,}\d", raw)
    if contact and reach:
        passes.append("Media contact with a way to reach them.")
    else:
        fixes.append("No media contact with an email address or phone number.")

    low = raw.lower()
    hype = [h for h in HYPE if h in low]
    if hype:
        fixes.append("Hype words to cut. " + ", ".join(hype) + ".")
    if raw.count("!"):
        fixes.append(f"{raw.count('!')} exclamation mark(s).")
    outside = re.sub(r"[\"\u201c][^\"\u201d]*[\"\u201d]", " ", main_text)
    first_person = re.findall(r"(?i)\b(we|our|us)\b", outside)
    if first_person:
        fixes.append(f"{len(first_person)} use(s) of we, our or us outside a quote. A release is written in the third person.")
    left = re.findall(r"\[[^\]]{1,40}\](?!\()|\bTBC\b|\bXX+\b", raw)
    if left:
        fixes.append("Placeholders still in the text. " + ", ".join(left[:6]) + ".")

    anchors = re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", raw) + [
        (re.sub(r"<[^>]+>", "", t), h) for h, t in re.findall(r"<a[^>]+href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", raw, re.I | re.S)]
    urls = set(re.findall(r"https?://[^\s)\"'>]+", raw))
    if len(urls) > 4:
        fixes.append(f"{len(urls)} links. Keep it to three or fewer.")
    for text, href in anchors:
        host = re.sub(r"^https?://(www\.)?", "", href).split("/")[0]
        brandish = host.split(".")[0].lower()
        t = text.strip().lower()
        if not (t.startswith("http") or host in t or brandish in t.replace(" ", "")):
            notes.append(f'Link text "{text.strip()}" is not the brand name or the plain address. Keyword link text in a release is a pattern Google names as link spam.')
    if not re.search(r"(?m)^\s*(#{3}|-30-|ends|-ends-)\s*$", raw, re.I):
        notes.append("No end mark. A line with ### or ENDS shows where the release stops.")

    for tag, items in (("PASS", passes), ("NOTE", notes), ("FIX ", fixes)):
        for item in items:
            print(f"{tag}  {item}")
    print()
    print(f"Verdict  Fix {len(fixes)} thing(s) before it goes out." if fixes
          else "Verdict  The format holds. Get the facts and the quote approved in writing.")
    if a.strict and fixes:
        sys.exit(1)


if __name__ == "__main__":
    main()
