"""EXP-102 G4-K.6 k1p: the FFT matvec on production's converged inner_path nodes vs dense X_k built from exp102_core.inner_path - B1, at n 12,
W2 / W4, s 3 / 6, all sectors, 3 vrand v; + the impact-placed plant (prediction printed before the gate) + the path-vs-npt40 effect at L64 W4.   [model: Opus 5.5]"""
import sys, os, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.argv = [sys.argv[0], "NONE"]
exec(open(os.path.join(HERE, "exp102_g4_K1.py")).read())
fails = []; n = 12
for W in (2, 4):
    Td = X.PTorus(n, n, W, dense=True); B1d = Td.B1(); K = KT(n, W)
    for s_ in (3.0, 6.0):
        b = 0.5 + 1j * s_; Bb = X.inner_path(Td, 1.0, b, 0.125, 10); K.set_beta(b, path=True); worst = 0.0
        if W == 4 and s_ == 3.0:
            v = vrand(n, s_, 1, 0); xv = K.Xv(1, v); pairs = sorted({(cls(r, n), cls((1 - r) % n, n)) for r in range(n)})
            imp = {pq: float(np.linalg.norm(K.pair_part(1, v, pq))) for pq in pairs}; best = max(imp, key=imp.get); pred = imp[best] / (1e-12 * np.linalg.norm(xv))
            print(f"PRE k1p plant: drop pair {best} at n 12 W4 s 3 k 1 v0: predicted ratio {pred:.1e}", flush=True)
        for k in range(n):
            Ad = np.linalg.inv(B1d[k])
            for i in range(3):
                v = vrand(n, s_, k, i); a = K.Xv(k, v).reshape(-1); d = Ad @ ((Bb[k] - B1d[k]) @ v.reshape(-1)); worst = max(worst, np.linalg.norm(a - d) / np.linalg.norm(d))
        chk(f"k1p n 12 W{W} s {s_}: FFT (inner_path nodes) == dense inner_path X v, 1e-12 rel", worst <= 1e-12, f"max rel {worst:.1e}", fails)
        if W == 4 and s_ == 3.0:
            K.drop = best; v = vrand(n, s_, 1, 0); d = np.linalg.inv(B1d[1]) @ ((Bb[1] - B1d[1]) @ v.reshape(-1)); r = np.linalg.norm(K.Xv(1, v).reshape(-1) - d) / (1e-12 * np.linalg.norm(d)); K.drop = None
            chk(f"k1p plant drop {best} must fire >= 1e2 x tol (predicted {pred:.1e})", r >= 1e2, f"ratio {r:.1e}", fails)
K = KT(64, 4); t = time.time(); K.set_beta(0.5 + 3j); f0 = K.F(0, 32, v0=vrand(64, 3.0, 0, 0).reshape(-1))[0]; K.set_beta(0.5 + 3j, path=True); f1 = K.F(0, 32, v0=vrand(64, 3.0, 0, 0).reshape(-1))[0]
print(f"descriptive L64 W4 s 3 sector 0: F npt40 {f0:+.10e} vs path {f1:+.10e}: rel {abs(f1 - f0) / abs(f1):.1e} ({time.time() - t:.0f} s incl. set_beta)", flush=True)
print("FAILED: " + str(fails) if fails else "ALL k1p CHECKS PASS", flush=True); sys.exit(1 if fails else 0)
