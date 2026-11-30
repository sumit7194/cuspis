"""EXP-102 G4-K W4 truncation census (descriptive, after KW4's k3w FAIL): dense n 16 / 24 W4 (kernel inputs, production inner) at s 0.25 / 2 / 3:
max over sectors of the plain tail beyond m, |Sum_{j>m} [log|1+lam| - Re lam]|, relative to |F| (all sectors), for m 32 ... 256; and the same at W2 n 24
for comparison.   [model: Opus 5.5]"""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.argv = [sys.argv[0], "KW4"]
import exp102_core as X
def dense_kernel_inputs(n, W):                                                            # as exp102_g4k_ctrl4b.py KW4 (k1p decisive construction)
    Td = X.PTorus(n, n, W, dense=True); Tf = X.PTorus(n, n, W); g = X.kernels_3d(n, n)[0]
    for p in range(n // 2 + 1):
        sl = Td.sl[p]; G0 = np.array([[g[p][(i // n - j // n) % n, (i % n - j % n) % n] for j in range(n * n)] for i in range(n * n)])
        sites = [s_ for lu in sl.links for s_ in lu]; sl.G0 = G0; sl.A = G0[:, sites]; sl.M = G0[np.ix_(sites, sites)]; sl.s, sl.Rp, sl.Rm = Tf.sl[p].s, Tf.sl[p].Rp, Tf.sl[p].Rm
    return Td
MS = (32, 48, 64, 96, 128, 192, 256)
for W, ns in ((4, (16, 24)), (2, (24,))):
    for n in ns:
        Td = dense_kernel_inputs(n, W); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]
        for s_ in (0.25, 2.0, 3.0):
            b = 0.5 + 1j * s_; Bb = Td.inner(1.0, b) if s_ < 1.5 else X.inner_path(Td, 1.0, b, 0.125, 10); Ls = []
            for k in range(n // 2 + 1):
                lam = np.linalg.eigvals(Ad[k] @ (Bb[k] - B1d[k])); Ls.append(lam[np.argsort(-np.abs(lam))])
            F = sum((1 if k in (0, n // 2) else 2) * np.sum(np.log(np.abs(1 + l)) - l.real) for k, l in enumerate(Ls))
            tails = [max(abs(np.sum(np.log(np.abs(1 + l[m:])) - l[m:].real)) for l in Ls) / abs(F) if m < Td.N else 0.0 for m in MS]
            print(f"W{W} n {n} (N {Td.N}) s {s_}: |F| {abs(F):.3e}; max-sector plain tail / |F| at m " + " ".join(f"{m}:{t:.1e}" for m, t in zip(MS, tails)), flush=True)
            del Bb
