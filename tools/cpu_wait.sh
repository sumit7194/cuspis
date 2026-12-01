#!/bin/bash
# Niced-CPU waiting launcher (Bridge condition for G4-K.5f, 2026-12-01): exec the command only when
#   (summed %CPU of all processes with nice > 0) + 100*CORES <= LIMIT   (LIMIT default 900, i.e. 9 of the 10 cores)
# otherwise log a wait line and re-check every 300 s. A wait, not a cap: no kill, no timeout.
# Usage: tools/cpu_wait.sh CORES -- cmd ...        One-shot test: tools/cpu_wait.sh CORES --check  (exit 0 = would launch, 1 = would wait)
# Self-test: tools/cpu_wait_selftest.sh            [model: Opus 5.5]
CORES="$1"; shift; LIMIT="${CPU_LIMIT:-900}"; LOG="${CPU_WAIT_LOG:-$(cd "$(dirname "$0")" && pwd)/cpu_wait.log}"
nsum() { ps -Ao ni=,%cpu= | awk '$1 > 0 { s += $2 } END { printf "%.1f", s + 0 }'; }
ok() { awk -v n="$1" -v c="$CORES" -v m="$LIMIT" 'BEGIN { exit !(n + 100 * c <= m) }'; }
if [ "${1:-}" = "--check" ]; then N=$(nsum); echo "niced $N + $((100 * CORES)) vs $LIMIT"; ok "$N"; exit $?; fi
[ "${1:-}" = "--" ] && shift
while true; do
  N=$(nsum)
  if ok "$N"; then echo "$(date '+%F %T') LAUNCH niced $N + $((100 * CORES)) <= $LIMIT: $*" >> "$LOG"; exec "$@"; fi
  echo "$(date '+%F %T') wait niced $N + $((100 * CORES)) > $LIMIT: $*" >> "$LOG"; sleep 300
done
