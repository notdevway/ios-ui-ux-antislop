#!/usr/bin/env bash
# Install the canonical skills from this repository into the skill folders that agents read.
# There is one copy of each skill (skills/<name>/); this script only copies or links it.
#
# Targets (directories taken from each tool's documentation, see README):
#   claude   Claude Code        user: ~/.claude/skills      project: <project>/.claude/skills
#   agents   Codex, Gemini CLI, Cursor (open .agents convention)
#                               user: ~/.agents/skills      project: <project>/.agents/skills
#   copilot  GitHub Copilot in VS Code
#                               user: ~/.copilot/skills     project: <project>/.github/skills
#
# Usage: scripts/install.sh [--target claude|agents|copilot|all]... [--scope user|project]
#                           [--project-dir DIR] [--link] [--force] [--dry-run] [--uninstall]
# Claude Code users can instead install the plugin (see README); do not do both.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
targets=(); scope=user; project="$PWD"; link=0; force=0; dry=0; uninstall=0

usage() { sed -n '2,16p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; }
while [ $# -gt 0 ]; do
  case "$1" in
    --target) targets+=("${2:?--target needs a value}"); shift 2 ;;
    --scope) scope="${2:?}"; shift 2 ;;
    --project-dir) project="${2:?}"; shift 2 ;;
    --link) link=1; shift ;; --force) force=1; shift ;;
    --dry-run) dry=1; shift ;; --uninstall) uninstall=1; shift ;; -h|--help) usage; exit 0 ;;
    *) echo "unknown option: $1" >&2; usage >&2; exit 64 ;;
  esac
done
[ ${#targets[@]} -eq 0 ] && { echo "choose at least one --target (claude, agents, copilot or all)" >&2; usage >&2; exit 64; }
case "$scope" in user|project) ;; *) echo "--scope must be user or project" >&2; exit 64 ;; esac
if printf '%s\n' "${targets[@]}" | grep -qx all; then targets=(claude agents copilot); fi

dest_for() {
  case "$1:$scope" in
    claude:user) echo "$HOME/.claude/skills" ;;   claude:project) echo "$project/.claude/skills" ;;
    agents:user) echo "$HOME/.agents/skills" ;;   agents:project) echo "$project/.agents/skills" ;;
    copilot:user) echo "$HOME/.copilot/skills" ;; copilot:project) echo "$project/.github/skills" ;;
    *) echo "unknown target: $1" >&2; exit 64 ;;
  esac
}
run() { if [ "$dry" -eq 1 ]; then echo "  [dry-run] $*"; else "$@"; fi; }

sources=("$REPO"/skills/*/)
conflicts=0
for t in "${targets[@]}"; do
  dest="$(dest_for "$t")"; echo "== $t ($scope) -> $dest"
  [ "$uninstall" -eq 0 ] && run mkdir -p "$dest"
  for src in "${sources[@]}"; do
    src="${src%/}"; name="$(basename "$src")"; [ -f "$src/SKILL.md" ] || continue; to="$dest/$name"
    if [ "$uninstall" -eq 1 ]; then
      if [ -L "$to" ] && [ "$(readlink "$to")" = "$src" ]; then run rm "$to"; echo "  removed link $name"
      elif [ -d "$to" ] && [ ! -L "$to" ] && diff -rq "$src" "$to" >/dev/null 2>&1; then run rm -rf "$to"; echo "  removed $name"
      elif [ -e "$to" ] || [ -L "$to" ]; then echo "  kept $name (differs from this repo's copy, so it is not ours to delete)"; fi
      continue
    fi
    if [ -L "$to" ] && [ "$(readlink "$to")" = "$src" ]; then echo "  up to date (link) $name"; continue; fi
    if [ -d "$to" ] && [ ! -L "$to" ] && [ "$link" -eq 0 ] && diff -rq "$src" "$to" >/dev/null 2>&1; then echo "  up to date $name"; continue; fi
    if [ -e "$to" ] || [ -L "$to" ]; then
      if [ "$force" -eq 1 ]; then run rm -rf "$to"; else echo "  SKIPPED $name (already exists and differs; use --force to replace)"; conflicts=$((conflicts + 1)); continue; fi
    fi
    if [ "$link" -eq 1 ]; then run ln -s "$src" "$to"; echo "  linked $name"; else run cp -R "$src" "$to"; echo "  copied $name"; fi
  done
done
[ "$conflicts" -gt 0 ] && { echo "$conflicts skill(s) skipped to avoid overwriting different content." >&2; exit 2; }
exit 0
