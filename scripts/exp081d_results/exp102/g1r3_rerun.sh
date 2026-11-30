#!/bin/bash
# G1 run 3 identity rerun (Bridge 2026-11-30): NODES 0 66, NODES 66 120, COMBINE, each through the launch guard; originals kept in g1r3_orig_20261129/
cd "$(dirname "$0")/../.."; G=../tools/guarded_launch.sh; H=2b48fed; F="--files exp102_g1r3.py exp102_core.py sigma3d.py"; R=exp081d_results/exp102
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
$G $H $F -- nice -n 10 ../.venv/bin/python exp102_g1r3.py NODES 0 66 > $R/g1r3_rerun_a.out 2>&1
$G $H $F -- nice -n 10 ../.venv/bin/python exp102_g1r3.py NODES 66 120 > $R/g1r3_rerun_b.out 2>&1
$G $H $F -- nice -n 10 ../.venv/bin/python exp102_g1r3.py COMBINE > $R/g1r3_rerun_combine.out 2>&1
echo "rerun done $(date '+%F %T')" >> $R/g1r3_rerun_combine.out
