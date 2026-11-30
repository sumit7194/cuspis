"""EXP-102 G4-K.4 POST-RESULT diagnostic (after G4K_SR_L64.out FAILED): (1) the normalisation: 1/2 C[TrM] (no /Ny) vs -C[TB];
(2) W4: is the residual the ORIGINAL straight-path inner (npt 40) unconverged at s >= 1.5 (A4e)? TrM with production's converged inner_path
nodes (exp102_core.inner_path legs, h 0.125 for s <= 12, 0.5 beyond, 10 pts/sub-panel; original npt 40 for s < 1.5, as G1 run 3) at cpts 24.   [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
from numpy.polynomial.legendre import leggauss
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); _a = sys.argv[1:]; sys.argv = [sys.argv[0], "NONE"]
src = open(os.path.join(HERE, "exp102_g4k_sumrule.py")).read(); exec(src[:src.index("fails = []")])
def path_nodes(beta, h, cpts=10):
    x, w = leggauss(cpts); u = 0.5 * (x + 1); wu = 0.5 * w; yb = beta.imag; out = []
    legs1 = [(0.0, 0.25), (0.25, 0.25 + 1j * yb), (0.25 + 1j * yb, beta)]; legs2 = [(beta, 0.75 + 1j * yb), (0.75 + 1j * yb, 0.75), (0.75, 1.0)]
    for legs, partner in ((legs1, lambda a: beta - a), (legs2, lambda a: 1 + beta - a)):
        for p, q in legs:
            m = max(1, int(np.ceil(abs(q - p) / h)))
            for k in range(m):
                lo = p + (q - p) * k / m; hi = p + (q - p) * (k + 1) / m
                for ui, wi in zip(u, wu): a1 = lo + ui * (hi - lo); out.append((a1, partner(a1), wi * (hi - lo)))   # inner_path: coef 2 wi (hi - lo)
    return out
def TrM_conv(lr, T, s):
    beta = 0.5 + 1j * s
    if s < 1.5: return TrM_node(lr, T, s)
    nodes = path_nodes(beta, 0.125 if s <= 12 else 0.5); tot = 0j
    for a1, a2, ww in nodes:
        Ka = {c: T.sl[c].K(a1) for c in lr.C}; Kb = {c: T.sl[c].K(a2) for c in lr.C}
        tot += 2 * ww * sum(lr.tau(cp, cq, K1=Ka[cp], K2=Kb[cq], const=False) for cp in lr.C for cq in lr.C)
    for cp in lr.C:
        sp = T.sl[cp]
        for j, sj in enumerate(sp.s):
            f = 2j * np.pi / np.expm1(2 * np.pi * sj); Km = {c: T.sl[c].K(beta - 1j * sj) for c in lr.C}; Kp = {c: T.sl[c].K(beta + 1j * sj) for c in lr.C}
            tot += 4 * f * sum(lr.tau(cp, cq, R1=sp.Rp[j], K2=Km[cq]) - lr.tau(cp, cq, R1=sp.Rm[j], K2=Kp[cq]) for cq in lr.C)
    return tot / lr.Ny
L = 64; kern = X.kernels_3d(L, L); r = json.load(open(os.path.join(HERE, "exp081d_results", "exp102", "G4K_SR_L64.json")))
for W in (2, 4):
    e1 = abs(r[f"{W}_24"]["C_TrM"] * 0.5 * L + r[f"{W}_24"]["C_TB"]) / abs(r[f"{W}_24"]["C_TB"])
    print(f"(1) W{W} cpts 24, ORIGINAL inner: |1/2 C[TrM] + C[TB]| / |C[TB]| = {e1:.2e}  (ratio -C[TB] / (1/2 C[TrM/Ny]) = {-r[f'{W}_24']['C_TB'] / (0.5 * r[f'{W}_24']['C_TrM']):.6f})", flush=True)
T = X.PTorus(L, L, 4); lr = LR(L, 4, kern, T)
for s in (1.5, 3.0, 6.0, 9.0):
    t = time.time(); a = TrM_node(lr, T, s).real; b = TrM_conv(lr, T, s).real
    print(f"(2) W4 s {s}: TrM original npt 40 {a:+.12e} vs inner_path {b:+.12e}: rel {abs(a - b) / abs(b):.1e} ({time.time() - t:.0f} s)", flush=True)
t = time.time(); C_TrM, iT = X.cline_adaptive(lambda s: float(np.real(TrM_conv(lr, T, s))), cpts=24); C_TB = r["4_24"]["C_TB"]
print(f"(2) W4 cpts 24, CONVERGED inner_path: 1/2 C[TrM] {0.5 * C_TrM:+.12e} vs -C[TB] {-C_TB:+.12e}: rel {abs(0.5 * C_TrM + C_TB) / abs(C_TB):.2e} (s_max {iT['s_max']}; {time.time() - t:.0f} s)", flush=True)
