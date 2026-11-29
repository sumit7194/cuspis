#!/bin/zsh
# EXP-102 Gate 4 runner (registration A3 + A4c). [model: Opus 5.5]
# Claim-by-mkdir job queue (12 C-nodes per job, longest arms first); 2 workers at start, a 3rd/4th only if load1 < 8 for 10 min (Bridge A3).
# 1 BLAS thread, nice 10, gate free >= 50% per job, freepct_guard (pause-only), no-kill watchdog per job, no caps. KA node first.
setopt PIPE_FAIL
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
unset CUSPIS_081E CUSPIS_087; source tools/pgate.sh
PY=../.venv/bin/python; D=exp081d_results/exp102; G=$D/g4; L=$D/run_102g4.txt; DONE=$D/run_102g4.done; Q=$D/g4q
stop() { echo "=== STOP $(date '+%F %T'): $1 -> tell the Bridge" >> $L; touch $DONE; exit 1; }
[ -e $Q ] && stop "queue dir $Q exists (stale-file guard)"; mkdir -p $Q/claims $G/ka
for f in $G/L*.json(N) $G/ka/*.json(N); do stop "target $f exists (stale-file guard)"; done
rm -f $DONE; DONE_FILE=$DONE nohup zsh tools/freepct_guard.sh $$ $L 'exp102_g4|watchdog\.py' > /dev/null 2>&1 &
echo "=== run_102g4 start $(date '+%F %T') PID $$; freepct_guard $!" >> $L
# job list: "L R W cpts i j", longest first
: > $Q/jobs
for arm in "64 12 4 12 48" "64 12 2 12 48" "128 8 4 24 96" "128 8 2 24 96" "128 8 4 12 48" "128 8 2 12 48" "64 8 4 12 48" "64 8 2 12 48" "32 8 4 12 48" "32 8 2 12 48" "64 4 4 12 48" "64 4 2 12 48"; do
  set -- ${=arm}; for ((i = 0; i < $5; i += 12)); do echo "$1 $2 $3 $4 $i $((i + 12))" >> $Q/jobs; done; done
NJ=$(wc -l < $Q/jobs | tr -d ' '); echo "=== $NJ jobs queued" >> $L
gate() { while true; do f=$(memory_pressure | awk -F': ' '/free percentage/{gsub("%","",$2); print int($2)}')
  (( f >= 50 )) && break; echo "=== GATE $(date '+%F %T'): WAIT free ${f}%" >> $L; sleep 300; done; }
worker() { local k=$1 n=0; pgate_wait
  if [ $k = 1 ]; then T=g4ka; echo "=== $T start $(date '+%F %T') (worker 1)" >> $L
    G4KA=1 nice -n 10 $PY tools/watchdog.py --interval 10 --log $D/$T.wd.log --stdout $D/$T.out -- $PY -I -u -W ignore exp102_g4.py NODE 64 8 4 12 0 1 \
      || stop "KA node rc != 0"; echo "=== $T rc 0 $(date '+%F %T')" >> $L; fi
  while read -r a b c d e f; do J="L${a}_R${b}_W${c}_c${d}_${e}_${f}"; mkdir $Q/claims/$J 2> /dev/null || continue
    gate; echo "=== $J start $(date '+%F %T') worker $k" >> $L
    nice -n 10 $PY tools/watchdog.py --interval 10 --log $D/g4_$J.wd.log --stdout $D/g4_$J.out -- $PY -I -u -W ignore exp102_g4.py NODE $a $b $c $d $e $f
    local rc=$?; echo "=== $J rc $rc $(date '+%F %T') worker $k $(grep -h '# exit' $D/g4_$J.wd.log | tail -1)" >> $L; (( rc )) && stop "job $J rc $rc"
  done < $Q/jobs; echo "=== worker $k finished $(date '+%F %T')" >> $L; }
worker 1 & W1=$!; worker 2 & W2=$!; PIDS=($W1 $W2); nw=2; low=0
while true; do
  alive=0; for p in $PIDS; do kill -0 $p 2> /dev/null && alive=$((alive + 1)); done; (( alive == 0 )) && break
  l1=$(sysctl -n vm.loadavg | awk '{print $2}'); if (( $(echo "$l1 < 8" | bc) )); then low=$((low + 1)); else low=0; fi
  if (( nw < 4 && low >= 10 )); then nw=$((nw + 1)); worker $nw & PIDS+=($!); low=0; echo "=== added worker $nw (load1 < 8 for 10 min) $(date '+%F %T')" >> $L; fi
  sleep 60; done
ndone=$(ls $G/L*.json 2> /dev/null | wc -l | tr -d ' '); (( ndone == NJ )) || stop "only $ndone of $NJ jobs written"
echo "=== all $NJ jobs written $(date '+%F %T'); READ next" >> $L
nice -n 10 $PY -I -u -W ignore exp102_g4.py READ > $D/G4.out 2>&1; rc=$?; echo "=== READ rc $rc $(date '+%F %T')" >> $L
echo "=== run_102g4 complete $(date '+%F %T')" >> $L; touch $DONE
