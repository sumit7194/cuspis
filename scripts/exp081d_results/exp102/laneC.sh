#!/bin/bash
# G4-K.5f: one extra Mac lane for L128 W4. Walks its registered node list (laneC<K>_nodes.txt, s descending from 9.007),
# ONE node per process (exp102_g4k_row_v2.py RUN --only S --tag c<K>; no change to any node computation), skipping nodes already
# in the main row dir. Per node:
#   - stop if the main dir holds STOP_REQUESTED; skip if the node exists in main (or finished earlier in the tag dir: then merge it);
#   - take the shared launch lock (stagger), then wait until BOTH gates pass, re-checked every 300 s (a wait, never a kill):
#       CPU: summed niced %CPU + 100 <= 900 (tools/cpu_wait.sh --check);  RAM: free >= 4 GiB + 1.3 GiB for this process;
#   - launch through tools/guarded_launch.sh at the named hash; hold the lock 120 s more, then release it;
#   - output goes to g4k_row/L128_W4_c<K> (v2 os.replace()s its node file, so a shared dir could overwrite a duplicate);
#     afterwards the node is moved into the main dir with a no-overwrite rename (atomic, invisible to the merge loop's
#     node_*.json pattern until complete). If main already has it: DUPLICATE, both kept, F/TrM/TB differences logged, never averaged.
# A failed launch or a non-zero exit stops the lane (logged): a crash is a bug to investigate, not a node to skip.
# Usage: laneC.sh K HASH          [model: Opus 5.5]
cd "$(dirname "$0")/../.." || exit 2                        # scripts/
# Test hooks (laneC_selftest.sh only; production leaves them unset): LANE_R results dir, LANE_PY python, LANE_GUARD guard, LANE_HOLD lock hold s, LANE_MINFREE GiB.
K="$1"; H="$2"; R=${LANE_R:-exp081d_results/exp102}; M=$R/g4k_row/L128_W4; T=$R/g4k_row/L128_W4_c$K; LOG=$R/laneC$K.log; LOCK=$R/laneC.lock
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RUN_LABEL=g4k_row/L128_W4_c$K
FILES="exp102_g4k_row_v2.py exp102_g4_K1.py exp102_g4k_sumrule.py exp102_g4k_sr_diag.py exp102_g2w.py exp102_sums.py exp102_core.py sigma3d.py ../tools/runcfg.py"
log() { echo "$(date '+%F %T') lane$K $*" >> "$LOG"; }
freegib() { local pct tot; pct=$(memory_pressure | awk -F': ' '/free percentage/ {gsub("%","",$2); print $2}'); tot=$(sysctl -n hw.memsize); awk -v p="$pct" -v t="$tot" 'BEGIN{printf "%.2f", p / 100 * t / 2^30}'; }
merge() {   # $1 = node file name, present in $T
  if [ -f "$M/$1" ]; then
    log "DUPLICATE $1: main copy exists; both kept, never averaged: $(python3 -c "import json,sys; a,b=(json.load(open(p)) for p in sys.argv[1:]); print(' '.join(f'{k} |d|={abs(complex(a[k])-complex(b[k])):.3e} (|{k}|={abs(complex(a[k])):.3e})' for k in ('TrM','TB') if k in a), 'sec', round(a.get('sec',0)), round(b.get('sec',0)))" "$M/$1" "$T/$1")"
    return 0
  fi
  cp "$T/$1" "$M/.tmp_c${K}_$1" || { log "FAIL: copy of $1 into main"; return 1; }
  mv -n "$M/.tmp_c${K}_$1" "$M/$1"                          # macOS mv -n exits 0 even when it refuses: test the temp file instead
  if [ -f "$M/.tmp_c${K}_$1" ]; then rm -f "$M/.tmp_c${K}_$1"; log "rename refused (main appeared mid-merge): $1"; merge "$1"; else log "merged $1 into main"; fi
}
log "start, hash $H, list laneC${K}_nodes.txt ($(wc -l < $R/laneC${K}_nodes.txt | tr -d ' ') nodes)"
for s in $(cat $R/laneC${K}_nodes.txt); do
  f=node_c24_s$s.json
  [ -f "$M/STOP_REQUESTED" ] && { log "STOP_REQUESTED in main: lane ends"; exit 0; }
  [ -f "$M/$f" ] && { log "skip $s (exists in main)"; continue; }
  [ -f "$T/$f" ] && { merge "$f"; continue; }
  until mkdir "$LOCK" 2>/dev/null; do sleep 20; done
  while true; do
    c=$(../tools/cpu_wait.sh 1 --check); cok=$?; fg=$(freegib)
    if [ $cok -eq 0 ] && awk -v g="$fg" -v m="${LANE_MINFREE:-5.3}" 'BEGIN{exit !(g >= m)}'; then break; fi
    log "wait $s: $c; free ${fg} GiB (need ${LANE_MINFREE:-5.3})"; sleep 300
  done
  if [ -f "$M/$f" ]; then rmdir "$LOCK"; log "skip $s (appeared while waiting)"; continue; fi
  log "launch $s: $c; free ${fg} GiB"
  ${LANE_GUARD:-../tools/guarded_launch.sh} "$H" --files $FILES -- nice -n 10 ${LANE_PY:-../.venv/bin/python} exp102_g4k_row_v2.py RUN 128 4 0 0.5 1.5 3 6 9 12 16 --only "$s" --tag c$K > $R/G4K_laneC${K}.out.tmp 2>&1 &
  P=$!; log "pid $P for $s"; sleep ${LANE_HOLD:-120}; rmdir "$LOCK"
  wait $P; rc=$?; cat $R/G4K_laneC${K}.out.tmp >> $R/G4K_laneC${K}.out; rm -f $R/G4K_laneC${K}.out.tmp
  [ $rc -eq 0 ] || { log "FAIL: exit $rc at $s (guard refusal = 3); lane stops"; exit 1; }
  [ -f "$T/$f" ] || { log "FAIL: exit 0 but no node file for $s (STOP inside the tag dir?); lane stops"; exit 1; }
  merge "$f"
done
log "list done"
