"""Check each skill description against the phrases in skills/*/evals/triggers.json.

A word overlap test, standard library only. It scores every description against a phrase a user
might type, weighting rare words more, and checks that the right skill comes out on top with no
tie. Words that follow "Not for" in a description count against it. It is a cheap guard against a
description that lacks the words people use. It is not a substitute for trying the phrase in Claude.

  python scripts/check_triggers.py            summary and failures
  python scripts/check_triggers.py --verbose  every phrase with its top three skills
"""
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STOP = set("""a an and are as at be by can do for from get give has have how i if in is it its me my of on or our
should so that the their them then this to up us we what when which who why will with you your about into
make need want help please write create build find check new some any all more most just now use used when
asked ask not no yes was were been being did does than too very also over under out off per via im i'm we're
don't didn't it's that's there here they these those would could""".split())


MIN_SCORE = 2.0  # below this no skill is counted as triggered
PENALTY = 4.0    # taken off for each word that appears only after "Not for" in a description


def tokens(text):
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower().replace("'", "")):
        if w in STOP or len(w) < 2:
            continue
        for suffix in ("ies", "ing", "es", "s"):
            if w.endswith(suffix) and len(w) - len(suffix) >= 4:
                w = w[: -len(suffix)] + ("y" if suffix == "ies" else "")
                break
        out.append(w)
    return out


def description(skill_md):
    text = skill_md.read_text(encoding="utf-8")
    m = re.search(r"^description:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def main():
    verbose = "--verbose" in sys.argv
    skills = {}
    for folder in sorted((ROOT / "skills").iterdir()):
        if (folder / "SKILL.md").exists():
            wanted, _, unwanted = description(folder / "SKILL.md").partition("Not for")
            toks = tokens(wanted + " " + folder.name.replace("-", " "))
            skills[folder.name] = {"set": set(toks), "pairs": set(zip(toks, toks[1:])),
                                   "not": set(tokens(unwanted)) - set(toks)}
    n = len(skills)
    df = {}
    for s in skills.values():
        for t in s["set"]:
            df[t] = df.get(t, 0) + 1

    def rank(phrase):
        toks = tokens(phrase)
        scores = {}
        for name, s in skills.items():
            score = sum(math.log((n + 1) / (df[t] + 0.5)) for t in set(toks) if t in s["set"])
            score += sum(1.5 for pair in set(zip(toks, toks[1:])) if pair in s["pairs"])
            score -= sum(PENALTY for t in set(toks) if t in s["not"])
            scores[name] = score
        return sorted(scores.items(), key=lambda kv: -kv[1])

    failures, total = [], 0
    for name in skills:
        path = ROOT / "skills" / name / "evals" / "triggers.json"
        if not path.exists():
            failures.append(f"{name}: no evals/triggers.json")
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if len(data.get("should_trigger", [])) < 5 or len(data.get("should_not_trigger", [])) < 3:
            failures.append(f"{name}: needs 5 phrases that trigger and 3 that do not")
        for phrase in data.get("should_trigger", []):
            total += 1
            top = rank(phrase)
            ok = top[0][0] == name and top[0][1] >= MIN_SCORE and (len(top) < 2 or top[1][1] < top[0][1])
            if verbose or not ok:
                line = f"{'ok  ' if ok else 'MISS'} {name:<30} \"{phrase}\" -> " + ", ".join(f"{k} {v:.1f}" for k, v in top[:3])
                (print if ok else failures.append)(line)
        for item in data.get("should_not_trigger", []):
            total += 1
            top = rank(item["phrase"])
            ok = top[0][0] != name or top[0][1] < MIN_SCORE
            if verbose or not ok:
                line = f"{'ok  ' if ok else 'FIRE'} {name:<30} \"{item['phrase']}\" (belongs to {item['goes_to']}) -> " + ", ".join(f"{k} {v:.1f}" for k, v in top[:3])
                (print if ok else failures.append)(line)
    print(f"skills {n}, phrases {total}, failures {len(failures)}")
    for f in failures:
        print(f)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
