"""EXP-102 A4.2' and A4.2c (registration A4b, 0511d7f).
A4.2': 4-term midpoint Abel-Plana (the C-line family) on K == honest Sum_{q=1}^{n-1} K(q/n), n = 2..6, every unique sector, at B0W2, B0W4, T12W2.
A4.2c: Carlson growth: K_line(n) = AP4[K](n)/n at n = 1 + i tau, tau in [0, 6]; type = slope of log max|K_line| over tau in [2, 6]; PASS <= 1.0;
plant K_line + c sin(pi n) (c = 1e-3 x norm) must give a slope >= 2.5.   [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
from numpy.polynomial.legendre import leggauss
OUT = os.path.join(HERE, "exp081d_results", "exp102"); FAIL = []
def check(nm, ok, det=""):
    print(f"{nm:92s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
def AP4(f, n, Mx=72, Mt=128, tmax=6.0):
    eps = 1.0 / (2.0 * n); x, w = leggauss(Mx)
    Ire = n * sum(0.5 * (1 - 2 * eps) * wi * f(0.5 * (1 - 2 * eps) * xi + 0.5) for xi, wi in zip(x, w))
    tg, wt = leggauss(Mt); t = 0.5 * tmax * (tg + 1); wt = 0.5 * tmax * wt
    return Ire + sum(wi * (-1j * n) * (f(eps + 1j * ti) - f(eps - 1j * ti) - f(1 - eps + 1j * ti) + f(1 - eps - 1j * ti)) / (np.exp(2 * np.pi * n * ti) + 1.0) for ti, wi in zip(t, wt))
def geoms():
    for nm, (Lx, cut) in {"B0W2": (18, [8, 9]), "B0W4": (20, [8, 9, 10, 11])}.items():
        S = S3.Strip3D(Lx, 8, 16, cut, 3, s_cut=np.inf); yield nm, [S.sl[p] for p in range(9)]
    T = X.PTorus(12, 12, 2, dense=True); yield "T12W2", [T.sl[p] for p in range(7)]
taus = np.linspace(0, 6, 25); fitm = taus >= 2; res = {}
for nm, sls in geoms():
    worst = 0.0; plant_ratio = 0.0; slopes = []; pslope = None
    for j, sl in enumerate(sls):
        scale = max(np.abs(sl.K(0.5 + 1j * t)).max() for t in np.linspace(0, 6, 25))
        for n in range(2, 7):
            a1, a2 = AP4(sl.K, n, 36, 64), AP4(sl.K, n, 72, 128); tol = max(10 * np.abs(a1 - a2).max() / scale, 1e-12)
            h = sum(sl.K(q / n) for q in range(1, n)); worst = max(worst, (np.abs(a2 - h).max() / scale) / tol)
        if j == 2:
            fp = lambda a, sl=sl: sl.K(a + 0.5); hp = sum(fp(q / 3) for q in range(1, 3)); plant_ratio = np.abs(AP4(fp, 3) - hp).max() / scale / tol
        norm = max(np.abs(sum(sl.K(q / n) for q in range(1, n)) / n).max() for n in range(2, 9))
        g = np.array([np.abs(AP4(sl.K, 1 + 1j * t) / (1 + 1j * t)).max() / norm for t in taus])
        slopes.append(float(np.polyfit(taus[fitm], np.log(g[fitm]), 1)[0]))
        if j == 2:
            gp = np.array([np.abs(AP4(sl.K, 1 + 1j * t) / (1 + 1j * t) + 1e-3 * norm * np.sin(np.pi * (1 + 1j * t))).max() / norm for t in taus])
            pslope = float(np.polyfit(taus[fitm], np.log(gp[fitm]), 1)[0])
    check(f"A4.2' {nm}: 4-term C-line == honest integer sums, n = 2..6, every sector (worst |e|/tol <= 1)", worst <= 1.0, f"{worst:.2e}")
    check(f"A4.2' {nm} plant K(a + 1/2): |AP - honest| > 1e3 x tol", plant_ratio > 1e3, f"{plant_ratio:.1e}")
    check(f"A4.2c {nm}: Carlson type (slope of log|K_line(1 + i tau)|, tau 2..6) <= 1.0 in every sector", max(slopes) <= 1.0, f"max {max(slopes):+.3f}, min {min(slopes):+.3f}")
    check(f"A4.2c {nm} plant K + c sin(pi n): fitted type >= 2.5", pslope >= 2.5, f"{pslope:+.3f}")
    res[nm] = dict(worst_over_tol=worst, plant_ratio=plant_ratio, slopes=slopes, plant_slope=pslope)
json.dump(dict(res=res, failed=FAIL), open(os.path.join(OUT, "A42p.json"), "w"), indent=1, default=float)
print("A4.2' + A4.2c: " + ("PASS" if not FAIL else f"FAIL {FAIL}"), flush=True); sys.exit(1 if FAIL else 0)
