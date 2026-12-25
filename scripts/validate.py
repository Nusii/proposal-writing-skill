#!/usr/bin/env python3
"""Check the skill and the plugin files. Run it before every commit: python3 scripts/validate.py"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "proposal-writing"
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


text = (SKILL / "SKILL.md").read_text()
match = re.match(r"---\n(.*?)\n---\n", text, re.S)
front = match.group(1) if match else ""
check(match, "SKILL.md: missing frontmatter")


def field(pattern):
    found = re.search(pattern, front, re.M)
    return found.group(1) if found else ""


name = field(r"^name: (.+)$")
description = field(r'^description: "(.+)"$')
version = field(r"^  version: (.+)$")
check(name == SKILL.name, f"SKILL.md: name '{name}' doesn't match the folder '{SKILL.name}'")
check(0 < len(description) <= 500, f"SKILL.md: description is {len(description)} characters (1 to 500)")
check(len(text.splitlines()) < 500, "SKILL.md: 500 lines or more")

references = {p.name for p in (SKILL / "references").glob("*.md")}
linked = set(re.findall(r"references/([\w-]+\.md)", text))
check(linked <= references, f"SKILL.md: links to missing files {sorted(linked - references)}")
check(references <= linked, f"references: not linked from SKILL.md {sorted(references - linked)}")

for path in [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]:
    check("—" not in path.read_text(), f"{path.relative_to(ROOT)}: contains an em dash")

versions = {"SKILL.md": version}
for path in [".claude-plugin/plugin.json", ".codex-plugin/plugin.json"]:
    versions[path] = json.loads((ROOT / path).read_text())["version"]
marketplace = ".claude-plugin/marketplace.json"
versions[marketplace] = json.loads((ROOT / marketplace).read_text())["metadata"]["version"]
check(len(set(versions.values())) == 1, f"versions differ: {versions}")

json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
json.loads((SKILL / "evals/evals.json").read_text())

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {name} {version}")
