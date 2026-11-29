"""EXP-102 A6.4: G2 W2 residual (2.3e-8, stable under the outer C-line ladder): vary t0's discretisation ONE at a time on the dense n = 12 torus W2:
INNER path npt 64 -> 128 (residues unchanged), then RESIDUE contour M 32 -> 64 (npt 64). rhs = A_trace + Term B from G2_A5.json at cpts 24 and 48.  [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
G2 = json.load(open(os.path.join(HERE, "exp081d_results", "exp102", "G2_A5.json")))["res"]["2"]
T = X.PTorus(12, 12, 2, dense=True); B1 = T.B1(); Tsad = S3.saddle_term(T, B1).real; YA = G2["YA"]
def t0v(**kw):
    dB0 = T.inner_beta0(1.0, dn=True, **kw); return float(sum(np.trace(np.linalg.solve(B1[k], dB0[k])) for k in range(T.Ny)).real)
out = {}
for nm, kw in (("base (npt 64, M 32)", {}), ("INNER npt 128", dict(npt=128)), ("RESIDUE M 64", dict(M=64))):
    t = time.time(); t0 = t0v(**kw); lhs = 0.5 * (t0 + Tsad) - YA; r = {c: abs(lhs - G2[str(c)]["rhs"]) / abs(lhs) for c in (24, 48)}; out[nm] = dict(t0=t0, lhs=lhs, e24=r[24], e48=r[48])
    print(f"{nm:22s}: t0 {t0!r} (vs G2 stored {t0 - G2['t0']:+.3e})  lhs {lhs!r}  e_identity cpts 24 {r[24]:.3e}, cpts 48 {r[48]:.3e} ({time.time() - t:.0f} s)", flush=True)
print("base reproduces G2 t0 bitwise:", out["base (npt 64, M 32)"]["t0"] == G2["t0"], flush=True)
json.dump(out, open(os.path.join(HERE, "exp081d_results", "exp102", "A6_g2w2_t0.json"), "w"), indent=1)
# (added after the first run: npt is NOT used by inner_beta0 when dn=True, so the npt step could not change t0; the residue-contour M is the live variable)
print("M ladder (same variable, rad 1e-5):", flush=True)
for Mv in (16, 32, 64, 128, 256):
    t0 = t0v(M=Mv); lhs = 0.5 * (t0 + Tsad) - YA; print(f"   M {Mv:3d}: t0 {t0!r} (vs M 32 {t0 - G2['t0']:+.3e})  e_identity cpts 48 {abs(lhs - G2['48']['rhs']) / abs(lhs):.3e}", flush=True)
