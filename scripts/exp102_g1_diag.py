"""EXP-102 G1 DIAGNOSTIC (descriptive; why G1 failed at B0W4): C[Tr M_beta] at B0W4 with
  (a) the production install (exp081c exact residues), s_cut = 3   (b) the production install, s_cut = inf
  (c) plain slices with the A4.3 fixed reciprocal filter and refined residues (r = 1e-3, M = 64), s_cut = inf
against the C-line target +14.54823745457646 (gate (a) Q_B0W4.json). Usage: exp102_g1_diag.py a|b|c  [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp081c_numerics as C, exp102_core as X
arm = sys.argv[1]; sys.argv = [sys.argv[0]]
exec(open(os.path.join(HERE, "exp102_a43.py")).read().split("S = S3.Strip3D")[0])              # relaxed_s
S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=(3.0 if arm == "a" else np.inf))
if arm in "ab": C.install(S, refine="auto", lowrank=True, rank_drop=0)
else:
    for sl in set(S.sl):
        sl.s = relaxed_s(sl); sl.Rp = [sl.residue_K(1j * s, rad=1e-3, M=64) for s in sl.s]; sl.Rm = [sl.residue_K(-1j * s, rad=1e-3, M=64) for s in sl.s]
Ny = S.Ny; B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
def TrM(s):
    Bb = S.inner(1.0, 0.5 + 1j * s); return float(np.real(sum(np.trace(A[k] @ (Bb[k] - B1[k])) for k in range(Ny))))
tot, info = X.cline_adaptive(TrM) if os.environ.get("G1EXT") else (sum(w * TrM(s) for s, w in X.cline_nodes(12)), {})
tgt = 14.54823745457646; print(f"G1 diag arm {arm}: C[Tr M] = {tot!r}; target {tgt!r}; rel {abs(tot - tgt) / tgt:.3e}", flush=True)
sfx = "_ext" if os.environ.get("G1EXT") else ""; print(f"   tail info {info}", flush=True)
json.dump(dict(arm=arm, CTrM=tot, rel=abs(tot - tgt) / tgt, info=info), open(os.path.join(HERE, "exp081d_results", "exp102", f"G1diag_{arm}{sfx}.json"), "w"), default=float)
