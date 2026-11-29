"""EXP-102 G4 prep (descriptive): is the windowed g = log det(1 + (B1^-1)_OO dB_OO) the full-torus g? Periodic n = 16 torus W2 (clean by scan),
FFT mode: full g from the dense torus (no window) vs windowed g at R = 2, 3, 4 (window (W + 2R) x 2R), s = 0.3, 1, 2.3, 4. Also the det sign.   [model: Opus 5.5]"""
import sys, os, warnings, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X, sigma3d as S3
warnings.simplefilter("ignore"); n, W = 16, 2; kern = X.kernels_3d(n, n)
Td = X.PTorus(n, n, W, dense=True); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]
Tw = {R: X.PTorus(n, n, W, R=R) for R in (2, 3, 4)}; Bw = {R: X.Binv_window(Tw[R], kern) for R in Tw}; B1w = {R: Tw[R].B1() for R in Tw}
for s in (0.3, 1.0, 2.3, 4.0):
    Bb = Td.inner(1.0, 0.5 + 1j * s); gf = [np.linalg.slogdet(np.eye(Td.N) + Ad[k] @ (Bb[k] - B1d[k])) for k in range(n)]; del Bb
    G = sum(ld for _, ld in gf); neg = sum(1 for sg, _ in gf if complex(sg).real < 0)
    row = f"s {s}: FULL g {G:+.8f} (neg-det sectors {neg})"
    for R in Tw:
        Bb = Tw[R].inner(1.0, 0.5 + 1j * s); gw = [np.linalg.slogdet(np.eye(Tw[R].N) + Bw[R][k] @ (Bb[k] - B1w[R][k])) for k in range(n)]; del Bb
        Gw = sum(ld for _, ld in gw); nw = sum(1 for sg, _ in gw if complex(sg).real < 0); row += f" | R {R} (N {Tw[R].N}): g {Gw:+.8f} (rel {abs(Gw - G) / abs(G):.1e}; neg {nw})"
    print(row, flush=True)
