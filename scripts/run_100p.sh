#!/bin/zsh
# EXP-100 purity runner (registration notes/EXP-100p_registration.md). [model: Opus 5.5]
# New file, modelled on run_100d.sh (not edited). 1 BLAS thread, nice 10, gate free >= 50% + pgate per job, freepct_guard (pause-only),
# no-kill watchdog per job. No hard caps. Sequential: A2 -> B0W2 -> B0W4. A geometry that does not PASS stops the chain (tell the Bridge).
setopt PIPE_FAIL
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
unset CUSPIS_081E CUSPIS_087; source tools/pgate.sh
PY=../.venv/bin/python; D=exp081d_results; L=$D/run_100p.txt; DONE=$D/run_100p.done
stop() { echo "=== STOP $(date '+%F %T'): $1 -> tell the Bridge" >> $L; touch $DONE; exit 1; }
for t in e100p_A2 e100p_B0W2 e100p_B0W4; do [ -e $D/$t.wd.log ] || [ -e $D/$t.out ] && stop "log tag $t already used (stale-file guard)"; done
for f in $D/exp100p/P_*.json(N); do stop "target $f already exists (stale-file guard)"; done
rm -f $DONE; DONE_FILE=$DONE nohup zsh tools/freepct_guard.sh $$ $L 'exp100_purity|watchdog\.py' > /dev/null 2>&1 &
echo "=== run_100p start $(date '+%F %T') PID $$; freepct_guard $!" >> $L
gate() { while true; do f=$(memory_pressure | awk -F': ' '/free percentage/{gsub("%","",$2); print int($2)}')
  (( f >= 50 )) && { echo "=== GATE $1 $(date '+%F %T'): free ${f}% -> LAUNCH (pgate next)" >> $L; break; }; echo "=== GATE $1 $(date '+%F %T'): WAIT free ${f}%" >> $L; sleep 300; done; }
job() { local T=$1; shift; echo "=== $T start $(date '+%F %T') args: $*" >> $L
  pgate_run $D/$T.wd.log "nice -n 10 $PY tools/watchdog.py --interval 10 --log $D/$T.wd.log --stdout $D/$T.out -- $PY -I -u -W ignore $*"
  local rc=$?; echo "=== $T rc $rc $(date '+%F %T') $(grep -h '# exit' $D/$T.wd.log | tail -1)" >> $L; return $rc; }
gate P
for G in A2 B0W2 B0W4; do job e100p_$G exp100_purity.py $G || stop "purity $G did not PASS (or a control failed): see e100p_$G.out"; done
echo "=== run_100p complete $(date '+%F %T')" >> $L; touch $DONE
