#!/bin/bash
# EXP-102 G4-K K0 n = 32 waiting launcher (Bridge GO 2026-11-30, descriptive confirmation): re-check free RAM every 300 s; launch K0 RUN 32
# when free - PEAK >= FLOOR at TWO consecutive checks (so a sister's memory-wait launcher that fired first shows up in the second reading).
# PEAK = 4.06 GiB = max(4-point fit 3.38, structural n^5 from n = 28 3.37) + 20%; FLOOR = 4 GiB. A wait, not a cap: no kill, no timeout.   [model: Opus 5.5]
cd "$(dirname "$0")"; LOG=exp081d_results/exp102/G4_K0_n32_wait.log; PEAK=4.06; FLOOR=4.0; OKPREV=0
free_gib() { vm_stat | awk '/Pages free|Pages inactive|Pages speculative/ {gsub(/\./,"",$NF); s+=$NF} END {printf "%.2f", s*16384/2^30}'; }
echo "$(date '+%F %T') waiting launcher started (pid $$); PEAK $PEAK FLOOR $FLOOR; two consecutive checks" >> $LOG
while true; do
  F=$(free_gib)
  if awk -v f="$F" -v p=$PEAK -v fl=$FLOOR 'BEGIN{exit !(f - p >= fl)}'; then
    if [ $OKPREV = 1 ]; then
      echo "$(date '+%F %T') LAUNCH: free $F GiB (free - peak = $(awk -v f=$F -v p=$PEAK 'BEGIN{printf "%.2f", f-p}') GiB)" >> $LOG
      OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 ../.venv/bin/python exp102_g4_K0.py RUN 32 > exp081d_results/exp102/G4_K0_c.out 2>&1
      echo "$(date '+%F %T') K0 n32 exited rc $?" >> $LOG; exit 0
    fi
    OKPREV=1; echo "$(date '+%F %T') ok once: free $F GiB" >> $LOG
  else OKPREV=0; echo "$(date '+%F %T') wait: free $F GiB" >> $LOG; fi
  sleep 300
done
