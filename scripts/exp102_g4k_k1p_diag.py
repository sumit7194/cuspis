"""EXP-102 G4-K.6 k1p POST-RESULT diagnostic (after G4K_k1p.out: W4 FAIL 1.7e-10 / 1.3e-8 at s 3 / 6): is it the INPUT M (dense pinv cut block vs FFT
kernel) amplified by K's conditioning at W4? Per class: |M_dense - M_fft| / |M|, and over the path nodes at s 3 / 6, max |K_dense(a) - K_fft(a)| / |K(a)|
with cond(C^-1 + M). Then the decisive test: the dense reference rebuilt with the FFT slice's M, A, G0 (dense matrices from the kernel) vs the FFT matvec.   [model: Opus 5.5]"""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.argv = [sys.argv[0], "NONE"]
exec(open(os.path.join(HERE, "exp102_g4_K1.py")).read())
n, W = 12, 4; Td = X.PTorus(n, n, W, dense=True); Tf = X.PTorus(n, n, W)
for c in (0, 1, 3):
    Md, Mf = Td.sl[c].M, Tf.sl[c].M; print(f"class {c}: |M_dense - M_fft| / |M| {np.abs(Md - Mf).max() / np.abs(Md).max():.1e}", flush=True)
for s_ in (3.0, 6.0):
    b = 0.5 + 1j * s_; worst = (0, None)
    for a1, a2, ww in path_nodes(b, 0.125):
        for a in (a1, a2):
            for c in (0, 1):
                kd, kf = Td.sl[c].K(a), Tf.sl[c].K(a); e = np.abs(kd - kf).max() / np.abs(kd).max()
                if e > worst[0]: Ci = np.linalg.inv(Td.sl[c].C(np.exp(2j * np.pi * a))) if abs(np.exp(2j * np.pi * a) - 1) > 1e-12 else None; worst = (e, a, c, np.linalg.cond(Ci + Td.sl[c].M) if Ci is not None else None)
    print(f"s {s_}: max over path nodes |K_dense - K_fft| / |K| = {worst[0]:.1e} at a = {worst[1]:.4f} (class {worst[2]}), cond(C^-1 + M) there {worst[3]:.1e}", flush=True)
# decisive: dense reference with the FFT kernel's matrices (G0, A, M from the kernel), same inner_path
g = X.kernels_3d(n, n)[0]; idx = lambda x, t: (x % n) * n + (t % n)
for p in range(n // 2 + 1):
    sl = Td.sl[p]; G0 = np.array([[g[p][(i // n - j // n) % n, (i % n - j % n) % n] for j in range(n * n)] for i in range(n * n)])
    sites = [s for lu in sl.links for s in lu]; sl.G0 = G0; sl.A = G0[:, sites]; sl.M = G0[np.ix_(sites, sites)]; sl.s, sl.Rp, sl.Rm = Tf.sl[p].s, Tf.sl[p].Rp, Tf.sl[p].Rm
B1d = Td.B1(); K = KT(n, W)
for s_ in (3.0, 6.0):
    b = 0.5 + 1j * s_; Bb = X.inner_path(Td, 1.0, b, 0.125, 10); K.set_beta(b, path=True); worst = 0.0
    for k in range(n):
        Ad = np.linalg.inv(B1d[k])
        for i in range(3):
            v = vrand(n, s_, k, i); a = K.Xv(k, v).reshape(-1); d = Ad @ ((Bb[k] - B1d[k]) @ v.reshape(-1)); worst = max(worst, np.linalg.norm(a - d) / np.linalg.norm(d))
    print(f"DECISIVE s {s_}: FFT vs dense-with-FFT-kernel inputs (same residues): max rel {worst:.1e}", flush=True)
