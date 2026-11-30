#!/bin/bash
# After the L64 W2 row (pid 13426): EINPUT 64 2 -> READ 64 2 -> probe D -> B1, each through the launch guard at the named hash.
cd "$(dirname "$0")/../.."; G=../tools/guarded_launch.sh; H=539384b; R=exp081d_results/exp102; S="0 0.5 1.5 3 6 9"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
while kill -0 13426 2>/dev/null; do sleep 30; done
F1="--files exp102_g4k_row.py exp102_g4_K1.py exp102_g4k_sumrule.py exp102_g4k_sr_diag.py exp102_g2w.py exp102_core.py sigma3d.py"
$G $H $F1 -- nice -n 10 ../.venv/bin/python exp102_g4k_row.py EINPUT 64 2 $S > $R/G4K_row_L64_W2_einput.out 2>&1
$G $H $F1 -- nice -n 10 ../.venv/bin/python exp102_g4k_row.py READ 64 2 $S > $R/G4K_row_L64_W2_read.out 2>&1
$G $H --files exp102_g4k_probeD.py exp102_g4_K1.py exp102_core.py sigma3d.py -- nice -n 10 ../.venv/bin/python exp102_g4k_probeD.py > $R/G4K_probeD.out 2>&1
$G $H --files exp102_g4k_tailB.py exp102_g4_K1.py exp102_core.py sigma3d.py ../tools/pregate.py -- nice -n 10 ../.venv/bin/python exp102_g4k_tailB.py B1 > $R/G4K_B1.out 2>&1
echo "chain done $(date '+%F %T')" >> $R/G4K_B1.out
