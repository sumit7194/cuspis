"""EXP-102 A4.2 (registration A4, 9de3491): residue-free n = 1 (and n = 2..6) check of the C-line family on the 2W x 2W K(a):
shifted Abel-Plana at eps = 1/(2n) (sigma_engine.lattice_Qcont_route_ii's outer formula, applied to K) vs the honest
Sum_{q=1}^{n-1} K(q/n). Tolerance = max(10 x quadrature-doubling estimate, 1e-12) relative to max|K| on the line. Plant K(a + 1/2). [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
from numpy.polynomial.legendre import leggauss
OUT = os.path.join(HERE, "exp081d_results", "exp102"); FAIL = []
def check(nm, ok, det=""):
    print(f"{nm:92s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
def AP(f, n, Mx, Mt, tmax=6.0):
    eps = 1.0 / (2.0 * n); x, w = leggauss(Mx); Ire = 0
    if n > 1: Ire = n * sum(0.5 * (1 - 2 * eps) * wi * f(0.5 * (1 - 2 * eps) * xi + 0.5) for xi, wi in zip(x, w))
    tg, wt = leggauss(Mt); t = 0.5 * tmax * (tg + 1); wt = 0.5 * tmax * wt
    return Ire + sum(wi * (-2j * n) * (f(eps + 1j * ti) - f(eps - 1j * ti)) / (np.exp(2 * np.pi * n * ti) + 1.0) for ti, wi in zip(t, wt))
def geoms():
    for nm, (Lx, cut) in {"B0W2": (18, [8, 9]), "B0W4": (20, [8, 9, 10, 11])}.items():
        S = S3.Strip3D(Lx, 8, 16, cut, 3, s_cut=np.inf); yield nm, [S.sl[p] for p in range(9)]
    T = X.PTorus(12, 12, 2, dense=True); yield "T12W2", [T.sl[p] for p in range(7)]
res = {}
for nm, sls in geoms():
    worst = 0.0; ratio = np.inf
    for j, sl in enumerate(sls):
        scale = max(np.abs(sl.K(0.5 + 1j * t)).max() for t in np.linspace(0, 6, 25))
        for n in range(1, 7):
            a1, a2 = AP(sl.K, n, 36, 64), AP(sl.K, n, 72, 128); tol = max(10 * np.abs(a1 - a2).max() / scale, 1e-12)
            h = sum(sl.K(q / n) for q in range(1, n)) if n > 1 else 0 * sl.K(0.5)
            e = np.abs(a2 - h).max() / scale; worst = max(worst, e / tol)
            if e > tol: print(f"   {nm} sector {j} n {n}: |AP - honest| {e:.2e} > tol {tol:.2e}", flush=True)
        if j == 2:                                    # plant: poles on the integration line
            fp = lambda a, sl=sl: sl.K(a + 0.5); a2 = AP(fp, 1, 72, 128); tolp = max(10 * np.abs(AP(fp, 1, 36, 64) - a2).max() / scale, 1e-12)
            ep = np.abs(a2).max() / scale; ratio = ep / max(tol, 1e-12)
    check(f"A4.2 {nm}: shifted-AP (C-line family) == honest, n = 1..6, every sector (worst |e|/tol)", worst <= 1.0, f"{worst:.2e}")
    check(f"A4.2 {nm} plant K(a + 1/2): must exceed 1e3 x tolerance", ratio > 1e3, f"plant/tol {ratio:.1e}")
    res[nm] = dict(worst_over_tol=worst, plant_over_tol=ratio)
json.dump(dict(res=res, failed=FAIL), open(os.path.join(OUT, "A42.json"), "w"), indent=1, default=float)
print("A4.2: " + ("PASS" if not FAIL else f"FAIL {FAIL}"), flush=True); sys.exit(1 if FAIL else 0)
