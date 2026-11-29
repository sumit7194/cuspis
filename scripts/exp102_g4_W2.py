"""EXP-102 G4 prep W2 (registration note above): windowed vs full g and Tr M on the clean dense n = 32 W2 torus, R = 4 / 6 / 8, panels to s = 3.
  PROBE n : one node (s = 1) full + windowed R 4, wall time and peak RSS (for the >= 3-size projection)
  RUN     : the measurement and the numeric decision rule                                                   [model: Opus 5.5]"""
import sys, os, json, time, resource, warnings, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X
warnings.simplefilter("ignore"); rss = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 30
def gt(T, A, B1, s, n):
    Bb = T.inner(1.0, 0.5 + 1j * s); g = 0.0; tr = 0.0; neg = 0
    for k in range(n):
        Mk = A[k] @ (Bb[k] - B1[k]); sg, ld = np.linalg.slogdet(np.eye(T.N) + Mk); g += ld; tr += complex(np.trace(Mk)).real; neg += complex(sg).real < 0
    del Bb; return g, tr, int(neg)
mode = sys.argv[1]
if mode == "PROBE":
    n = int(sys.argv[2]); W = 2; t = time.time(); kern = X.kernels_3d(n, n); Td = X.PTorus(n, n, W, dense=True); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]
    t1 = time.time(); gt(Td, Ad, B1d, 1.0, n); tf = time.time() - t1
    Tw = X.PTorus(n, n, W, R=4); Bw = X.Binv_window(Tw, kern); B1w = Tw.B1(); t1 = time.time(); gt(Tw, Bw, B1w, 1.0, n); tw = time.time() - t1
    print(f"PROBE n {n}: setup {t1 - t - tf - tw:.0f} s; full node {tf:.1f} s; windowed R4 node {tw:.1f} s; peak RSS {rss():.2f} GiB", flush=True)
if mode == "RUN":
    n, W = 32, 2; SEG = (0.0, 0.5, 1.5, 3.0); nodes = X.cline_nodes(12, SEG); kern = X.kernels_3d(n, n)
    Td = X.PTorus(n, n, W, dense=True); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]
    Tw = {R: X.PTorus(n, n, W, R=R) for R in (4, 6, 8)}; Bw = {R: X.Binv_window(Tw[R], kern) for R in Tw}; B1w = {R: Tw[R].B1() for R in Tw}
    rows = []; t0 = time.time()
    for s, w in nodes:
        r = dict(s=s, w=w, full=gt(Td, Ad, B1d, s, n)); r.update({R: gt(Tw[R], Bw[R], B1w[R], s, n) for R in Tw}); rows.append(r)
        print(f"s {s:6.4f}: g full {r['full'][0]:+.6e} (neg {r['full'][2]}) | " + " | ".join(f"R{R} rel {abs(r[R][0] - r['full'][0]) / abs(r['full'][0]):.1e} neg {r[R][2]}" for R in Tw) + f" ({time.time() - t0:.0f} s, RSS {rss():.2f} GiB)", flush=True)
        json.dump([dict(s=x["s"], w=x["w"], full=x["full"], **{f"R{R}": x[R] for R in Tw}) for x in rows], open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp081d_results", "exp102", "G4_W2.json"), "w"), indent=1)
    Cf = sum(r["w"] * r["full"][0] for r in rows); E = {R: sum(r["w"] * (r[R][0] - r["full"][0]) for r in rows) for R in Tw}
    print(f"\nC[g] over s <= 3: full {Cf:+.10e}; weighted window error R4 {E[4]:+.3e} R6 {E[6]:+.3e} R8 {E[8]:+.3e} (rel {abs(E[4] / Cf):.2e} / {abs(E[6] / Cf):.2e} / {abs(E[8] / Cf):.2e})", flush=True)
    for lo, hi in zip(SEG[:-1], SEG[1:]):
        sub = [r for r in rows if lo <= r["s"] < hi]; print(f"   panel [{lo:g}, {hi:g}]: full {sum(r['w'] * r['full'][0] for r in sub):+.3e}; diff " + ", ".join(f"R{R} {sum(r['w'] * (r[R][0] - r['full'][0]) for r in sub):+.2e}" for R in Tw), flush=True)
    a = abs(E[4]) > abs(E[6]) > abs(E[8]); b = abs(E[8] / Cf) <= 2e-5; c = all(r[R][2] == 0 for r in rows for R in (6, 8))
    print(f"(a) monotone fall across R 4/6/8: {a};  (b) R8 rel <= 2e-5: {b} ({abs(E[8] / Cf):.2e});  (c) no negative-det node at R >= 6: {c}  ->  ROUTE: {'RESTRICTED WINDOW' if (a and b and c) else 'FULL-TORUS KRYLOV'}", flush=True)
