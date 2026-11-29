"""EXP-101 P2-lite DIAGNOSTIC (descriptive, not registered; "why did the kill test fire"): Ny dependence of P(R) at fixed L,
and the share of the p = 0 (2D massless, antiperiodic-t) sector in d. Imports exp101_p2lite's functions unchanged. [model: Opus 5.5]"""
import sys, os, json, numpy as np
sys.argv = [sys.argv[0], "NONE"]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
src = open(os.path.join(HERE, "exp101_p2lite.py")).read().split("mode = sys.argv[1]")[0]; exec(src)
import sigma3d as S3
L = 256; RS = [4, 8, 16, 32, 64]; out = {}
for Ny in (64, 128, 256):
    r = {}
    for W in (2, 4):
        S, d = d_of(L, Ny, W)
        S0 = TorusS(L, Ny, *geometry(L, W)); S0.sl = [S0.sl[0]] + [type("E", (), {"s": [], "Rp": [], "Rm": [], "A": None})()] * (Ny - 1)
        d0 = S3.coincident_dn(S0).real                   # the p = 0 sector alone (other sectors emptied), same 1/Ny weight
        r[W] = (window_sums(d, L, W, RS), window_sums(d0, L, W, RS))
    P = {R: r[2][0][R] - r[4][0][R] for R in RS}; P0 = {R: r[2][1][R] - r[4][1][R] for R in RS}
    dl = {f"{R}->{2*R}": abs(P[2*R] - P[R]) / abs(P[2*R]) for R in RS if 2 * R in P}
    Pn = {R: P[R] - P0[R] for R in RS}; dln = {f"{R}->{2*R}": abs(Pn[2*R] - Pn[R]) / abs(Pn[2*R]) for R in RS if 2 * R in Pn}
    out[Ny] = dict(P=P, P_p0=P0, P_without_p0=Pn, delta=dl, delta_without_p0=dln)
    print(f"L {L} Ny {Ny}: P(R) {', '.join(f'{R}: {P[R]:+.4f}' for R in RS)}", flush=True)
    print(f"   p = 0 share of P(R): {', '.join(f'{R}: {P0[R] / P[R]:.3f}' for R in RS)}", flush=True)
    print(f"   delta(R -> 2R): {', '.join(f'{k} {v:.3f}' for k, v in dl.items())};  WITHOUT p = 0: {', '.join(f'{k} {v:.3f}' for k, v in dln.items())}", flush=True)
json.dump(out, open(os.path.join(OUT, "p2lite_diag.json"), "w"), indent=1, default=float)
