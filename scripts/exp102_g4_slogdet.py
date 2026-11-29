"""EXP-102 G4 prep (descriptive): the numpy slogdet warnings at G4 geometry. At L 64 R 8 W 4, s = 2.3 (original inner, as the probe), per sector k:
sign and log|det| of (1 + M_k), M_k = Binv_win_k (B^(beta)_k - B1_k); max|M_k|; and where the warning comes from (which sectors non-finite).   [model: Opus 5.5]"""
import sys, os, warnings, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X, sigma3d as S3
L, R, W, s = 64, 8, 4, 2.3; kern = X.kernels_3d(L, L); T = X.PTorus(L, L, W, R=R); Bw = X.Binv_window(T, kern); B1 = T.B1(); Bb = T.inner(1.0, 0.5 + 1j * s)
bad = []
for k in range(T.Ny):
    Mk = Bw[k] @ (Bb[k] - B1[k])
    with warnings.catch_warnings(record=True) as wl:
        warnings.simplefilter("always"); sg, ld = np.linalg.slogdet(np.eye(T.N) + Mk); g = S3.logdet(np.eye(T.N) + Mk)
    fin = np.isfinite(ld) and np.isfinite(g); tr = np.trace(Mk)
    if wl or not fin: bad.append(k)
    if k in (0, 1, 2, 16, 32) or wl or not fin:
        print(f"sector {k:2d}: slogdet sign {sg:.3g} log|det| {ld:.6g}; S3.logdet {g:.6g}; Tr M {tr:.6g}; max|M| {np.abs(Mk).max():.3e}; max|Bw_k| {np.abs(Bw[k]).max():.3e}; warnings {[str(w.message) for w in wl]}", flush=True)
print("sectors with a warning or a non-finite value:", bad or "none", flush=True)
print("B1 window sanity: max|Bw_k @ B1_k(window) - I| is NOT expected small (Bw is the full-torus inverse restricted), shown for k = 0:", f"{np.abs(Bw[0] @ B1[0] - np.eye(T.N)).max():.2e}", flush=True)
