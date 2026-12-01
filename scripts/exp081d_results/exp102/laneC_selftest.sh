#!/bin/bash
# Self-test for laneC.sh (G4-K.5f): stub python/guard, scratch results dir. Every case can fail.   [model: Opus 5.5]
# Usage: laneC_selftest.sh SCRATCH_DIR
HERE="$(cd "$(dirname "$0")" && pwd)"; W="$1"; [ -n "$W" ] || { echo "usage: $0 SCRATCH_DIR"; exit 2; }
rm -rf "$W/r"; mkdir -p "$W/r/g4k_row/L128_W4"; R="$W/r"; M=$R/g4k_row/L128_W4; pass=0; fail=0
t() { if eval "$2"; then echo "PASS $1"; pass=$((pass+1)); else echo "FAIL $1"; fail=$((fail+1)); fi; }
cat > "$W/guard" <<'G'
#!/bin/bash
while [ "$1" != "--" ]; do shift; done; shift; exec "$@"
G
cat > "$W/py" <<'P'
#!/bin/bash
# stub: args exp102_g4k_row_v2.py RUN 128 4 ... --only S --tag cK ; writes the node into the tag dir. s=1.0 -> exit 1; s=4.0 -> also writes main (duplicate)
while [ $# -gt 0 ]; do case "$1" in --only) S="$2"; shift;; --tag) G="$2"; shift;; esac; shift; done
[ "$S" = "1.000000000000" ] && exit 1
mkdir -p "$LANE_R/g4k_row/L128_W4_$G"; echo "{\"s\": $S, \"TrM\": 2.5, \"TB\": -1.0, \"sec\": 3}" > "$LANE_R/g4k_row/L128_W4_$G/node_c24_s$S.json"
[ "$S" = "4.000000000000" ] && echo "{\"s\": $S, \"TrM\": 2.5000001, \"TB\": -1.0, \"sec\": 9}" > "$LANE_R/g4k_row/L128_W4/node_c24_s$S.json"
exit 0
P
chmod +x "$W/guard" "$W/py"
export LANE_R="$R" LANE_PY="$W/py" LANE_GUARD="$W/guard" LANE_HOLD=1 LANE_MINFREE=0 CPU_LIMIT=100000
# case A: 2=exists in main -> skip; 3=only in tag dir -> merged; 5=normal -> launched+merged; 4=duplicate -> logged, main untouched
printf '2.000000000000\n3.000000000000\n5.000000000000\n4.000000000000\n' > $R/laneC0_nodes.txt
echo '{"s": 2, "TrM": 7}' > $M/node_c24_s2.000000000000.json
mkdir -p $R/g4k_row/L128_W4_c0; echo '{"s": 3, "TrM": 1}' > $R/g4k_row/L128_W4_c0/node_c24_s3.000000000000.json
bash "$HERE/laneC.sh" 0 deadbee; rcA=$?; L=$R/laneC0.log
t "A exit 0" '[ $rcA -eq 0 ]'
t "A skip 2"  'grep -q "skip 2.000000000000 (exists in main)" $L'
t "A main 2 untouched" 'grep -q "\"TrM\": 7" $M/node_c24_s2.000000000000.json'
t "A merged 3 (no launch)" 'grep -q "merged node_c24_s3.000000000000.json" $L && ! grep -q "launch 3.0" $L'
t "A launched+merged 5" 'grep -q "launch 5.0" $L && [ -f $M/node_c24_s5.000000000000.json ]'
t "A duplicate 4 logged" 'grep -q "DUPLICATE node_c24_s4.000000000000.json" $L && grep -q "TrM |d|=1.000e-07" $L'
t "A main 4 keeps first copy" 'grep -q "2.5000001" $M/node_c24_s4.000000000000.json'
t "A no temp files left" '[ -z "$(ls -a $M | grep tmp_)" ]'
t "A lock released" '[ ! -d $R/laneC.lock ]'
t "A list done" 'grep -q "list done" $L'
# case B: FAIL stops the lane before later nodes
printf '1.000000000000\n6.000000000000\n' > $R/laneC1_nodes.txt
bash "$HERE/laneC.sh" 1 deadbee; rcB=$?
t "B exit 1 on node failure" '[ $rcB -eq 1 ] && grep -q "FAIL: exit 1 at 1.000000000000" $R/laneC1.log'
t "B node 6 not launched" '! grep -q "launch 6.0" $R/laneC1.log'
# case C: STOP_REQUESTED ends the lane before any launch
printf '7.000000000000\n' > $R/laneC2_nodes.txt; touch $M/STOP_REQUESTED
bash "$HERE/laneC.sh" 2 deadbee; rcC=$?
t "C STOP ends lane, exit 0" '[ $rcC -eq 0 ] && grep -q "STOP_REQUESTED in main" $R/laneC2.log && ! grep -q "launch 7.0" $R/laneC2.log'
rm -f $M/STOP_REQUESTED
# case D: RAM gate holds the launch (MINFREE huge): lane must log a wait and not launch within 5 s
printf '8.000000000000\n' > $R/laneC3_nodes.txt
LANE_MINFREE=100000 bash "$HERE/laneC.sh" 3 deadbee & D=$!; sleep 5; kill $D; wait $D 2>/dev/null; rmdir $R/laneC.lock 2>/dev/null
t "D RAM gate waits" 'grep -q "wait 8.000000000000" $R/laneC3.log && ! grep -q "launch 8.0" $R/laneC3.log'
# case E: CPU gate holds the launch (CPU_LIMIT 0)
printf '9.000000000000\n' > $R/laneC4_nodes.txt
CPU_LIMIT=0 bash "$HERE/laneC.sh" 4 deadbee & E=$!; sleep 5; kill $E; wait $E 2>/dev/null; rmdir $R/laneC.lock 2>/dev/null
t "E CPU gate waits" 'grep -q "wait 9.000000000000" $R/laneC4.log && ! grep -q "launch 9.0" $R/laneC4.log'
echo "laneC selftest: $pass pass, $fail fail"; [ "$fail" -eq 0 ]
