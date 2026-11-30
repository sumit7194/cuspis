#!/bin/bash
cd "$(dirname "$0")/../.."; G=../tools/guarded_launch.sh; W=../tools/load_wait.sh; H=7112bc4; R=exp081d_results/exp102
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
while kill -0 53004 2>/dev/null; do sleep 30; done
$W 1 -- $G $H --files exp102_g4k_row.py exp102_g4_K1.py exp102_g4k_sumrule.py exp102_g4k_sr_diag.py exp102_g2w.py exp102_sums.py exp102_core.py sigma3d.py -- nice -n 10 ../.venv/bin/python exp102_g4k_row.py READ 64 2 0 0.5 1.5 3 6 9 > $R/G4K_row_L64_W2_read2.out 2>&1
$W 1 -- $G $H --files exp102_g4k_probeD.py exp102_g4_K1.py exp102_core.py sigma3d.py -- nice -n 10 ../.venv/bin/python exp102_g4k_probeD.py 128 > $R/G4K_probeD_L128.out 2>&1
while kill -0 52866 2>/dev/null; do sleep 60; done
$W 1 -- $G $H --files exp102_g4k_row.py exp102_g4_K1.py exp102_g4k_sumrule.py exp102_g4k_sr_diag.py exp102_g2w.py exp102_sums.py exp102_core.py sigma3d.py -- nice -n 10 ../.venv/bin/python exp102_g4k_row.py EINPUT2 64 4 0 0.5 1.5 3 6 9 12 16 > $R/G4K_row_L64_W4_einput2.out 2>&1
$W 1 -- $G $H --files exp102_g4k_row.py exp102_g4_K1.py exp102_g4k_sumrule.py exp102_g4k_sr_diag.py exp102_g2w.py exp102_sums.py exp102_core.py sigma3d.py -- nice -n 10 ../.venv/bin/python exp102_g4k_row.py READ 64 4 0 0.5 1.5 3 6 9 12 16 > $R/G4K_row_L64_W4_read.out 2>&1
echo "chain3 done $(date '+%F %T')" >> $R/G4K_row_L64_W4_read.out
