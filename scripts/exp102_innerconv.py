"""EXP-102 A4e convergence table: Tr M at B0W4 (plain slices, s_cut inf) with inner_path at (h, cpts) = (0.5,10), (0.25,10), (0.125,10), (0.125,16)
at s = 1, 4, and the [6, 9] nodes 6.5, 8.0; at s = 1 also the original inner (npt 40). Pass: change <= 1e-9 rel at the finest step; s = 1 agrees
with the original to <= 1e-11. [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=np.inf); Ny = S.Ny; B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
tr = lambda Bb: float(np.real(sum(np.trace(A[k] @ (Bb[k] - B1[k])) for k in range(Ny)))); res = {}
for s in (1.0, 4.0, 6.5, 8.0):
    b = 0.5 + 1j * s; v = {}
    for h, c in ((0.5, 10), (0.25, 10), (0.125, 10), (0.125, 16)): v[(h, c)] = tr(X.inner_path(S, 1.0, b, h, c))
    ks = list(v); diffs = [abs(v[ks[i + 1]] - v[ks[i]]) / abs(v[ks[-1]]) for i in range(len(ks) - 1)]
    line = f"s {s}: Tr M " + ", ".join(f"(h {h}, c {c}) {val:.12e}" for (h, c), val in v.items()) + "; successive rel changes " + ", ".join(f"{d:.1e}" for d in diffs)
    if s == 1.0: o = tr(S.inner(1.0, b)); line += f"; original inner npt 40: {o:.12e} (rel {abs(o - v[ks[-1]]) / abs(o):.1e})"
    print(line, flush=True); res[s] = dict(vals={f"{h}_{c}": val for (h, c), val in v.items()}, diffs=diffs)
json.dump(res, open(os.path.join(HERE, "exp081d_results", "exp102", "innerconv.json"), "w"), indent=1)
