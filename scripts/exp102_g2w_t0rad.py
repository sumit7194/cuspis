"""EXP-102 A8 follow-up (descriptive; Bridge): W4 L = 64 residual vs the residue radius of K's residues used INSIDE the low-rank t0 ONLY
(1e-6 / 1e-5 / 1e-4; M 32). T_sad, Y_A, A_trace and Term B are held at their A8_run64 values (cpts 24). One variable.   [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X; ARGS = sys.argv[1:]; sys.argv = [sys.argv[0], "NONE"]; src = open(os.path.join(HERE, "exp102_g2w.py")).read()
exec(src[:src.index('mode = sys.argv[1]; D =')])
R = json.load(open(os.path.join(HERE, "exp081d_results", "exp102", "A8_run64.json")))["res"]["4"]; rhs = R["24"]["rhs"]; Ts, YA = R["Tsad"], R["YA"]
kern = X.kernels_3d(64, 64); T = X.PTorus(64, 64, 4); lr = LR(64, 4, kern, T); out = []
t0b = lr.t0(); print(f"t0 production residues (control: == A8 run {R['t0']!r}): {t0b!r} -> {'PASS' if abs(t0b - R['t0']) <= 1e-12 * abs(R['t0']) else 'DIFFERS'}", flush=True)
for r in [float(x) for x in (ARGS[0].split(",") if ARGS else ["1e-6", "1e-5", "1e-4"])]:
    for sl in set(T.sl): sl.Rp = [sl.residue_K(1j * x, rad=r, M=32) for x in sl.s]; sl.Rm = [sl.residue_K(-1j * x, rad=r, M=32) for x in sl.s]
    t0 = lr.t0(); lhs = 0.5 * (t0 + Ts) - YA; e = abs(lhs - rhs) / abs(lhs); out.append(dict(rad=r, t0=t0, e=e))
    print(f"t0 residue rad {r:.0e}: t0 {t0!r} (vs run {t0 - R['t0']:+.3e})  e_identity (cpts 24) {e:.3e}", flush=True)
json.dump(out, open(os.path.join(HERE, "exp081d_results", "exp102", ("A8_t0rad_ext.json" if ARGS else "A8_t0rad.json")), "w"), indent=1)
