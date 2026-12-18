#!/usr/bin/env python3
"""Heuristic audit for SwiftUI code: fake functionality and design-token violations.

Usage:
  python3 scripts/audit_swift.py Sources/            # audit .swift files
  python3 scripts/audit_swift.py --md skills/        # audit ```swift blocks inside .md files

Findings are prompts to look, not proofs. Exit code 1 if any ERROR finding exists.
"""
import re, sys, pathlib

EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2728]")
SUCCESS_WORDS = re.compile(r"\.succeeded|isSuccess\s*=\s*true|\.signedIn|isLoggedIn\s*=\s*true|\.paid|showSuccess\s*=\s*true|\.success\b")

def audit(text, label):
    out = []
    lines = text.splitlines()
    has_reduce = "accessibilityReduceMotion" in text or ".motion(" in text
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("//"):
            continue
        def add(sev, rule, msg): out.append((sev, label, i, rule, msg))
        # --- fake functionality (ERROR)
        # An alert/dialog button with role .cancel dismisses by itself, so an empty closure is legitimate.
        if (re.search(r"Button\s*(\([^)]*\))?\s*\{\s*\}", s) or re.search(r"action:\s*\{\s*\}", s)) and "role: .cancel" not in s:
            add("ERROR", "empty-handler", "button with an empty action")
        if re.search(r"\{\s*/\*.*\*/\s*\}", s) or re.search(r"\{\s*/\*.*\*/", s) and "Button" in s:
            add("ERROR", "placeholder-handler", "handler is only a comment")
        if re.search(r"//\s*(TODO|FIXME)|print\(\"(tapped|clicked|pressed)", line, re.I):
            add("ERROR", "placeholder", "TODO or debug print standing in for behavior")
        if "Task.sleep" in s or "asyncAfter" in s or "DispatchQueue.main.asyncAfter" in s:
            window = "\n".join(lines[i - 1:i + 4])   # the sleep line itself and the next lines
            if SUCCESS_WORDS.search(window):
                add("ERROR", "success-after-sleep", "success state set shortly after a timer; success must follow a real result")
        if re.search(r"ProgressView\(value:\s*0?\.\d+", s):
            add("WARN", "fake-progress", "literal progress value; progress must reflect real work")
        if re.search(r"\b(price|amount|total|subtotal|tax)\w*\s*:\s*Double\b", s):
            add("ERROR", "money-double", "money as Double; use integer minor units or Decimal")
        if "UserDefaults" in s and re.search(r"token|password|secret", s, re.I):
            add("ERROR", "secret-in-userdefaults", "secrets belong in the Keychain")
        # --- tokens and design
        if re.search(r"\b(?:Color|UIColor)\(\s*(?:red|white|hue):", s) or re.search(r"#colorLiteral", s):
            add("WARN", "literal-color", "hard-coded color; use theme tokens")
        if re.search(r"\.(?:foregroundStyle|foregroundColor|background|tint)\(\s*\.(?:red|blue|green|purple|pink|orange|yellow|indigo|teal)\b", s):
            add("WARN", "system-hue", "raw system hue; use a semantic theme token")
        if re.search(r"cornerRadius\(\s*\d", s) or re.search(r"cornerRadius:\s*\d", s):
            add("WARN", "literal-radius", "numeric radius; use Radius tokens (and avoid deprecated .cornerRadius)")
        if re.search(r"\.system\(\s*size:", s) and "relativeTo" not in s:
            add("WARN", "fixed-font-size", "fixed font size breaks Dynamic Type; use text styles or relativeTo")
        if re.search(r"\.shadow\(\s*color:\s*(?:\.black|Color\.black)", s):
            add("WARN", "raw-shadow", "ad-hoc black shadow; use Elevation")
        if EMOJI.search(s) and re.search(r"Text\(|Label\(|Image\(", s):
            add("WARN", "emoji-icon", "emoji used in UI; use SF Symbols or a real icon")
        m = re.search(r"\.frame\([^)]*\b(?:width|height|minWidth|minHeight):\s*(\d+(?:\.\d+)?)", s)
        if m and float(m.group(1)) < 44 and any("Button" in l for l in lines[max(0, i - 7):i]):
            add("WARN", "small-tap-target", f"frame of {m.group(1)} inside a Button; the touchable box should be at least 44 x 44 (add minWidth/minHeight 44 and contentShape)")
        if re.search(r"repeatForever", s):
            add("WARN", "loop", "looping animation; must stop when the wait ends and honor Reduce Motion")
    # file/block level
    if re.search(r"withAnimation|\.animation\(|\.transition\(|repeatForever", text) and not has_reduce:
        out.append(("WARN", label, 1, "no-reduce-motion", "animation without Reduce Motion handling (read accessibilityReduceMotion or use .motion(...))"))
    return out

def blocks_from_md(path):
    text = path.read_text()
    for m in re.finditer(r"```swift\n(.*?)```", text, re.S):
        start = text[:m.start()].count("\n") + 2
        yield m.group(1), f"{path}:{start}"

def main(argv):
    md = "--md" in argv
    paths = [pathlib.Path(a) for a in argv if not a.startswith("--")]
    findings = []
    for p in paths:
        files = [p] if p.is_file() else sorted(p.rglob("*.md" if md else "*.swift"))
        for f in files:
            if md:
                for code, label in blocks_from_md(f):
                    findings += audit(code, label)
            else:
                findings += audit(f.read_text(), str(f))
    for sev, label, line, rule, msg in findings:
        print(f"{sev:5} {label} (+{line}) [{rule}] {msg}")
    errors = sum(1 for f in findings if f[0] == "ERROR")
    print(f"\n{len(findings)} finding(s), {errors} error(s)")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
