#!/usr/bin/env python3
"""Flag color choices that make interfaces look garish or generic.

Scans source files (html, css, scss, jsx, tsx, vue, svelte, swift, kt, xml) for colors and reports:
  ERROR  pure-primary      a pure red, green, blue, yellow, cyan or magenta (#f00, #00ff00, ...)
  ERROR  purple-pink       a gradient that runs from purple to pink or magenta
  ERROR  rainbow-gradient  a gradient with four or more unrelated hue families
  WARN   too-many-hues     more than four chromatic hue families across the files
  WARN   too-many-vivid    more than three vivid colors (high saturation, mid lightness)

Usage: palette_audit.py [--md] [--strict] [paths...]
  --md      also scan markdown files (code blocks in docs)
  --strict  exit non-zero on warnings as well as errors
Exit status: 1 if any error (or any finding with --strict), else 0.
"""
import colorsys, re, sys
from pathlib import Path

EXT = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".js", ".vue", ".svelte", ".swift", ".kt", ".xml"}
SKIP_DIRS = {".git", "node_modules", "dist", "__pycache__", ".build", "build"}
HEX = re.compile(r"#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
RGB = re.compile(r"rgba?\(\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*[, ]\s*(\d{1,3})")
OX = re.compile(r"\b0x(?:[fF]{2})?([0-9a-fA-F]{6})\b")
GRAD = re.compile(r"(?:linear|radial|conic)-gradient\(")


def parse_colors(text):
    """Yield (offset, (r, g, b)) for every color literal found."""
    for m in HEX.finditer(text):
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        yield m.start(), tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    for m in RGB.finditer(text):
        v = tuple(min(255, int(x)) for x in m.groups())
        yield m.start(), v
    for m in OX.finditer(text):
        h = m.group(1)
        yield m.start(), tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hsl(rgb):
    h, l, s = colorsys.rgb_to_hls(*(c / 255 for c in rgb))
    return h * 360, s * 100, l * 100


def chromatic(rgb):
    h, s, l = hsl(rgb)
    return s >= 25 and 8 <= l <= 94


def pure_primary(rgb):
    return all(c in (0, 255) for c in rgb) and 0 < sum(1 for c in rgb if c == 255) < 3


def families(colors):
    hues = sorted(hsl(c)[0] for c in colors if chromatic(c))
    groups, last = 0, None
    for h in hues:
        if last is None or h - last > 25:
            groups += 1
        last = h
    if len(hues) > 1 and groups > 1 and hues[0] + 360 - hues[-1] <= 25:
        groups -= 1  # wrap-around (reds at both ends)
    return groups


def gradient_spans(text):
    for m in GRAD.finditer(text):
        depth, i = 1, m.end()
        while i < len(text) and depth:
            depth += {"(": 1, ")": -1}.get(text[i], 0)
            i += 1
        yield m.start(), text[m.end():i - 1]


def scan(path, findings, all_colors):
    try:
        text = path.read_text(errors="ignore")
    except OSError:
        return
    line_of = lambda off: text.count("\n", 0, off) + 1
    for off, rgb in parse_colors(text):
        all_colors.add(rgb)
        if pure_primary(rgb):
            findings.append(("ERROR", path, line_of(off), "pure-primary",
                             "pure primary color %s; use a tinted or deeper tone from color-palette-recipes" % ("#%02x%02x%02x" % rgb)))
    for off, body in gradient_spans(text):
        cols = [rgb for _, rgb in parse_colors(body) if chromatic(rgb)]
        if len(cols) < 2:
            continue
        hues = [hsl(c)[0] for c in cols]
        purple = any(250 <= h < 300 for h in hues)
        pink = any(300 <= h <= 345 for h in hues)
        if purple and pink:
            findings.append(("ERROR", path, line_of(off), "purple-pink",
                             "purple-to-pink gradient; keep gradients inside one hue family"))
        elif families(cols) >= 4:
            findings.append(("ERROR", path, line_of(off), "rainbow-gradient",
                             "gradient spans four or more hue families"))


def iter_files(paths, md):
    exts = EXT | ({".md"} if md else set())
    for p in paths:
        p = Path(p)
        if p.is_file():
            yield p
        else:
            for f in sorted(p.rglob("*")):
                if f.is_file() and f.suffix.lower() in exts and not (SKIP_DIRS & set(f.parts)):
                    yield f


def main(argv):
    md = "--md" in argv
    strict = "--strict" in argv
    paths = [a for a in argv if not a.startswith("--")] or ["."]
    findings, colors = [], set()
    for f in iter_files(paths, md):
        scan(f, findings, colors)
    n_fam = families(colors)
    if n_fam > 4:
        findings.append(("WARN", Path("(all files)"), 0, "too-many-hues",
                         "%d chromatic hue families; use one accent plus status colors" % n_fam))
    vivid = {c for c in colors if hsl(c)[1] >= 70 and 35 <= hsl(c)[2] <= 65 and not pure_primary(c)}
    if len(vivid) > 3:
        findings.append(("WARN", Path("(all files)"), 0, "too-many-vivid",
                         "%d vivid colors; keep saturated colors to tiny accents" % len(vivid)))
    for sev, p, line, rule, msg in findings:
        loc = "%s:%d" % (p, line) if line else str(p)
        print("%-5s %s [%s] %s" % (sev, loc, rule, msg))
    errors = sum(1 for f in findings if f[0] == "ERROR")
    print("\n%d finding(s), %d error(s)" % (len(findings), errors))
    return 1 if errors or (strict and findings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
