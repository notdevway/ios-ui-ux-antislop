#!/usr/bin/env python3
"""Keep the ten screen rules identical everywhere.

Canonical source: skills/ui-screen-rules/SKILL.md (between the ten-rules markers).
Targets: .claude/CLAUDE.md and templates/CLAUDE.md (same markers).

Usage: python3 scripts/sync_rules.py          # write targets
       python3 scripts/sync_rules.py --check  # exit 1 if any target is out of date
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = "<!-- ten-rules:start -->", "<!-- ten-rules:end -->"
PATTERN = re.compile(re.escape(START) + r"(.*?)" + re.escape(END), re.S)
SRC = ROOT / "skills/ui-screen-rules/SKILL.md"
TARGETS = [ROOT / ".claude/CLAUDE.md", ROOT / "templates/CLAUDE.md"]

def body(text):
    m = PATTERN.search(text)
    return None if m is None else m.group(1).strip()

rules = body(SRC.read_text())
if not rules:
    sys.exit("canonical rules block not found or empty in " + str(SRC))

check = "--check" in sys.argv
stale = []
for t in TARGETS:
    text = t.read_text()
    current = body(text)
    if current is None:
        sys.exit(f"{t}: markers missing")
    if current != rules:
        stale.append(t)
        if not check:
            t.write_text(PATTERN.sub(lambda _m: f"{START}\n{rules}\n{END}", text, count=1))

if check:
    for t in stale: print("OUT OF SYNC:", t.relative_to(ROOT))
    sys.exit(1 if stale else 0)
print("updated:" if stale else "already in sync:", [str(t.relative_to(ROOT)) for t in (stale or TARGETS)])
