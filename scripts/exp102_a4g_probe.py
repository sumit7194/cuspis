"""EXP-102 A4g cost probe (wall times ONLY; no value is printed or stored): one G4 R2 node (g and Tr M from the same M) at L 64, R 8, W 4,
with the original inner (npt 40) vs inner_path (h 0.125, cpts 10; the G1 run 3/4 setting for 1.5 <= s <= 12), at s = 2.3, 6.5, 10.   [model: Opus 5.5]"""
import sys, os, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X, sigma3d as S3
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
L, R, W = 64, 8, 4
t = time.time(); kern = X.kernels_3d(L, L); T = X.PTorus(L, L, W, R=R); Bw = X.Binv_window(T, kern); B1 = T.B1()
print(f"setup {time.time() - t:.1f} s; N_Omega {T.N}", flush=True)
def node(Bb):
    t = time.time()
    for k in range(T.Ny):
        Mk = Bw[k] @ (Bb[k] - B1[k]); S3.logdet(np.eye(T.N) + Mk); np.trace(Mk)
    return time.time() - t
for s in (2.3, 6.5, 10.0):
    beta = 0.5 + 1j * s
    t = time.time(); Bb = T.inner(1.0, beta); ti = time.time() - t; tl = node(Bb); del Bb
    t = time.time(); Bb = X.inner_path(T, 1.0, beta, h=0.125, cpts=10); tp = time.time() - t; del Bb
    print(f"s {s:5.2f}: original inner {ti:7.1f} s | inner_path h 0.125 {tp:7.1f} s | M + logdet + trace {tl:6.1f} s", flush=True)
