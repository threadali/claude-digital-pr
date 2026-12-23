"""Check that this repo installs and reads cleanly. Standard library only.

Run from anywhere:  python scripts/validate.py
Exit code 0 means every check passed.
"""
import json
import py_compile
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PUNCT = re.compile(r"[:;\u2014\u2013]| - ")
errors = []


def fail(msg):
    errors.append(msg)


def rel(path):
    return path.relative_to(ROOT).as_posix()


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(path):
    """Return the top level frontmatter keys as a dict, plus the body."""
    text = read(path)
    if not text.startswith("---\n"):
        fail(f"{rel(path)}: no frontmatter")
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        fail(f"{rel(path)}: frontmatter is not closed")
        return {}, text
    meta = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip()
    return meta, text[end + 4:]


def check_manifests():
    plugin = json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))
    market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    for key in ("name", "description", "version", "license"):
        if not plugin.get(key):
            fail(f"plugin.json: missing {key}")
    for key in ("name", "owner", "plugins"):
        if not market.get(key):
            fail(f"marketplace.json: missing {key}")
    names = [p.get("name") for p in market.get("plugins", [])]
    if plugin.get("name") not in names:
        fail("marketplace.json: the plugin in plugin.json is not listed")
    for entry in market.get("plugins", []):
        if entry.get("name") == plugin.get("name") and entry.get("version") != plugin.get("version"):
            fail("marketplace.json: version differs from plugin.json")
        if isinstance(entry.get("source"), str) and not entry["source"].startswith("./"):
            fail(f"marketplace.json: {entry.get('name')} source must start with ./")
    return plugin.get("name", "")


def check_description(where, desc):
    if len(desc) < 80:
        fail(f"{where}: description is missing or too short")
    if len(desc) > 1024:
        fail(f"{where}: description is over 1024 characters")
    if "Use " not in desc:
        fail(f"{where}: description does not say when to use it")
    if PUNCT.search(desc):
        fail(f"{where}: description has a colon, semicolon or dash")


def check_skills():
    names = []
    for folder in sorted((ROOT / "skills").iterdir()):
        if not folder.is_dir():
            continue
        skill = folder / "SKILL.md"
        if not skill.exists():
            fail(f"skills/{folder.name}: no SKILL.md")
            continue
        meta, body = frontmatter(skill)
        if meta.get("name") != folder.name:
            fail(f"skills/{folder.name}: name {meta.get('name')!r} does not match the folder")
        if not NAME_RE.match(folder.name) or len(folder.name) > 64:
            fail(f"skills/{folder.name}: name must be lowercase words joined by hyphens, 64 characters at most")
        check_description(f"skills/{folder.name}", meta.get("description", ""))
        for heading in ("## Output format", "## Limits", "## Related skills"):
            if heading not in body:
                fail(f"skills/{folder.name}: no {heading[3:]} section")
        for ref in set(re.findall(r"`((?:references|scripts|assets)/[^`\s]+)`", body)):
            if not (folder / ref).exists():
                fail(f"skills/{folder.name}: missing file {ref}")
        for ref in set(re.findall(r"python (scripts/\S+\.py)", body)):
            if not (folder / ref).exists() and "pitch_check.py" not in ref:
                fail(f"skills/{folder.name}: command names a missing script {ref}")
        evals = folder / "evals" / "evals.json"
        triggers = folder / "evals" / "triggers.json"
        if not evals.exists():
            fail(f"skills/{folder.name}: no evals/evals.json")
        else:
            data = json.loads(read(evals))
            if data.get("skill_name") != folder.name or not data.get("evals"):
                fail(f"skills/{folder.name}: evals.json is empty or names another skill")
        if not triggers.exists():
            fail(f"skills/{folder.name}: no evals/triggers.json")
        else:
            data = json.loads(read(triggers))
            if len(data.get("should_trigger", [])) < 5 or len(data.get("should_not_trigger", [])) < 3:
                fail(f"skills/{folder.name}: triggers.json needs 5 phrases that trigger and 3 that do not")
        names.append(folder.name)
    return names


def check_agents():
    names = []
    folder = ROOT / "agents"
    for path in sorted(folder.glob("*.md")) if folder.exists() else []:
        meta, _ = frontmatter(path)
        if meta.get("name") != path.stem:
            fail(f"agents/{path.name}: name does not match the file name")
        check_description(f"agents/{path.name}", meta.get("description", "").replace('"', ""))
        if not meta.get("tools"):
            fail(f"agents/{path.name}: no tools line")
        names.append(path.stem)
    return names


def markdown_files():
    out = [ROOT / "README.md"]
    for sub in ("skills", "agents", "docs"):
        if (ROOT / sub).exists():
            out += sorted((ROOT / sub).rglob("*.md"))
    return out


def check_links():
    for path in markdown_files():
        text = re.sub(r"```.*?```", "", read(path), flags=re.S)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            if not (path.parent / target.split("#")[0]).exists():
                fail(f"{rel(path)}: broken link {target}")


def check_names(skills, agents, plugin):
    """Every skill or agent named in backticks must exist."""
    known = set(skills) | set(agents) | {plugin, "claude-skills", "claude-code"}
    for path in markdown_files():
        if "examples" in path.parts:
            continue
        text = re.sub(r"```.*?```", "", read(path), flags=re.S)
        for token in set(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", text)):
            if token not in known:
                fail(f"{rel(path)}: `{token}` is not a skill or agent in this repo")


def prose_lines(text):
    """Yield lines of plain prose: no code, tables, frontmatter, links or raw HTML."""
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        text = text[end + 4:] if end != -1 else text
    in_code = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.lstrip().startswith("|") or line.lstrip().startswith("<"):
            continue
        line = re.sub(r"`[^`]*`", "", line)
        line = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", line)
        line = re.sub(r"https?://\S+", "", line)
        yield line


def check_copy():
    """Public copy uses no colons, semicolons or dashes as punctuation."""
    for path in markdown_files():
        if "examples" in path.parts:
            continue  # example output is shown as produced
        for line in prose_lines(read(path)):
            if PUNCT.search(line):
                fail(f"{rel(path)}: punctuation to reword in: {line.strip()[:70]}")


def check_scripts():
    with tempfile.TemporaryDirectory() as scratch:
        for path in sorted(ROOT.glob("skills/*/scripts/*.py")) + sorted((ROOT / "scripts").glob("*.py")):
            try:
                py_compile.compile(str(path), doraise=True, cfile=str(Path(scratch) / "check.pyc"))
            except py_compile.PyCompileError as err:
                fail(f"{rel(path)}: does not compile. {err.msg.strip().splitlines()[-1]}")


def check_private():
    patterns = [
        (r"[A-Za-z]:[\\/]Users[\\/]", "local path"),
        (r"[\w.+-]+@(?!example\.(?:com|org|net)\b)[\w-]+\.[a-z]{2,}", "email address"),
        (r"\b(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16})\b", "key"),
    ]
    try:
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
    except Exception:
        tracked = []
    for name in filter(None, tracked):
        if name == "STATUS.md" or name.startswith(("OWNER-", "tmp/")) or (name.startswith(".env") and name != ".env.example"):
            fail(f"{name}: owner only or private file is tracked")
        path = ROOT / name
        if path.suffix in (".png", ".jpg", ".gif") or not path.exists() or name == "scripts/validate.py":
            continue
        text = read(path)
        for pattern, label in patterns:
            m = re.search(pattern, text)
            if m and "git@github.com" not in m.group(0):
                fail(f"{name}: {label} found ({m.group(0)[:30]})")


def check_readme(skills, agents):
    readme = read(ROOT / "README.md")
    for name in skills + agents:
        if f"`{name}`" not in readme:
            fail(f"README.md: {name} is not in the README")
    m = re.search(r"skills-(\d+)-", readme)
    if m and int(m.group(1)) != len(skills):
        fail(f"README.md: the skills badge says {m.group(1)} and there are {len(skills)}")
    m = re.search(r"agents-(\d+)-", readme)
    if m and int(m.group(1)) != len(agents):
        fail(f"README.md: the agents badge says {m.group(1)} and there are {len(agents)}")


def main():
    plugin = check_manifests()
    skills = check_skills()
    agents = check_agents()
    check_links()
    check_names(skills, agents, plugin)
    check_copy()
    check_scripts()
    check_private()
    check_readme(skills, agents)
    print(f"skills {len(skills)}, agents {len(agents)}")
    if errors:
        print(f"FAILED with {len(errors)} problem(s)")
        for e in errors:
            print(" -", e)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
