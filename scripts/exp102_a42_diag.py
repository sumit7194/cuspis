"""EXP-102 A4.2 DIAGNOSTIC (descriptive; why A4.2 fired): the route-(ii) tail -2in[g(eps+it) - g(eps-it)] assumes g(b) = g(1-b),
which K does not satisfy (K(1-a) = K(a)^T). General midpoint Abel-Plana (4 terms) on K at n = 1..6 vs honest; scalar sanity
f(a) = e^{2 pi i a} (honest Sum_{q=1}^{n-1} = -1 for n >= 2, 0 at n = 1). [model: Opus 5.5]"""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
from numpy.polynomial.legendre import leggauss
def AP4(f, n, Mx=72, Mt=128, tmax=6.0):
    eps = 1.0 / (2.0 * n); x, w = leggauss(Mx); Ire = 0
    if n > 1: Ire = n * sum(0.5 * (1 - 2 * eps) * wi * f(0.5 * (1 - 2 * eps) * xi + 0.5) for xi, wi in zip(x, w))
    tg, wt = leggauss(Mt); t = 0.5 * tmax * (tg + 1); wt = 0.5 * tmax * wt
    return Ire + sum(wi * (-1j * n) * (f(eps + 1j * ti) - f(eps - 1j * ti) - f(1 - eps + 1j * ti) + f(1 - eps - 1j * ti)) / (np.exp(2 * np.pi * n * ti) + 1.0) for ti, wi in zip(t, wt))
e1 = lambda a: np.exp(2j * np.pi * a)
print("sanity e^{2 pi i a}:", [f"n{n}: {complex(AP4(e1, n)):.3e} (honest {-1 if n > 1 else 0})" for n in range(1, 5)], flush=True)
for nm, (Lx, cut) in {"B0W2": (18, [8, 9]), "B0W4": (20, [8, 9, 10, 11])}.items():
    S = S3.Strip3D(Lx, 8, 16, cut, 3, s_cut=np.inf); worst = {n: 0.0 for n in range(1, 7)}
    for p in range(9):
        sl = S.sl[p]; scale = max(np.abs(sl.K(0.5 + 1j * t)).max() for t in np.linspace(0, 6, 25))
        for n in range(1, 7):
            h = sum(sl.K(q / n) for q in range(1, n)) if n > 1 else 0 * sl.K(0.5)
            worst[n] = max(worst[n], np.abs(AP4(sl.K, n) - h).max() / scale)
    print(f"{nm} 4-term AP vs honest (max over sectors, rel max|K| on line): " + ", ".join(f"n{n} {v:.2e}" for n, v in worst.items()), flush=True)
