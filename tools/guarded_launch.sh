#!/bin/bash
# Launch guard (fleet rule, Bridge 2026-11-30): refuse to start a command unless
#   (1) HEAD equals the named hash (full or unique prefix), and
#   (2) every file the command runs (each FILE argument after --files) and every code file (*.py, *.sh) under scripts/ and tools/
#       is TRACKED with NO staged, unstaged or untracked change. Code dirs = TOP-LEVEL scripts/ and tools/ (output subdirs excluded).
# Logs one OK / REFUSED line to tools/launch_guard.log, then execs the command. Never rely on a shell chain.
# Usage: tools/guarded_launch.sh <hash> --files f1 [f2 ...] -- <command ...>        Self-test: tools/guarded_launch_selftest.sh
# [model: Opus 5.5]
set -u
TOP="$(git rev-parse --show-toplevel 2>/dev/null)" || { echo "guard: not in a git repo"; exit 2; }
LOG="${GUARD_LOG:-$TOP/tools/launch_guard.log}"
WANT="${1:-}"; shift || true
FILES=()
if [ "${1:-}" = "--files" ]; then shift; while [ $# -gt 0 ] && [ "$1" != "--" ]; do FILES+=("$1"); shift; done; fi
[ "${1:-}" = "--" ] && shift
refuse() { local r="$1"; shift; echo "$(date '+%F %T') REFUSED want=$WANT reason=$r cmd=$*" >> "$LOG"; echo "guard: REFUSED ($r)"; exit 3; }
[ -n "$WANT" ] && [ $# -gt 0 ] || refuse "usage" "$@"
HEAD="$(git -C "$TOP" rev-parse HEAD)"
FULL="$(git -C "$TOP" rev-parse --verify --quiet "$WANT^{commit}" 2>/dev/null)" || refuse "unknown-hash" "$@"
[ "$FULL" = "$HEAD" ] || refuse "HEAD ${HEAD:0:7} != ${FULL:0:7}" "$@"
for f in "${FILES[@]}"; do
  ap="$(cd "$(dirname "$f")" 2>/dev/null && pwd)/$(basename "$f")"; rel="${ap#$TOP/}"
  git -C "$TOP" ls-files --error-unmatch -- "$rel" >/dev/null 2>&1 || refuse "untracked:$rel" "$@"
done
DIRTY="$(git -C "$TOP" status --porcelain --untracked-files=all -- ':(glob)scripts/*.py' ':(glob)scripts/*.sh' ':(glob)tools/*.py' ':(glob)tools/*.sh' $(for f in "${FILES[@]}"; do ap="$(cd "$(dirname "$f")" && pwd)/$(basename "$f")"; echo "${ap#$TOP/}"; done) | head -5 | tr '\n' ' ')"
[ -z "$DIRTY" ] || refuse "dirty:$DIRTY" "$@"
echo "$(date '+%F %T') OK head=${HEAD:0:7} cmd=$*" >> "$LOG"
exec "$@"
