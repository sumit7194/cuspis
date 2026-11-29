"""EXP-102 A8 c2 diagnostic (decision rule in the registration, written before running): d(x) windowed vs dense at n = 12 W2 as a function of
the residue-contour radius of K's residues (1e-6 / 1e-5 / 1e-4; M 32), identical on both sides. Also the input difference |M_fft - M_dense|.   [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X; sys.argv = [sys.argv[0], "NONE"]; src = open(os.path.join(HERE, "exp102_g2w.py")).read()
exec(src[:src.index('mode = sys.argv[1]; D =')])
kern = X.kernels_3d(12, 12); Tw = X.PTorus(12, 12, 2); Td = X.PTorus(12, 12, 2, dense=True)
dM = max(np.abs(Tw.sl[p].M - Td.sl[p].M).max() / np.abs(Td.sl[p].M).max() for p in range(7)); print(f"input difference max|M_fft - M_dense|/max|M| = {dM:.1e}", flush=True)
out = dict(dM=dM, rows=[])
for r in (1e-6, 1e-5, 1e-4):
    for T in (Tw, Td):
        for sl in set(T.sl): sl.Rp = [sl.residue_K(1j * x, rad=r, M=32) for x in sl.s]; sl.Rm = [sl.residue_K(-1j * x, rad=r, M=32) for x in sl.s]
    lr = LR(12, 2, kern, Tw); dw, _ = lr.d_sig(); dd = S3.coincident_dn(Td); e = float(np.abs(dw.reshape(-1) - dd).max() / np.abs(dd).max())
    out["rows"].append(dict(rad=r, e=e)); print(f"rad {r:.0e}: max|d_w - d_dense|/max|d_dense| = {e:.2e}", flush=True)
rr = np.log10([x["rad"] for x in out["rows"]]); ee = np.log10([x["e"] for x in out["rows"]]); sl_ = float(np.polyfit(rr, ee, 1)[0]); out["slope"] = sl_
print(f"log-log slope d(log e)/d(log rad) = {sl_:+.2f} -> {'FALLS with radius (slope <= -0.7): tolerance misdesign' if sl_ <= -0.7 else 'does NOT follow the radius: REAL difference -> STOP'}", flush=True)
json.dump(out, open(os.path.join(HERE, "exp081d_results", "exp102", "A8_c2rad.json"), "w"), indent=1)
