#!/usr/bin/env python3
"""Check every skills/<name>/SKILL.md has valid frontmatter (name matches folder, description present)."""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "skills")
errors = []
for name in sorted(os.listdir(ROOT)):
    path = os.path.join(ROOT, name, "SKILL.md")
    if not os.path.isfile(path):
        continue
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{name}: missing frontmatter")
        continue
    fm = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    fm = {k.strip(): v.strip() for k, v in fm.items()}
    if fm.get("name") != name:
        errors.append(f"{name}: frontmatter name '{fm.get('name')}' != folder")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        errors.append(f"{name}: name must be lowercase letters, digits, hyphens")
    d = fm.get("description", "")
    if not d or len(d) > 1024:
        errors.append(f"{name}: description missing or > 1024 chars")
    print(f"{'OK ' if not any(e.startswith(name) for e in errors) else 'ERR'} {name}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
