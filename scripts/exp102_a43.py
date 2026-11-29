"""EXP-102 A4.3 (registration A4, 9de3491): test the KN n = 1 diagnosis at B0W4, per sector.
(i) relaxed reciprocal-pair filter in _poles (accept real z in (0, 1) whose reciprocal matches to 1e-3 rel instead of 1e-6 abs): pole counts and
    the n = 1 error; prediction: p = 6 regains its 4th pole and its error drops to its neighbours' level (2.6e-4 / 2.2e-3).
(ii) residues refined (contour radius 1e-3 and 1e-2, M = 64; aliasing ~ (r/d)^M with d ~ 0.17): prediction: the n = 1 error falls
    in step with the residue radius-dependence.  [model: Opus 5.5]"""
import sys, os, json, numpy as np, scipy.linalg as sla
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3
OUT = os.path.join(HERE, "exp081d_results", "exp102")
def relaxed_s(sl):
    W = sl.W; n2 = 2 * W; C1 = np.zeros((n2, n2)); C0 = np.zeros((n2, n2)); Cm = np.zeros((n2, n2))
    for j in range(W): C1[2 * j + 1, 2 * j] = -1; C0[2 * j + 1, 2 * j] = 1; Cm[2 * j, 2 * j + 1] = -1; C0[2 * j, 2 * j + 1] = 1
    A2, A1, A0 = sl.M @ C1, np.eye(n2) + sl.M @ C0, sl.M @ Cm; Z = np.zeros((n2, n2)); I = np.eye(n2)
    ev = sla.eig(np.block([[Z, I], [-A0, -A1]]), np.block([[I, Z], [Z, A2]]), right=False); ev = ev[np.isfinite(ev)]
    cand = sorted([z.real for z in ev if abs(z.imag) < 1e-8 * abs(z) and 0 < z.real < 1 and np.min(np.abs(ev * z - 1)) < 1e-3], reverse=True)
    merged = []
    for z in cand:
        if not merged or abs(z - merged[-1]) > 1e-7 * z: merged.append(z)
    return [-np.log(z) / (2 * np.pi) for z in merged]
def n1_err(sl, s_list, rad, M):
    a = np.arange(400) / 400; I0 = sum(sl.K(ai) for ai in a) / len(a)
    Rp = [sl.residue_K(1j * s, rad=rad, M=M) for s in s_list]; Rm = [sl.residue_K(-1j * s, rad=rad, M=M) for s in s_list]
    k1 = I0 + sum((2j * np.pi) * (p - m) / (np.exp(2 * np.pi * s) - 1) for s, p, m in zip(s_list, Rp, Rm))
    return float(np.abs(k1).max() / np.abs(I0).max()), Rp
S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=np.inf); res = {}
for p in range(9):
    sl = S.sl[p]; s0 = list(sl.s); s1 = relaxed_s(sl)
    rad0 = [min(1e-6, 0.3 * min([abs(a - b) for b in s0 if b != a] + [1.0])) for a in s0]
    e_orig = float(np.abs((sum(sl.K(ai) for ai in np.arange(400) / 400) / 400) + sum((2j * np.pi) * (Rp - Rm) / (np.exp(2 * np.pi * s) - 1)
              for s, Rp, Rm in zip(sl.s, sl.Rp, sl.Rm))).max() / np.abs(sum(sl.K(ai) for ai in np.arange(400) / 400) / 400).max())
    e_relax6, R6 = n1_err(sl, s1, 1e-6, 32); e_r3, R3 = n1_err(sl, s1, 1e-3, 64); e_r2, R2 = n1_err(sl, s1, 1e-2, 64)
    dres = max(np.abs(a - b).max() / np.abs(b).max() for a, b in zip(R3, R2))
    res[p] = dict(npoles_orig=len(s0), npoles_relaxed=len(s1), e_orig=e_orig, e_relaxed_r1e6=e_relax6, e_r1e3=e_r3, e_r1e2=e_r2, residue_r3_vs_r2=dres)
    print(f"p {p}: poles {len(s0)} -> {len(s1)} (relaxed); n=1 err: original {e_orig:.2e}; relaxed r 1e-6 M 32 {e_relax6:.2e}; r 1e-3 M 64 {e_r3:.2e}; "
          f"r 1e-2 M 64 {e_r2:.2e}; residue change r 1e-3 vs 1e-2 {dres:.1e}", flush=True)
json.dump(res, open(os.path.join(OUT, "A43.json"), "w"), indent=1)
