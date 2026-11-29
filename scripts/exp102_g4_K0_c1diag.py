"""EXP-102 G4-K K0 c1 diagnostic (descriptive): at n 16 s 3 k 1 (c1 fired, e1 2.3e-10), which of eig-sum and slogdet matches the EXACT log|det(I + X)|
of the same float64 matrix (python-flint arb, 300 bits)? Also the conditioning prediction u ||X|| / min|1 + lambda|.   [model: Opus 5.5]"""
import sys, os, numpy as np, flint
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X
n, W, s, K = 16, 2, 3.0, [1, 3, 0]
Td = X.PTorus(n, n, W, dense=True); B1d = Td.B1(); Bb = Td.inner(1.0, 0.5 + 1j * s); flint.ctx.prec = 300
for k in K:
    Xk = np.linalg.inv(B1d[k]) @ (Bb[k] - B1d[k]); Mk = np.eye(Td.N) + Xk; lam = np.linalg.eigvals(Xk)
    le = float(np.sum(np.log(np.abs(1 + lam)))); sg, ls = np.linalg.slogdet(Mk)
    A = flint.acb_mat([[flint.acb(complex(z).real, complex(z).imag) for z in row] for row in Mk]); d = A.det(); lx = float(flint.arb(abs(d)).log().mid())
    m1 = np.min(np.abs(1 + lam)); pred = 1.1e-16 * np.linalg.norm(Xk, 2) / m1
    print(f"k {k}: exact {lx:+.15e}  eig-sum {le:+.15e} (err {le - lx:+.2e})  slogdet {ls:+.15e} (err {ls - lx:+.2e})  min|1+lam| {m1:.2e}  pred abs err u||X||/min {pred:.1e}", flush=True)
