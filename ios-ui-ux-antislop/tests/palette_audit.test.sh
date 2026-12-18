#!/usr/bin/env bash
# Checks that palette_audit.py flags garish palettes and accepts refined ones.
cd "$(dirname "$0")/.." || exit 1
pass=0; fail=0
ok()  { echo "PASS $1"; pass=$((pass+1)); }
bad() { echo "FAIL $1"; fail=$((fail+1)); }
G=examples/gallery

for f in ios-before landing-before; do
  if python3 scripts/palette_audit.py "$G/$f.html" >/dev/null; then bad "$f should be flagged"; else ok "$f is flagged"; fi
done
for f in ios-after landing-after form-after premium-welcome premium-create premium-home; do
  if python3 scripts/palette_audit.py --strict "$G/$f.html" >/dev/null; then ok "$f passes (strict)"; else bad "$f should pass"; fi
done

tmp=$(mktemp -d)
printf '<style>a{color:#ff0000}</style>\n' > "$tmp/primary.html"
printf '<style>b{background:linear-gradient(90deg,#8a2be2,#ff1493)}</style>\n' > "$tmp/pp.html"
printf '<style>c{background:linear-gradient(90deg,#e11d48,#f59e0b,#22c55e,#3b82f6)}</style>\n' > "$tmp/rainbow.html"
for f in primary pp rainbow; do
  if python3 scripts/palette_audit.py "$tmp/$f.html" >/dev/null; then bad "$f fixture should fail"; else ok "$f fixture fails"; fi
done
printf '<style>d{background:linear-gradient(135deg,#e8f3ff,#8ec5ff);color:#0b1b2e}</style>\n' > "$tmp/ok.html"
if python3 scripts/palette_audit.py --strict "$tmp/ok.html" >/dev/null; then ok "same-hue gradient passes"; else bad "same-hue gradient should pass"; fi
rm -rf "$tmp"
echo; echo "$pass passed, $fail failed"; [ "$fail" -eq 0 ]
