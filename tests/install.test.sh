#!/usr/bin/env bash
# Tests scripts/install.sh against throwaway HOME and project directories. Nothing outside /tmp is touched.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; INSTALL="$REPO/scripts/install.sh"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT; export HOME="$T/home"; mkdir -p "$HOME" "$T/proj"
pass=0; fail=0
ok() { if eval "$2"; then echo "PASS $1"; pass=$((pass+1)); else echo "FAIL $1"; fail=$((fail+1)); fi; }
n_core=$(ls -d "$REPO"/skills/*/ | wc -l)

bash "$INSTALL" --target all --scope user >"$T/o1" 2>&1; rc=$?
ok "user install exits 0" "[ $rc -eq 0 ]"
for d in .claude .agents .copilot; do ok "all $n_core core skills copied into ~/$d/skills" "[ \$(ls -d $HOME/$d/skills/*/ | wc -l) -eq $n_core ]"; done
ok "installed copy is byte-identical to the canonical skill" "diff -r $REPO/skills/dashboard-design $HOME/.agents/skills/dashboard-design >/dev/null"
ok "every installed skill has a SKILL.md" "[ \$(ls $HOME/.claude/skills/*/SKILL.md | wc -l) -eq $n_core ]"

bash "$INSTALL" --target claude --scope user >"$T/o2" 2>&1
ok "second run is idempotent ('up to date')" "grep -q 'up to date' $T/o2 && ! grep -q copied $T/o2"

echo "local edit" >> "$HOME/.claude/skills/ios-flows/SKILL.md"
bash "$INSTALL" --target claude --scope user >"$T/o3" 2>&1; rc=$?
ok "refuses to overwrite a modified skill (exit 2)" "[ $rc -eq 2 ] && grep -q SKIPPED $T/o3 && grep -q 'local edit' $HOME/.claude/skills/ios-flows/SKILL.md"
bash "$INSTALL" --target claude --scope user --force >"$T/o4" 2>&1
ok "--force replaces it" "! grep -q 'local edit' $HOME/.claude/skills/ios-flows/SKILL.md"

bash "$INSTALL" --target agents --scope project --project-dir "$T/proj" >/dev/null 2>&1
ok "project scope writes to <project>/.agents/skills" "[ -f $T/proj/.agents/skills/ui-screen-rules/SKILL.md ]"
bash "$INSTALL" --target copilot --scope project --project-dir "$T/proj" >/dev/null 2>&1
ok "copilot project scope writes to <project>/.github/skills" "[ -f $T/proj/.github/skills/ios-ui-build/SKILL.md ]"

bash "$INSTALL" --target claude --scope project --project-dir "$T/proj" --link >/dev/null 2>&1
ok "--link creates symlinks to the canonical folders" "[ -L $T/proj/.claude/skills/ios-ui-review ] && [ \"\$(readlink $T/proj/.claude/skills/ios-ui-review)\" = \"$REPO/skills/ios-ui-review\" ]"

bash "$INSTALL" --target all --scope user --dry-run >"$T/o5" 2>&1
ok "--dry-run changes nothing and says so" "grep -q 'dry-run' $T/o5"

mkdir -p "$HOME/.claude/skills/my-own-skill" && echo "mine" > "$HOME/.claude/skills/my-own-skill/SKILL.md"
bash "$INSTALL" --target all --scope user --uninstall >/dev/null 2>&1
ok "uninstall removes only this repo's skills" "[ ! -e $HOME/.agents/skills/ios-flows ] && [ ! -e $HOME/.copilot/skills/dashboard-design ] && [ -f $HOME/.claude/skills/my-own-skill/SKILL.md ]"
bash "$INSTALL" --target claude --scope user >/dev/null 2>&1
echo "my local change" >> "$HOME/.claude/skills/ios-ui-build/SKILL.md"
bash "$INSTALL" --target claude --scope user --uninstall >"$T/o6" 2>&1
ok "uninstall keeps a skill that was modified locally" "[ -f $HOME/.claude/skills/ios-ui-build/SKILL.md ] && grep -q 'my local change' $HOME/.claude/skills/ios-ui-build/SKILL.md && grep -q 'kept ios-ui-build' $T/o6"
ok "uninstall still removed the untouched ones in the same run" "[ ! -e $HOME/.claude/skills/ios-flows ]"
bash "$INSTALL" --target nonsense >/dev/null 2>&1; ok "unknown target is rejected (exit 64)" "[ \$? -eq 64 ]"
bash "$INSTALL" >/dev/null 2>&1; ok "no target is rejected (exit 64)" "[ \$? -eq 64 ]"
echo; echo "$pass passed, $fail failed"; [ $fail -eq 0 ]
