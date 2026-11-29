#!/bin/zsh
# EXP-100 step (d) runner, RUN 2 (registration notes/EXP-100d_registration.md + amendment 1). Copy of run_100d.sh with new log tags. [model: Opus 5.5]
# New file, modelled on run_100b.sh (that file is not edited). Mac mini, 1 BLAS thread, nice 10, gate free >= 50% + pgate per job,
# freepct_guard (pause-only), no-kill watchdog per job. No hard caps. Sequential: KA -> GEOM (2,B0) (4,B0) (2,B1) (4,B1) -> READ.
setopt PIPE_FAIL
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
unset CUSPIS_081E CUSPIS_087; source tools/pgate.sh
PY=../.venv/bin/python; D=exp081d_results; L=$D/run_100d2.txt; DONE=$D/run_100d2.done
stop() { echo "=== STOP $(date '+%F %T'): $1 -> tell the Bridge" >> $L; touch $DONE; exit 1; }
TAGS=(e100d2_KA e100d2_G2B0 e100d2_G4B0 e100d2_G2B1 e100d2_G4B1 e100d2_READ)
for t in $TAGS; do [ -e $D/$t.wd.log ] || [ -e $D/$t.out ] && stop "log tag $t already used (stale-file guard)"; done
for f in $D/exp100d/G_W[24]_B[01].json(N) $D/exp100d.json(N); do stop "target $f already exists (stale-file guard)"; done
rm -f $DONE; DONE_FILE=$DONE nohup zsh tools/freepct_guard.sh $$ $L 'exp100_d|watchdog\.py' > /dev/null 2>&1 &
echo "=== run_100d start $(date '+%F %T') PID $$; freepct_guard $!; venv $($PY -c 'import sys,numpy,scipy;print(sys.version.split()[0],numpy.__version__,scipy.__version__)')" >> $L
gate() { while true; do f=$(memory_pressure | awk -F': ' '/free percentage/{gsub("%","",$2); print int($2)}')
  (( f >= 50 )) && { echo "=== GATE $1 $(date '+%F %T'): free ${f}% -> LAUNCH (pgate next)" >> $L; break; }; echo "=== GATE $1 $(date '+%F %T'): WAIT free ${f}%" >> $L; sleep 300; done; }
job() { local T=$1; shift; echo "=== $T start $(date '+%F %T') args: $*" >> $L
  pgate_run $D/$T.wd.log "nice -n 10 $PY tools/watchdog.py --interval 10 --log $D/$T.wd.log --stdout $D/$T.out -- $PY -I -u -W ignore $*"
  local rc=$?; echo "=== $T rc $rc $(date '+%F %T') $(grep -h '# exit' $D/$T.wd.log | tail -1)" >> $L; return $rc; }
gate KA;   job e100d2_KA exp100_d.py KA || stop "KA (convention-A bitwise) FAILED"
gate GEOM; job e100d2_G2B0 exp100_d.py GEOM 2 B0 || stop "GEOM W2 B0 control FAILED"
job e100d2_G4B0 exp100_d.py GEOM 4 B0 || stop "GEOM W4 B0 control FAILED"
gate B1;   job e100d2_G2B1 exp100_d.py GEOM 2 B1 || stop "GEOM W2 B1 control FAILED"
job e100d2_G4B1 exp100_d.py GEOM 4 B1 || stop "GEOM W4 B1 control FAILED"
job e100d2_READ exp100_d.py READ || stop "READ control FAILED (reading void)"
echo "=== run_100d complete $(date '+%F %T')" >> $L; touch $DONE
