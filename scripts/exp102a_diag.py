"""EXP-102 gate (a) DIAGNOSTIC (descriptive; "why did it fire"): recompute t0 and D with s_cut = inf (all poles) at B0W4,
where 10 of 35 poles lie above the production s_cut = 3.0, and compare t0 - T0' with the stored 2 Tr(B1^-1 Qdot) (independent of s_cut).
Also t0 at s_cut = 3.0 recomputed (must equal stored) as a control. [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp081c_numerics as C
D_ = os.path.join(HERE, "exp081d_results")
geo = {"B0W4": (4, [8, 9, 10, 11], 20), "B0W2": (2, [8, 9], 18)}
for G, (W, cut, Lx) in geo.items():
    q = json.load(open(os.path.join(D_, "exp102a", f"Q_{G}.json"))); out = {}
    for sc in (3.0, np.inf):
        S = S3.Strip3D(Lx, 8, 16, cut, 3, s_cut=sc); C.install(S, refine="auto", lowrank=True, rank_drop=0); Ny, N = 16, S.N
        B1 = S.B1(); t0 = C.t0_term(S, B1)
        Dp = np.zeros((Ny, N, N), dtype=complex)
        for p, sp in enumerate(S.sl):
            for j, sj in enumerate(sp.s):
                if sj > S.s_cut: continue
                for R, a0, up in ((sp.Rp[j], 1j * sj, True), (sp.Rm[j], -1j * sj, False)): Dp[p] += (2j * np.pi) * sp.Rfull(R) * S3._kdn(a0, up)
        A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)]); G0 = np.array([sl.G0 for sl in S.sl], dtype=complex)
        real = lambda F: np.fft.fft(F, axis=0) / Ny; T0p = 4 * Ny * float(np.real(np.sum(real(A) * real(G0) * real(Dp))))
        lhs = t0 - T0p; e = abs(lhs - q["rhs"]) / abs(lhs); out[str(sc)] = dict(t0=t0, T0p=T0p, lhs=lhs, e=e)
        print(f"{G} s_cut {sc}: t0 {t0!r}  T0' {T0p!r}  t0 - T0' {lhs!r}  vs 2Tr(B1^-1 Qdot) {q['rhs']!r}  e {e:.3e}"
              + (f"   [t0 == stored {q['t0']!r}: {t0 == q['t0']}]" if sc == 3.0 else ""), flush=True)
    json.dump(out, open(os.path.join(D_, "exp102a", f"diag_{G}.json"), "w"), default=float)
