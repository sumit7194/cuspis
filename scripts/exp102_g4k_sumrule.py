"""EXP-102 G4-K.4 control SR (registration notes G4-K.4): Fable's sum rule C[Tr M] = -2 Term B on the periodic production torus.
TrM(beta) = Sum_k Tr(B1_k^-1 dB_k) exact through A8's LR tau tensors (exp102_g2w.LR), with sigma3d inner's nodes / weights / production residues.
  SR0      : TrM (LR) == dense Sum_k Re Tr X_k at n 12 W2, s 1 / 3
  SR L     : e_SR = |1/2 C[TrM/Ny] + C[TB_node]| / |C[TB_node]| at W2, W4, cpts 24 and 48 (cline_adaptive), + the plant at W4 cpts 24   [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
from numpy.polynomial.legendre import leggauss
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); _mode = sys.argv[1:]; sys.argv = [sys.argv[0], "NONE"]
import exp102_core as X
exec(open(os.path.join(HERE, "exp102_g2w.py")).read().split("mode = sys.argv[1]")[0])           # LR, cls, ... verbatim (A8)
def TrM_node(lr, T, s, npt=40):
    beta = 0.5 + 1j * s; x, w = leggauss(npt); u = 0.5 * (x + 1); wu = 0.5 * w; nodes = []
    for ui, wi in zip(u, wu):
        nodes += [(ui * beta, (1 - ui) * beta, wi * beta), (beta + ui * (1 - beta), 1 - ui * (1 - beta), wi * (1 - beta))]
    tot = 0j
    for a1, a2, ww in nodes:
        Ka = {c: T.sl[c].K(a1) for c in lr.C}; Kb = {c: T.sl[c].K(a2) for c in lr.C}
        tot += 2 * ww * sum(lr.tau(cp, cq, K1=Ka[cp], K2=Kb[cq], const=False) for cp in lr.C for cq in lr.C)
    for cp in lr.C:
        sp = T.sl[cp]
        for j, sj in enumerate(sp.s):
            f = 2j * np.pi / np.expm1(2 * np.pi * sj); Km = {c: T.sl[c].K(beta - 1j * sj) for c in lr.C}; Kp = {c: T.sl[c].K(beta + 1j * sj) for c in lr.C}
            tot += 4 * f * sum(lr.tau(cp, cq, R1=sp.Rp[j], K2=Km[cq]) - lr.tau(cp, cq, R1=sp.Rm[j], K2=Kp[cq]) for cq in lr.C)
    return tot / lr.Ny                                                                       # = Sum_k Tr(B1_k^-1 dB_k)
def chk(name, ok, detail, fails):
    print(f"{name:<96s} {'PASS' if ok else 'FAIL'}  {detail}", flush=True)
    if not ok: fails.append(name)
fails = []; D = os.path.join(HERE, "exp081d_results", "exp102")
if _mode[0] == "SR0":
    n = 12; kern = X.kernels_3d(n, n); T = X.PTorus(n, n, 2); lr = LR(n, 2, kern, T)
    Td = X.PTorus(n, n, 2, dense=True); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]
    for s in (1.0, 3.0):
        t = time.time(); a = TrM_node(lr, T, s); ta = time.time() - t; Bb = Td.inner(1.0, 0.5 + 1j * s); b = sum(np.trace(Ad[k] @ (Bb[k] - B1d[k])) for k in range(n))
        e = abs(a.real - b.real) / abs(b.real); chk(f"SR0 n 12 W2 s {s}: LR TrM == dense Sum_k Re Tr X_k (1e-12 rel)", e <= 1e-12, f"rel {e:.1e} (LR {a.real:+.12e}, dense {b.real:+.12e}; {ta:.1f} s/node)", fails)
if _mode[0] == "SR":
    L = int(_mode[1]); kern = X.kernels_3d(L, L); out = {}
    for W in (2, 4):
        T = X.PTorus(L, L, W); lr = LR(L, W, kern, T)
        for c in (24, 48):
            t = time.time(); C_TrM, iT = X.cline_adaptive(lambda s: float(np.real(TrM_node(lr, T, s))) / lr.Ny, cpts=c); C_TB, iB = X.cline_adaptive(lr.TB_node, cpts=c)
            e = abs(0.5 * C_TrM + C_TB) / abs(C_TB); out[f"{W}_{c}"] = dict(C_TrM=C_TrM, C_TB=C_TB, e=e, smax=(iT["s_max"], iB["s_max"]))
            chk(f"SR L {L} W{W} cpts {c}: 1/2 C[TrM/Ny] + C[TB] == 0 (1e-8 rel)", e <= 1e-8, f"e {e:.2e} (1/2 C[TrM/Ny] {0.5 * C_TrM:+.12e}, C[TB] {C_TB:+.12e}; s_max {iT['s_max']}/{iB['s_max']}; {time.time() - t:.0f} s)", fails)
            if W == 4 and c == 24:
                ep = abs(0.5 * C_TrM + C_TB * (1 + 1e-5)) / abs(C_TB * (1 + 1e-5))
                chk("SR plant C[TB] x (1 + 1e-5) at W4 cpts 24: e must be >= 1e2 x tol, within x2 of predicted 1e-5", ep >= 1e-6 and 0.5 <= ep / 1e-5 <= 2, f"e {ep:.2e}", fails)
    json.dump(out, open(os.path.join(D, f"G4K_SR_L{L}.json"), "w"), indent=1)
print("FAILED: " + str(fails) if fails else "ALL SR CHECKS PASS", flush=True); sys.exit(1 if fails else 0)
