"""EXP-102 G4 re-cost probe (WALL TIMES ONLY; no value printed or stored): inner_path h 0.125 (the A4e / G1 setting for 1.5 <= s <= 12) at
s = 2, 6, 10 for L 64 R 8 W 4; s = 6 for L 64 R 4 / R 12 and L 128 R 8 (W 4); plus TB_node and the M + logdet step at L 64 R 8.   [model: Opus 5.5]"""
import sys, os, time, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X, sigma3d as S3
out = []
def probe(L, R, W, ss):
    kern = X.kernels_3d(L, L); T = X.PTorus(L, L, W, R=R); Bw = X.Binv_window(T, kern); B1 = T.B1()
    for s in ss:
        t = time.time(); Bb = X.inner_path(T, 1.0, 0.5 + 1j * s, 0.125, 10); ti = time.time() - t
        t = time.time(); [S3.logdet(np.eye(T.N) + Bw[k] @ (Bb[k] - B1[k])) for k in range(T.Ny)]; tl = time.time() - t; del Bb
        t = time.time(); X.TB_node(T, s, Bw); tb = time.time() - t
        out.append(dict(L=L, R=R, W=W, s=s, N=T.N, inner_path=ti, logdet=tl, TB=tb)); print(f"L {L} R {R} W {W} (N_Omega {T.N}) s {s}: inner_path {ti:.1f} s, M+logdet {tl:.1f} s, TB_node {tb:.1f} s", flush=True)
probe(64, 8, 4, (2.0, 6.0, 10.0)); probe(64, 4, 4, (6.0,)); probe(64, 12, 4, (6.0,)); probe(128, 8, 4, (6.0,))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp081d_results", "exp102", "G4_reprobe.json"), "w"), indent=1)
