"""EXP-102 KN diagnostic 2 (descriptive): per-sector integer-n error (n = 1..5), the n = 1 cancellation, residue sizes and their
contour-radius dependence, and the eigenvalue census, at B0W4 (plain sigma3d slices, s_cut inf). [model: Opus 5.5]"""
import sys, os, numpy as np, scipy.linalg as sla
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3
S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=np.inf); a = np.arange(400) / 400
for p in range(9):
    sl = S.sl[p]; I0 = sum(sl.K(ai) for ai in a) / len(a)
    Kp = lambda n: I0 + sum((2j * np.pi) * (Rp - Rm) / (np.exp(2 * np.pi * n * s) - 1) for s, Rp, Rm in zip(sl.s, sl.Rp, sl.Rm))
    errs = [np.abs(Kp(n) - sum(sl.K(k / n) for k in range(n)) / n).max() / np.abs(I0).max() for n in range(1, 6)]
    rr = [np.abs(sl.residue_K(1j * s, rad=1e-6) - sl.residue_K(1j * s, rad=1e-4)).max() / np.abs(sl.residue_K(1j * s, rad=1e-6)).max() for s in sl.s]
    print(f"p {p}: {len(sl.s)} poles s = {np.round(sl.s, 4).tolist()}; err n = 1..5 (rel |I0|) {['%.1e' % e for e in errs]}; "
          f"max|Rp| {max(np.abs(R).max() for R in sl.Rp):.1e}; residue radius-dependence max {max(rr):.1e}", flush=True)
