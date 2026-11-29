"""EXP-102 G1 DIAGNOSTIC 2 (descriptive): per-panel C[Tr M_beta] at B0W4 (plain slices, s_cut inf), panels to s = 9. [model: Opus 5.5]"""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=np.inf); Ny = S.Ny; B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)]); cum = 0.0
for lo, hi in ((0.0, 0.5), (0.5, 1.5), (1.5, 3.0), (3.0, 6.0), (6.0, 9.0)):
    part = 0.0
    for s, w in X.cline_nodes(12, (lo, hi)):
        Bb = S.inner(1.0, 0.5 + 1j * s); part += w * float(np.real(sum(np.trace(A[k] @ (Bb[k] - B1[k])) for k in range(Ny))))
    cum += part; print(f"panel [{lo}, {hi}]: C[Tr M] part {part:+.6e}; cumulative {cum:+.9f} (target 14.548237455)", flush=True)
