"""EXP-102 A4h(d0) (registration A4h(d), a042c7c): the gate-(a) target's own convergence at B0W4.
2 Tr(B1^-1 Qdot) and T0'_line [= 4 Ny Sum Ar o Gr o real(Ddot_line), Ddot_line = C[1/2 (Delta(1/2+is) + Delta(1/2-is))]], with the SAME installed S and
normalisation as exp102a_gate.py, on (i) the 48-node line (0-0.5-1.5-3-6, cpts 12; control: rhs == stored -14.54823745457646 to <= 1e-12),
(ii) the A4d extended adaptive line (SEG_EXT, tail rule 1e-9) at cpts 12, (iii) the same at cpts 24.   [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp081c_numerics as C, exp102_core as X
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
D_ = os.path.join(HERE, "exp081d_results"); Q = json.load(open(os.path.join(D_, "exp102a", "Q_B0W4.json"))); C1R4 = 14.548157508504
S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=3.0); C.install(S, refine="auto", lowrank=True, rank_drop=0); Ny = S.Ny
t0 = json.load(open(os.path.join(D_, "sigma_W4_P4_box4_c2_cp12_sc3.0_dd0_gL8_gR8_hT4_Ny16_ckpt.json")))["t0"]
def real(Fp): return np.fft.fft(Fp, axis=0) / Ny
B1 = S.B1(); G0 = np.array([sl.G0 for sl in S.sl], dtype=complex); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)]); Ar, Gr = real(A), real(G0)
def F(s):
    Dp = np.array([sl.G(0.5 + 1j * s) - sl.G0 for sl in S.sl]); Dm = np.array([sl.G(0.5 - 1j * s) - sl.G0 for sl in S.sl])
    rq = 2 * Ny * complex(np.sum(Ar * real(Dp) * real(Dm))).real; t0p = 4 * Ny * float(np.real(np.sum(Ar * Gr * real(0.5 * (Dp + Dm)))))
    return np.array([rq, t0p])
out = {}
def line(seg, cpts): return sum(w * F(s) for s, w in X.cline_nodes(cpts, seg))
t = time.time(); r48 = line((0.0, 0.5, 1.5, 3.0, 6.0), 12); e0 = abs(r48[0] - Q["rhs"]) / abs(Q["rhs"])
print(f"(i) 48-node line: 2 Tr(B1^-1 Qdot) {r48[0]!r} vs stored {Q['rhs']!r} (rel {e0:.1e}) -> control {'PASS' if e0 <= 1e-12 else 'FAIL'}; T0'_line {r48[1]!r}; "
      f"t0 - T0' - rhs {t0 - r48[1] - r48[0]:+.3e} ({time.time() - t:.0f} s)", flush=True)
out["i"] = dict(rhs=r48[0], T0p=r48[1], ctrl=e0)
for cp in (12, 24):
    t = time.time(); tot, info = X.cline_adaptive(F, cpts=cp)
    parts = [sum(w * F(s) for s, w in X.cline_nodes(cp, (lo, hi))) for lo, hi in zip(X.SEG_EXT[:-1], X.SEG_EXT[1:]) if hi <= info["s_max"]]
    tgt = -tot[0]; e = abs(C1R4 - tgt) / tgt
    print(f"({'ii' if cp == 12 else 'iii'}) extended line cpts {cp} (s_max {info['s_max']}, last {info['last_rel']:.1e}): 2 Tr(B1^-1 Qdot) {tot[0]!r} (vs (i) {tot[0] - r48[0]:+.3e}); "
          f"T0'_line {tot[1]!r} (vs (i) {tot[1] - r48[1]:+.3e}); t0 - T0' - rhs {t0 - tot[1] - tot[0]:+.3e}; G1 run 4 vs this target: e {e:.3e} ({time.time() - t:.0f} s)", flush=True)
    print("     per panel rhs: " + ", ".join(f"[{lo:g},{hi:g}] {p[0]:+.6e}" for (lo, hi), p in zip(zip(X.SEG_EXT[:-1], X.SEG_EXT[1:]), parts)), flush=True)
    out[f"c{cp}"] = dict(rhs=tot[0], T0p=tot[1], info=info, parts=[p.tolist() for p in parts], e_G1r4=e)
json.dump(out, open(os.path.join(D_, "exp102", "A4h_d0.json"), "w"), indent=1, default=float)
