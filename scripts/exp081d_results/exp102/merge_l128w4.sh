#!/bin/bash
# G4-K.5d merge loop for L128 W4 (two-sided split). Every 600 s: (1) mirror Air nodes into MAC/airsync (for duplicate comparison);
# (2) Air -> MAC/L128_W4 with --ignore-existing (first completed kept); (3) MAC -> Air with --ignore-existing (so the Air skips Mac nodes);
# (4) when the union holds all 168 nodes, write STOP_REQUESTED on both sides. No deletes, no overwrites. A wait loop, not a cap.   [model: Opus 5.5]
cd "$(dirname "$0")"; M=g4k_row/L128_W4; A='air:~/Github/fleet-air/corner_function_9b2b728/scripts/exp081d_results/exp102/g4k_row/L128_W4'; LOG=merge_l128w4.log
mkdir -p $M $M/airsync
while true; do
  rsync -a --include='node_*.json' --exclude='*' "$A/" $M/airsync/ 2>>$LOG
  rsync -a --ignore-existing --include='node_*.json' --exclude='*' "$A/" $M/ 2>>$LOG
  rsync -a --ignore-existing --include='node_*.json' --exclude='*' $M/ "$A/" 2>>$LOG
  n=$(ls $M | grep -c '^node_.*\.json$'); na=$(ls $M/airsync | grep -c '^node_'); echo "$(date '+%F %T') union $n / 168 (air $na)" >> $LOG
  if [ "$n" -ge 168 ]; then touch $M/STOP_REQUESTED; ssh air "touch ~/Github/fleet-air/corner_function_9b2b728/scripts/exp081d_results/exp102/g4k_row/L128_W4/STOP_REQUESTED"; echo "$(date '+%F %T') ALL 168: STOP written both sides" >> $LOG; exit 0; fi
  sleep 600
done
