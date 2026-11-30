#!/bin/bash
# Load-aware waiting launcher (Bridge office-hours rule, 2026-11-30): exec the command only when 1-min load + CORES <= LIMIT (default 7.5);
# otherwise log a wait line and re-check every 300 s. A wait, not a cap: no kill, no timeout. Usage: tools/load_wait.sh CORES -- cmd ...   [model: Opus 5.5]
CORES="$1"; shift; [ "$1" = "--" ] && shift; LIMIT="${LOAD_LIMIT:-7.5}"; LOG="$(cd "$(dirname "$0")" && pwd)/load_wait.log"
while true; do
  L=$(sysctl -n vm.loadavg | awk '{print $2}')
  if awk -v l="$L" -v c="$CORES" -v m="$LIMIT" 'BEGIN{exit !(l + c <= m)}'; then echo "$(date '+%F %T') LAUNCH load $L + $CORES <= $LIMIT: $*" >> "$LOG"; exec "$@"; fi
  echo "$(date '+%F %T') wait load $L + $CORES > $LIMIT: $*" >> "$LOG"; sleep 300
done
