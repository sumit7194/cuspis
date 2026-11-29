"""EXP-101 amendment 2 (POST-RESULT; notes/EXP-101_registration.md section A2): y INFINITE by momentum quadrature.
P1 (FIRST): free kappa_lat(W, 2W; infinite x, t, y) / kappa_free from an infinite-(x, t)-lattice G0 (1D k-integral) at the cut
sites, y by clustered Gauss quadrature (q = pi u^c), the twisted 2W x 2W log det of sigma3d.FreeStrip (gk, C_line, S = 1/2 C[g]).
P2-yinf: the P2-lite kill test (amendment 1) with the periodic y-sector sum replaced by the same quadrature; torus in (x, t)
(periodic x, antiperiodic t) as in P2-lite. Functions are taken unchanged from exp101_p2lite.py (prefix exec).
Modes: P1CONTROLS | P1 | P2CONTROLS | P2RUN   -> exp081d_results/exp101/    [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); MODE = sys.argv[1]
exec(open(os.path.join(HERE, "exp101_p2lite.py")).read().split("mode = sys.argv[1]")[0])          # kernel, gval, TorusSlice, window_sums, geometry, check, FAIL, OUT
import sigma3d as S3
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
KFREE = 0.0396481
def qnodes(nq, c=3):                                  # q = pi u^c on u in (0, 1), even integrand -> weight 2 dq / (2 pi)
    u, w = leggauss(nq); u = 0.5 * (u + 1); w = 0.5 * w; q = np.pi * u ** c; dq = c * np.pi * u ** (c - 1) * w
    return q, 2 * dq / (2 * np.pi)
def m2q(q): return 4.0 * np.sin(q / 2) ** 2           # = 2 - 2 cos q without cancellation (2 - 2 cos q underflows to 0 at q ~ 1e-9)
def Ginf(dx, dt, m2):                                 # infinite 2D lattice Green's function of (4 + m2) - hopping
    def f(k):                                         # x = cosh(mu) - 1 = (m2 + 4 sin^2(k/2))/2; mu = 2 asinh(sqrt(x/2)); sinh mu = sqrt(x (x + 2))
        x = 0.5 * (m2 + 4.0 * np.sin(k / 2) ** 2); mu = 2.0 * np.arcsinh(np.sqrt(x / 2)); return np.cos(k * dx) * np.exp(-mu * abs(dt)) / (2.0 * np.sqrt(x * (x + 2)))
    a = np.sqrt(m2) if m2 > 0 else 1e-300; edges = [0.0]; e = min(a, np.pi)
    while e < np.pi: edges.append(e); e *= 10.0
    edges.append(np.pi); tot = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        if hi > lo: tot += quad(f, lo, hi, epsabs=1e-17, epsrel=1e-14, limit=200)[0]
    return tot / np.pi
def M_inf(W, m2):                                     # 2W x 2W block at the cut sites, basis (l_j, u_j) as sigma3d (l = (x, 0), u = (x, 1))
    pts = [(x, t) for x in range(W) for t in (0, 1)]; cache = {}
    def g(a, b):
        key = (abs(a[0] - b[0]), abs(a[1] - b[1]))
        if key not in cache: cache[key] = Ginf(key[0], key[1], m2)
        return cache[key]
    return np.array([[g(a, b) for b in pts] for a in pts])
class FS(S3.FreeStrip):                               # FreeStrip's gk / C on a supplied list of M blocks with quadrature weights
    def __init__(self, Ms, kw, W): self.Ms, self.kw, self.W = Ms, np.asarray(kw), W
    def S_per_L(self, cpts=12, smax=6.0): return 0.5 * np.sum(self.kw * S3.C_line(self.gk, nseg=(0.0, 0.5, 1.5, 3.0, smax), npt=cpts))
def S_inf(W, nq=48, c=3):
    q, kw = qnodes(nq, c); return float(FS([M_inf(W, m2q(qi)) for qi in q], kw, W).S_per_L().real)
def kappa(Sa, Sb, a, b): return -(Sa - Sb) / (1 / a - 1 / b)
def d_yinf(L, W, nq=64, c=3, s_cut=3.0, drop=None):
    q, kw = qnodes(nq, c); cutx, tcut = geometry(L, W); d = np.zeros(L * L)
    for j, (qi, wi) in enumerate(zip(q, kw)):
        sl = TorusSlice(L, m2q(qi), cutx, tcut)
        if drop is not None and j == int(np.argmax(kw)):          # amendment 2, A2.9: the plant sits at the LARGEST-weight q node
            jj = int(np.argmax([np.abs(R).max() for R in sl.Rp])); sl.s = [v if i != jj else np.inf for i, v in enumerate(sl.s)]
        one = type("S1", (), {})(); one.sl, one.N, one.Ny, one.s_cut = [sl], L * L, 1, s_cut
        d += wi * S3.coincident_dn(one).real
    return d
def B1hat0_yinf(L, nq=64, c=3):
    q, kw = qnodes(nq, c); return float(sum(wi * 2 * np.sum(kernel(L, m2q(qi)) ** 2) for qi, wi in zip(q, kw)))
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)

if MODE == "P1CONTROLS":
    # KA-box: the FS path with FreeStripK's own box M blocks and weights == FreeStripK.S_per_L (T(1), W = 2)
    fk = S3.FreeStripK(18, 8, [8, 9], 3, nk=48); a = FS(fk.Ms, fk.kw, 2).S_per_L(); b = fk.S_per_L(cpts=12)
    check("P1 KA-box: FS path on FreeStripK's box blocks == FreeStripK.S_per_L (T(1), W 2; 1e-12 rel)", abs(a - b) <= 1e-12 * abs(b), f"{a.real!r} vs {b.real!r}")
    # lattice identity: (4 + m2) G(0,0) - [G(1,0) + G(-1,0) + G(0,1) + G(0,-1)] = 1 and = 0 at (1, 0), (2, 1), at 3 masses
    for m2 in (m2q(1e-9), m2q(1e-3), m2q(0.3), m2q(2.0)):
        r = [(4 + m2) * Ginf(x, t, m2) - (Ginf(x + 1, t, m2) + Ginf(x - 1, t, m2) + Ginf(x, t + 1, m2) + Ginf(x, t - 1, m2)) - (1.0 if (x, t) == (0, 0) else 0.0) for x, t in ((0, 0), (1, 0), (2, 1))]
        check(f"P1 lattice identity (-Delta + m2) G = delta at m2 = {m2:.2e} (3 sites, 1e-12 abs)", max(map(abs, r)) <= 1e-12, f"{max(map(abs, r)):.1e}")
    # plant: M x (1 + 1e-3) at one q node moves kappa(2, 4) by > 10 x the nq 48 -> 64 drift
    q, kw = qnodes(48); M2 = [M_inf(2, m2q(x)) for x in q]; M4 = [M_inf(4, m2q(x)) for x in q]
    k0 = kappa(FS(M2, kw, 2).S_per_L().real, FS(M4, kw, 4).S_per_L().real, 2, 4)
    M2p = list(M2); M2p[10] = M2p[10] * (1 + 1e-3); kp = kappa(FS(M2p, kw, 2).S_per_L().real, FS(M4, kw, 4).S_per_L().real, 2, 4)
    k64 = kappa(S_inf(2, 64), S_inf(4, 64), 2, 4); drift = abs(k64 - k0)
    check("P1 plant: M x (1 + 1e-3) at one q node moves kappa by > 10 x the nq drift", abs(kp - k0) > 10 * drift, f"plant {abs(kp - k0):.2e} vs drift {drift:.2e}")
    print("P1CONTROLS: " + ("all PASS" if not FAIL else f"FAILED {FAIL}"), flush=True); sys.exit(1 if FAIL else 0)

if MODE == "P1":
    res = {}
    for k, (a, b), band in ((1, (2, 4), (0.9521, 0.9663)), (2, (4, 8), (0.9950, 1.0090))):
        r = {}
        for nq, c in ((32, 3), (48, 3), (64, 3), (64, 2)):
            r[f"nq{nq}_c{c}"] = kappa(S_inf(a, nq, c), S_inf(b, nq, c), a, b) / KFREE
        prim = r["nq64_c3"]; drift = max(abs(v - prim) for v in r.values())
        reading = ("INCONCLUSIVE (numerics)" if drift >= 1e-4 else "PASS" if band[0] <= prim <= band[1] else "FAIL")
        res[k] = dict(ratio=prim, arms=r, drift=drift, band=band, reading=reading)
        print(f"P1 k = {k} (W {a}, {b}): kappa_lat(inf)/kappa_free = {prim:.6f}; arms {', '.join(f'{kk} {v:.6f}' for kk, v in r.items())}; "
              f"drift {drift:.1e}; band [{band[0]}, {band[1]}] -> {reading}", flush=True)
    json.dump(res, open(os.path.join(OUT, "p1.json"), "w"), indent=1, default=float)
    sys.exit(0 if all(v["reading"] == "PASS" for v in res.values()) else 3)

if MODE == "P2CONTROLS":
    # known answer: at fixed L, y-quadrature == the periodic sum at Ny >> L (antiperiodic t gaps every sector; trapezoid converges)
    L = 64; RS = [4, 8, 16]
    for W in (2, 4):
        dq = d_yinf(L, W, 64, 3, s_cut=np.inf); _, dp = d_of(L, 512, W, s_cut=np.inf)      # s_cut inf: d_q analytic in q (no pole crossing s_cut)
        wq, wp = window_sums(dq, L, W, RS), window_sums(dp, L, W, RS)
        e = max(abs(wq[R] - wp[R]) / abs(wp[R]) for R in RS)
        check(f"P2 KA: y-quadrature (nq 64) == periodic Ny 512 window sums at L 64, W {W} (1e-6 rel)", e <= 1e-6, f"{e:.1e}")
    Bq, Bp = B1hat0_yinf(L), B1hat0(L, 512); check("P2 KA: y-quadrature Bhat1_0(0) == periodic Ny 512 at L 64 (1e-6 rel)", abs(Bq - Bp) <= 1e-6 * abs(Bp), f"{abs(Bq - Bp) / abs(Bp):.1e}")
    # plant: drop the largest-residue pole at the first q node (W 2) -> P(R = 4) moves by > 1e-3 rel  (L 32)
    d2, d4 = d_yinf(32, 2), d_yinf(32, 4); P = window_sums(d2, 32, 2, [4])[4] - window_sums(d4, 32, 4, [4])[4]
    d2p = d_yinf(32, 2, drop=True); Pp = window_sums(d2p, 32, 2, [4])[4] - window_sums(d4, 32, 4, [4])[4]
    check("P2 plant: dropping a pole at the largest-weight q node moves P(R = 4) by > 1e-3 rel", abs(Pp - P) > 1e-3 * abs(P), f"{abs(Pp - P) / abs(P):.2e}")
    print("P2CONTROLS: " + ("all PASS" if not FAIL else f"FAILED {FAIL}"), flush=True); sys.exit(1 if FAIL else 0)

if MODE == "P2RUN":
    RS = [4, 8, 16, 32, 64, 128]; res = {}
    arms = [(512, 64, 3, 3.0), (256, 64, 3, 3.0), (256, 96, 3, 3.0), (256, 64, 2, 3.0), (256, 64, 3, np.inf), (128, 64, 3, 3.0)]
    for L, nq, c, sc in arms:
        key = f"L{L}_nq{nq}_c{c}_sc{sc}"; t = time.time(); Rs = [R for R in RS if 2 * R + 4 <= L]
        d2, d4 = d_yinf(L, 2, nq, c, sc), d_yinf(L, 4, nq, c, sc); Bh = B1hat0_yinf(L, nq, c)
        P = {R: window_sums(d2, L, 2, Rs)[R] - window_sums(d4, L, 4, Rs)[R] for R in Rs}
        dl = {f"{R}->{2*R}": abs(P[2 * R] - P[R]) / abs(P[2 * R]) for R in Rs if 2 * R in P}
        res[key] = dict(P=P, delta=dl, sigdot_per_layer={2: 2 * float(d2.sum()) / Bh, 4: 2 * float(d4.sum()) / Bh}, Bhat1_0=Bh, sec=time.time() - t)
        print(f"{key}: P(R) {', '.join(f'{R}: {v:+.6e}' for R, v in P.items())}; delta {', '.join(f'{k} {v:.4f}' for k, v in dl.items())}; "
              f"Sum sigma-dot per layer W2 {res[key]['sigdot_per_layer'][2]:+.6f} W4 {res[key]['sigdot_per_layer'][4]:+.6f} ({res[key]['sec']:.0f}s)", flush=True)
    json.dump(res, open(os.path.join(OUT, "p2_yinf.json"), "w"), indent=1, default=float); print("P2RUN written", flush=True)
