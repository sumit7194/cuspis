#!/bin/bash
# Self-test for tools/guarded_launch.sh in a throwaway repo (arg 1: an empty scratch dir). 8 must-refuse cases + 1 must-run.  [model: Opus 5.5]
set -u; D="$1"; G="$(cd "$(dirname "$0")" && pwd)/guarded_launch.sh"; cd "$D" || exit 2
git init -q . && git config user.email t@t && git config user.name t; mkdir -p scripts tools; echo 'print("ran")' > scripts/run.py; git add . && git commit -qm base; H=$(git rev-parse HEAD)
export GUARD_LOG="$D/guard.log"; pass=0; fail=0
expect() { local want=$1 name=$2; shift 2; out=$("$G" "$@" 2>&1); rc=$?
  if { [ "$want" = refuse ] && [ $rc -eq 3 ]; } || { [ "$want" = run ] && [ $rc -eq 0 ] && echo "$out" | grep -q ran; }; then echo "  PASS  $name"; pass=$((pass+1)); else echo "  FAIL  $name (rc $rc: $out)"; fail=$((fail+1)); fi; }
expect run    "clean, right hash -> runs"                 $H --files scripts/run.py -- python3 scripts/run.py
expect refuse "wrong hash"                                0000000 --files scripts/run.py -- python3 scripts/run.py
expect refuse "usage: no command"                         $H --files scripts/run.py --
echo 'x' > scripts/new.py
expect refuse "untracked .py in scripts/"                 $H --files scripts/run.py -- python3 scripts/run.py
rm scripts/new.py; echo 'print("ran2")' >> scripts/run.py
expect refuse "unstaged change to the run file"           $H --files scripts/run.py -- python3 scripts/run.py
git add scripts/run.py
expect refuse "staged change to the run file"             $H --files scripts/run.py -- python3 scripts/run.py
git commit -qm second; echo 'print("ran")' > other.py
expect refuse "run file untracked (outside code dirs)"    $(git rev-parse HEAD) --files other.py -- python3 other.py
expect refuse "HEAD moved past the named hash"            $H --files scripts/run.py -- python3 scripts/run.py
git commit -qm "chain" --dry-run >/dev/null 2>&1; echo 'y' >> scripts/run.py
expect refuse "failed-commit chain: dirty tree, named hash = intended commit" $(git rev-parse HEAD) --files scripts/run.py -- python3 scripts/run.py
echo "selftest: $pass pass, $fail fail"; [ $fail -eq 0 ]
