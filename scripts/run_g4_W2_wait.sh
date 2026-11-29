#!/bin/bash
# EXP-102 G4 prep W2 waiting launcher (Bridge, 2026-11-30): re-check free RAM every 300 s; launch W2 RUN the first time
# free - PEAK >= FLOOR (PEAK = 2.62 GiB = 3-point projection + 20%, FLOOR = 4 GiB). A wait, not a cap: no kill, no timeout.   [model: Opus 5.5]
cd "$(dirname "$0")"; LOG=exp081d_results/exp102/G4_W2_wait.log; PEAK=2.62; FLOOR=4.0
free_gib() { vm_stat | awk '/Pages free|Pages inactive|Pages speculative/ {gsub(/\./,"",$NF); s+=$NF} END {printf "%.2f", s*16384/2^30}'; }
echo "$(date '+%F %T') waiting launcher started (pid $$); PEAK $PEAK FLOOR $FLOOR" >> $LOG
while true; do
  F=$(free_gib)
  if awk -v f="$F" -v p=$PEAK -v fl=$FLOOR 'BEGIN{exit !(f - p >= fl)}'; then
    echo "$(date '+%F %T') LAUNCH: free $F GiB (free - peak = $(awk -v f=$F -v p=$PEAK 'BEGIN{printf "%.2f", f-p}') GiB)" >> $LOG
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 ../.venv/bin/python exp102_g4_W2.py RUN > exp081d_results/exp102/G4_W2.out 2>&1
    echo "$(date '+%F %T') W2 exited rc $?" >> $LOG; exit 0
  fi
  echo "$(date '+%F %T') wait: free $F GiB" >> $LOG; sleep 300
done
