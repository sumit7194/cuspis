"""EXP-102 gate (a) diagnostic (registration notes/EXP-102a_diag_registration.md, bbe0f3c): locate the 1.7% at B0W4. [model: Opus 5.5]
(1) honest integer-n B_n^(0) vs the code's continued inner_beta0(n), n = 1, 2, 3 (s_cut inf; s_cut 3 descriptive)
(2) single-factor C-line rule: D_line = 1/2 C[Delta^(a) + Delta^(-a)] vs pole-tail D (s_cut inf), diag and off-diag, T0' both
(3) second arm: convention-A W4P4 pole census; gate (a) there if all poles are in-cut."""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp081c_numerics as C
from numpy.polynomial.legendre import leggauss
D_ = os.path.join(HERE, "exp081d_results"); OUT = os.path.join(D_, "exp102a"); res = {}
def build(Lx, cut, sc, hT=4, Ny=16):
    S = S3.Strip3D(Lx, 2 * hT, Ny, cut, hT - 1, s_cut=sc); C.install(S, refine="auto", lowrank=True, rank_drop=0); return S
def honest(S, n):
    acc = np.zeros((S.Ny, S.N, S.N), dtype=complex); Fa = np.empty_like(acc); Fb = np.empty_like(acc)
    for k in range(n): S.Garr(k / n, Fa); S.Garr(-k / n, Fb); S.conv_into(acc, Fa, Fb, 2.0 / (n * S.Ny))
    return acc
for sc in (np.inf, 3.0):
    S = build(20, [8, 9, 10, 11], sc)
    for n in (1, 2, 3):
        h = honest(S, n); c = S.inner_beta0(float(n)); e = float(np.abs(c - h).max() / np.abs(h).max())
        res[f"intn_sc{sc}_n{n}"] = e; print(f"(1) B0W4 s_cut {sc}: n = {n}: max|continued - honest| / max|honest| = {e:.3e}", flush=True)
# (2) single-factor C-line rule at s_cut inf
S = build(20, [8, 9, 10, 11], np.inf); Ny, N = S.Ny, S.N
Dp = np.zeros((Ny, N, N), dtype=complex)
for p, sp in enumerate(S.sl):
    for j, sj in enumerate(sp.s):
        for R, a0, up in ((sp.Rp[j], 1j * sj, True), (sp.Rm[j], -1j * sj, False)): Dp[p] += (2j * np.pi) * sp.Rfull(R) * S3._kdn(a0, up)
x, w = leggauss(12); Dl = np.zeros_like(Dp)
for lo, hi in ((0.0, 0.5), (0.5, 1.5), (1.5, 3.0), (3.0, 6.0), (6.0, 9.0)):
    for xi, wi in zip(x, w):
        s = 0.5 * (hi - lo) * (xi + 1) + lo; ws = 0.5 * (hi - lo) * wi * np.pi / np.cosh(np.pi * s) ** 2
        Dl += 0.5 * ws * np.array([(sl.G(0.5 + 1j * s) - sl.G0) + (sl.G(0.5 - 1j * s) - sl.G0) for sl in S.sl])
dg = max(float(np.abs(np.diagonal(Dl[p]) - np.diagonal(Dp[p])).max()) for p in range(Ny)) / max(float(np.abs(np.diagonal(Dp[p])).max()) for p in range(Ny))
off = float(np.abs(Dl - Dp).max() / np.abs(Dp).max())
B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)]); G0 = np.array([sl.G0 for sl in S.sl], dtype=complex)
real = lambda F: np.fft.fft(F, axis=0) / Ny; T = lambda Dx: 4 * Ny * float(np.real(np.sum(real(A) * real(G0) * real(Dx))))
Tl, Tp = T(Dl), T(Dp); res.update(D_diag=dg, D_all=off, T0p_line=Tl, T0p_poles=Tp)
print(f"(2) B0W4 s_cut inf: D_line vs D_poles: diag {dg:.3e}, all entries {off:.3e}; T0'_line {Tl!r} vs T0'_poles {Tp!r}", flush=True)
# (3) second arm: convention-A W4P4 pole census
SA = build(12, [4, 5, 6, 7], 3.0); allp = sorted(set(round(v, 6) for sl in SA.sl for v in sl.s)); above = [v for v in allp if v > 3.0]
res["A4_poles"] = len(allp); res["A4_above"] = len(above)
print(f"(3) convention-A W4P4: {len(allp)} poles, {len(above)} above s_cut = 3 -> " + ("all in-cut: gate (a) arm eligible" if not above else "NOT all in-cut: no such W4 geometry here"), flush=True)
json.dump(res, open(os.path.join(OUT, "locate.json"), "w"), default=float)
