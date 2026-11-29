"""EXP-102 gate (a) DIAGNOSTIC 2 (descriptive): B0W4 at s_cut = inf with the registered EXP-087 cluster fix ON (CUSPIS_087=1 read at
sigma3d import): t0 via inner_beta0 with intra-slice pole clusters handled; report cluster counts. [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp081c_numerics as C
assert S3.INNER_BETA0_087, "run with CUSPIS_087=1"
D_ = os.path.join(HERE, "exp081d_results"); q = json.load(open(os.path.join(D_, "exp102a", "Q_B0W4.json")))
dg = json.load(open(os.path.join(D_, "exp102a", "diag_B0W4.json")))["inf"]
S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=np.inf); C.install(S, refine="auto", lowrank=True, rank_drop=0)
ncl = sum(len(S3.clusters_087(sl.s, 1e-5, S.s_cut)) for sl in S.sl[:9])
t0 = C.t0_term(S, S.B1()); lhs = t0 - dg["T0p"]; e = abs(lhs - q["rhs"]) / abs(lhs)
print(f"B0W4 s_cut inf, EXP-087 fix ON: multi-member clusters (unique sectors) {ncl}; t0 {t0!r} (OFF: {dg['t0']!r}); t0 - T0' {lhs!r} vs {q['rhs']!r}; e {e:.3e}", flush=True)
