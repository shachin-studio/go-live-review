#!/usr/bin/env python3
"""Check the skill and plugin files are consistent. Standard library only.

python3 scripts/validate.py              run the checks
python3 scripts/validate.py --build-zip  rebuild go-live-review.zip, then run the checks
"""
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "go-live-review"
ZIP = ROOT / "go-live-review.zip"
SKIP = {"evals", "__pycache__", ".DS_Store"}
errors = []


def fail(msg):
    errors.append(msg)


def skill_files():
    for p in sorted(SKILL.rglob("*")):
        rel = p.relative_to(SKILL)
        if p.is_file() and not SKIP.intersection(rel.parts) and p.suffix != ".pyc":
            yield p, f"go-live-review/{rel.as_posix()}"


def build_zip():
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for p, name in skill_files():
            z.write(p, name)
    print(f"built {ZIP.name}")


def check_frontmatter():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return fail("SKILL.md: no frontmatter")
    fields = dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)
    if fields.get("name") != SKILL.name:
        fail(f"SKILL.md: name should be {SKILL.name}")
    desc = fields.get("description", "")
    if not desc or len(desc) > 1024:
        fail(f"SKILL.md: description must be 1-1024 characters (is {len(desc)})")
    if re.search(r":\s", desc) or "<" in desc:
        fail("SKILL.md: description must not contain ': ' or '<' (breaks YAML or rendering)")
    return text


def check_ids(skill_text):
    ids = []
    for f in sorted((SKILL / "references").glob("[0-9]*.md")):
        ids += re.findall(r"^### ([A-Z]{1,2}\d{2}) ", f.read_text(encoding="utf-8"), re.M)
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        fail(f"duplicate check IDs: {sorted(dupes)}")
    claimed = {int(n) for n in re.findall(r"(\d+) checks", skill_text)}
    if claimed != {len(ids)}:
        fail(f"SKILL.md claims {sorted(claimed)} checks, references have {len(ids)}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if f"{len(ids)} checks" not in readme:
        fail(f"README.md doesn't mention {len(ids)} checks")
    return len(ids)


def check_plugin():
    try:
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    except (OSError, json.JSONDecodeError) as e:
        return fail(f"plugin files: {e}")
    if plugin.get("name") != SKILL.name:
        fail("plugin.json: name should match the skill folder")
    if SKILL.name not in [p.get("name") for p in market.get("plugins", [])]:
        fail("marketplace.json: plugin not listed")
    if not re.fullmatch(r"\d+\.\d+\.\d+", plugin.get("version", "")):
        fail("plugin.json: version must be MAJOR.MINOR.PATCH")


def check_scripts():
    for p in sorted((SKILL / "scripts").glob("*.py")):
        try:
            compile(p.read_text(encoding="utf-8"), str(p), "exec")
        except SyntaxError as e:
            fail(f"{p.name}: line {e.lineno}: {e.msg}")


def check_zip():
    if not ZIP.exists():
        return fail(f"{ZIP.name} missing (run with --build-zip)")
    with zipfile.ZipFile(ZIP) as z:
        packed = {n: z.read(n) for n in z.namelist() if not n.endswith("/")}
    current = {name: p.read_bytes() for p, name in skill_files()}
    if packed != current:
        changed = sorted(set(packed) ^ set(current) | {n for n in packed if n in current and packed[n] != current[n]})
        fail(f"{ZIP.name} is out of date ({', '.join(changed[:5])}); run with --build-zip")


if __name__ == "__main__":
    if "--build-zip" in sys.argv:
        build_zip()
    text = check_frontmatter() or ""
    count = check_ids(text)
    check_plugin()
    check_scripts()
    check_zip()
    if errors:
        print("\n".join(f"FAIL {e}" for e in errors))
        sys.exit(1)
    print(f"PASS: {count} checks, plugin files, scripts and zip are consistent")
