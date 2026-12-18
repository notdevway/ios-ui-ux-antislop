#!/usr/bin/env bash
# Negative controls: the checkers must FAIL on deliberately bad input, otherwise a passing run proves nothing.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
pass=0; fail=0
expect() { # name, command, grep-pattern that must appear in the output, and a non-zero exit
  out="$(eval "$2" 2>&1)"; rc=$?
  if [ $rc -ne 0 ] && echo "$out" | grep -q -E "$3"; then echo "PASS $1"; pass=$((pass+1)); else echo "FAIL $1 (exit $rc)"; fail=$((fail+1)); fi
}
expect "swift audit flags an empty button handler" "python3 scripts/audit_swift.py tests/fixtures/Bad.swift" "empty-handler"
expect "swift audit flags success shown right after a timer" "python3 scripts/audit_swift.py tests/fixtures/Bad.swift" "success-after-sleep"
expect "swift audit flags a 24pt tap target inside a Button" "python3 scripts/audit_swift.py tests/fixtures/Bad.swift" "small-tap-target"
expect "swift audit flags a fixed font size" "python3 scripts/audit_swift.py tests/fixtures/Bad.swift" "fixed-font-size"
if python3 -c "import playwright" 2>/dev/null; then
  C="node scripts/check_screen.mjs tests/fixtures/bad-screen.html --light-only"
  expect "screen checker flags small tap targets" "$C" "tap target .* < 44"
  expect "screen checker flags body text under 16px" "$C" "body .*px < 16px"
  expect "screen checker flags a 12px form field" "$C" "field 12\.0px < 16px"
  expect "screen checker flags low contrast" "$C" "contrast [0-9.]+ < 4\.5"
  expect "screen checker flags horizontal scroll on a phone" "$C" "page scrolls horizontally"
  expect "screen checker flags a nine-item ungrouped list" "$C" "9 items without grouping"
else echo "SKIP screen-checker controls (Playwright for Python not installed)"; fi
echo; echo "$pass passed, $fail failed"; [ $fail -eq 0 ]
