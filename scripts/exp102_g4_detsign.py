"""EXP-102 G4 prep (descriptive): (a) are the slogdet warnings spurious? LU log|det| (scipy) vs numpy slogdet, sector 59 at L 64 R 8 W 4, s 2.3.
(b) sign of det(1 + M) per sector: windowed L 64 R 8 at W 2 and W 4 (s 0.3, 1.0, 2.3), and the FULL dense n = 12 W2 torus (no window) at s 0.3 ... 6.   [model: Opus 5.5]"""
import sys, os, warnings, numpy as np, scipy.linalg as sla
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X, sigma3d as S3
warnings.simplefilter("ignore")
def signs(T, Binv, B1, s):
    Bb = T.inner(1.0, 0.5 + 1j * s); out = []
    for k in range(T.Ny):
        Mk = Binv[k] @ (Bb[k] - B1[k]); sg, ld = np.linalg.slogdet(np.eye(T.N) + Mk); out.append((k, complex(sg), ld, complex(np.trace(Mk)).real))
    return out, Bb
L = 64; kern = X.kernels_3d(L, L)
for W in (4, 2):
    T = X.PTorus(L, L, W, R=8); Bw = X.Binv_window(T, kern); B1 = T.B1()
    for s in (0.3, 1.0, 2.3):
        o, Bb = signs(T, Bw, B1, s); neg = [k for k, sg, ld, tr in o if sg.real < 0]
        print(f"windowed L 64 R 8 W {W} s {s}: sectors with det(1 + M) < 0: {neg or 'none'};  min/max log|det| {min(x[2] for x in o):.3g} / {max(x[2] for x in o):.3g};  max Tr M {max(x[3] for x in o):.3g}", flush=True)
        if W == 4 and s == 2.3:
            Mk = Bw[59] @ (Bb[59] - B1[59]); lu, piv = sla.lu_factor(np.eye(T.N) + Mk); ldl = float(np.sum(np.log(np.abs(np.diag(lu)))))
            print(f"   (a) sector 59: numpy slogdet log|det| {np.linalg.slogdet(np.eye(T.N) + Mk)[1]:.10g} vs scipy LU {ldl:.10g}; smallest |eig(1 + M)| {np.min(np.abs(np.linalg.eigvals(np.eye(T.N) + Mk))):.3e}", flush=True)
        del Bb
Td = X.PTorus(12, 12, 2, dense=True); B1d = Td.B1(); Ad = np.array([np.linalg.inv(B1d[k]) for k in range(Td.Ny)])
for s in (0.3, 1.0, 2.3, 4.0, 6.0):
    o, Bb = signs(Td, Ad, B1d, s); neg = [k for k, sg, ld, tr in o if sg.real < 0]
    print(f"FULL dense n 12 W2 s {s}: sectors with det(B^beta B1^-1) < 0: {neg or 'none'};  min log|det| {min(x[2] for x in o):.3g}", flush=True)
