#!/bin/bash
cd "$(dirname "$0")/../.."; G=../tools/guarded_launch.sh; W=../tools/load_wait.sh; H=2827c2d; R=exp081d_results/exp102
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RUN_LABEL=g4k_row/L64_W4
$W 1 -- $G $H --files exp102_g4k_row.py exp102_g4_K1.py exp102_g4k_sumrule.py exp102_g4k_sr_diag.py exp102_g2w.py exp102_sums.py exp102_core.py sigma3d.py ../tools/runcfg.py -- nice -n 10 ../.venv/bin/python exp102_g4k_row.py EINPUT2 64 4 0 0.5 1.5 3 6 9 12 16 > $R/G4K_row_L64_W4_einput2.out 2>&1
$W 1 -- $G $H --files exp102_g4k_row.py exp102_g4_K1.py exp102_g4k_sumrule.py exp102_g4k_sr_diag.py exp102_g2w.py exp102_sums.py exp102_core.py sigma3d.py ../tools/runcfg.py -- nice -n 10 ../.venv/bin/python exp102_g4k_row.py READ 64 4 0 0.5 1.5 3 6 9 12 16 > $R/G4K_row_L64_W4_read.out 2>&1
echo "chain5 done $(date '+%F %T')" >> $R/G4K_row_L64_W4_read.out
