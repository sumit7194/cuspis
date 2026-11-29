"""EXP-102 A6.4 (Bridge GO): G2 W2 residual, the residue-contour RADIUS, one variable: rad 1e-5 -> 1e-4 -> 1e-3 at M 64 (dense n = 12 torus W2).  [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import sigma3d as S3, exp102_core as X
G2 = json.load(open(os.path.join(HERE, "exp081d_results", "exp102", "G2_A5.json")))["res"]["2"]
T = X.PTorus(12, 12, 2, dense=True); B1 = T.B1(); Tsad = S3.saddle_term(T, B1).real; YA = G2["YA"]; out = {}
mins = min(abs(a - b) for sl in T.sl for a in sl.s for b in sl.s if a != b) if any(len(sl.s) > 1 for sl in T.sl) else None
print(f"smallest pole spacing within a sector {mins}; smallest s {min(min(sl.s) for sl in T.sl if sl.s):.4f}", flush=True)
for rad in (1e-5, 1e-4, 1e-3):
    dB0 = T.inner_beta0(1.0, dn=True, rad=rad, M=64); t0 = float(sum(np.trace(np.linalg.solve(B1[k], dB0[k])) for k in range(T.Ny)).real)
    lhs = 0.5 * (t0 + Tsad) - YA; e = abs(lhs - G2["48"]["rhs"]) / abs(lhs); out[rad] = dict(t0=t0, e48=e)
    print(f"rad {rad:.0e} (M 64): t0 {t0!r} (vs G2 stored rad 1e-5 M 32: {t0 - G2['t0']:+.3e})  e_identity (cpts 48) {e:.3e}", flush=True)
json.dump(out, open(os.path.join(HERE, "exp081d_results", "exp102", "A6_g2w2_rad.json"), "w"), indent=1)
