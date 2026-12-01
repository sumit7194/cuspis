#!/bin/bash
# Self-test for tools/cpu_wait.sh: each case must be able to fail.   [model: Opus 5.5]
T="$(cd "$(dirname "$0")" && pwd)/cpu_wait.sh"; pass=0; fail=0
t() { if [ "$2" = "$3" ]; then echo "PASS $1"; pass=$((pass+1)); else echo "FAIL $1 (got $2, want $3)"; fail=$((fail+1)); fi; }
CPU_LIMIT=0 "$T" 1 --check >/dev/null; t "limit 0 must wait" $? 1
CPU_LIMIT=100000 "$T" 1 --check >/dev/null; t "limit 1e5 must launch" $? 0
# the sum must see a NICED busy process and must NOT see an un-niced one
b0=$("$T" 1 --check | awk '{print $2}')
nice -n 10 sh -c 'while :; do :; done' & P=$!; sleep 30; b1=$("$T" 1 --check | awk '{print $2}'); kill "$P"; wait "$P" 2>/dev/null
sh -c 'while :; do :; done' & Q=$!; sleep 30; b2=$("$T" 1 --check | awk '{print $2}'); kill "$Q"; wait "$Q" 2>/dev/null
echo "niced sum: base $b0, +niced busy $b1, +un-niced busy $b2"
t "niced busy raises sum by > 50" "$(awk -v a="$b0" -v b="$b1" 'BEGIN{print (b - a > 50)}')" 1
t "un-niced busy raises sum by < 50" "$(awk -v a="$b0" -v b="$b2" 'BEGIN{print (b - a < 50)}')" 1
# exec path: with a permissive limit the command runs and its exit code passes through
CPU_LIMIT=100000 CPU_WAIT_LOG=/dev/null "$T" 1 -- sh -c 'exit 7'; t "exec passes exit code" $? 7
echo "selftest: $pass pass, $fail fail"; [ "$fail" -eq 0 ]
