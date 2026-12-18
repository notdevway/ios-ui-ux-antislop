#!/usr/bin/env python3
"""WCAG 2.x contrast checker for theme JSON files.

Usage: python3 scripts/contrast_check.py skills/ios-design-intelligence/themes/*.json
Exit code 1 if any required pair fails. Pairs and thresholds are defined below.
"""
import json, sys

def lum(hex_):
    h = hex_.lstrip('#')
    r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

# (foreground token, background token, minimum ratio, why)
PAIRS = [
    ("text", "background", 7.0, "primary text, AAA"),
    ("text", "surface", 4.5, "primary text on cards"),
    ("text", "elevated", 4.5, "primary text on elevated surfaces"),
    ("textSecondary", "background", 4.5, "secondary text"),
    ("textSecondary", "surface", 4.5, "secondary text on cards"),
    ("accent", "background", 4.5, "accent used as text/link"),
    ("accent", "surface", 4.5, "accent text on cards"),
    ("onAccent", "accent", 4.5, "label on filled primary button"),
    ("success", "background", 4.5, "success text"),
    ("warning", "background", 4.5, "warning text"),
    ("error", "background", 4.5, "error text"),
    ("borderStrong", "background", 3.0, "input/control boundary (non-text UI)"),
]

def check(path):
    theme = json.load(open(path))
    failed = 0
    print(f"\n{theme['name']}")
    for mode in ("light", "dark"):
        t = theme[mode]
        for fg, bg, need, why in PAIRS:
            r = ratio(t[fg], t[bg])
            ok = r >= need
            failed += not ok
            print(f"  {mode:5} {fg:13} on {bg:10} {r:5.2f}  need {need:>3}  {'ok  ' if ok else 'FAIL'}  {why}")
    return failed

if __name__ == "__main__":
    total = sum(check(p) for p in sys.argv[1:])
    print(f"\n{'ALL PAIRS PASS' if total == 0 else str(total) + ' PAIR(S) FAIL'}")
    sys.exit(1 if total else 0)
