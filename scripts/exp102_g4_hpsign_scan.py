"""EXP-102 HP sign test, step 0 (descriptive; float64 only): where does the full dense g show det(I + X_k) with Re < 0 at s 6-8?
Per s: number of such sectors (production slogdet sign), min |1 + lambda| (dense eig) and u ||X||_2, at n 12 and 16 W2.   [model: Opus 5.5]"""
import sys, os, numpy as np, warnings
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X
warnings.simplefilter("ignore"); u = np.finfo(float).eps / 2
for n in (12, 16):
    Td = X.PTorus(n, n, 2, dense=True); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]
    for s in (6.0, 6.5, 7.0, 7.5, 8.0):
        Bb = Td.inner(1.0, 0.5 + 1j * s); neg = []; m1 = []; nx = []
        for k in range(n):
            Xk = Ad[k] @ (Bb[k] - B1d[k]); sg, ld = np.linalg.slogdet(np.eye(Td.N) + Xk); lam = np.linalg.eigvals(Xk)
            if complex(sg).real < 0: neg.append(k)
            m1.append(np.min(np.abs(1 + lam))); nx.append(np.linalg.norm(Xk, 2))
        print(f"n {n} s {s}: Re det < 0 in sectors {neg}; min|1+lam| {min(m1):.1e} (median {np.median(m1):.1e}); u||X|| max {u * max(nx):.1e}", flush=True)
        del Bb
