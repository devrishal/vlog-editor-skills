#!/usr/bin/env python3
"""Validate every skills/*/SKILL.md against the Agent Skills spec and check for personal data."""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []

def fail(msg):
    errors.append(msg)

for skill_md in sorted(ROOT.glob("skills/*/SKILL.md")):
    d = skill_md.parent
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        fail(f"{skill_md}: missing YAML frontmatter"); continue
    fm = m.group(1)
    name = re.search(r"^name:\s*\"?([^\"\n]+)\"?\s*$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name: fail(f"{skill_md}: missing name")
    elif name.group(1) != d.name: fail(f"{skill_md}: name '{name.group(1)}' must match folder '{d.name}'")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name.group(1)) or len(name.group(1)) > 64:
        fail(f"{skill_md}: name must be lowercase-hyphenated, <= 64 chars")
    if not desc: fail(f"{skill_md}: missing description")
    elif len(desc.group(1)) > 1024: fail(f"{skill_md}: description > 1024 chars")
    if len(text.splitlines()) > 500: fail(f"{skill_md}: keep SKILL.md under 500 lines; move detail to references/")
    for link in re.findall(r"\]\(([^)#]+)\)", text):
        if not link.startswith("http") and not (d / link).exists():
            fail(f"{skill_md}: broken link {link}")

# Personal-data guard: absolute drive paths and home folders must be placeholders.
pattern = re.compile(r"(?<![\w<])([A-Za-z]:[\\/]|/Users/[^<\s]|/home/[^<\s])")
for f in ROOT.rglob("*"):
    if f.is_file() and f.suffix in {".md", ".yaml", ".yml", ".json"} and ".git" not in f.parts:
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if pattern.search(line):
                fail(f"{f.relative_to(ROOT)}:{i}: absolute path found; use a <PLACEHOLDER>")

if errors:
    print("\n".join(errors)); sys.exit(1)
print("All skills valid.")
