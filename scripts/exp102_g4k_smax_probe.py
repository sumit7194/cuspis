"""EXP-102 G4-K s_max design probe (descriptive; before the s_max registration): at L 64, W 2 and W 4, s 3 / 6 / 9 / 12, sectors 0 / 1 / 16:
F_k (m 32), F_k (m 64) - F_k (m 32), the per-sector float64 floor phi = u max|lam| / min|1 + lam| (Ritz; max|lam| as the ||X|| proxy), matvec counts,
and the C-weight pi / cosh^2(pi s) x F_k x Ny (the node's weighted size).   [model: Opus 5.5]"""
import sys, os, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = [sys.argv[0], "NONE"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp102_g4_K1.py")).read())
u = np.finfo(float).eps / 2
for W in (2, 4):
    K = KT(64, W)
    for s_ in (3.0, 6.0, 9.0, 12.0):
        t = time.time(); K.set_beta(0.5 + 1j * s_); rows = []
        for k in (0, 1, 16):
            f32, l32, c32 = K.F(k, 32); f64, l64, c64 = K.F(k, 64); phi = u * np.max(np.abs(l64)) / np.min(np.abs(1 + l64))
            rows.append(f"k{k}: F {f32:+.4e}, F64-F32 {f64 - f32:+.1e}, phi {phi:.1e}, min|1+lam| {np.min(np.abs(1 + l64)):.1e}, max|lam| {np.max(np.abs(l64)):.1e}, mv {c32}/{c64}")
        w = np.pi / np.cosh(np.pi * s_) ** 2
        print(f"L64 W{W} s {s_:4.1f}: w {w:.1e}; w x F_k0 x 64 = {w * float(rows[0].split('F ')[1].split(',')[0]) * 64:+.1e} | " + " | ".join(rows) + f" ({time.time() - t:.0f} s)", flush=True)
