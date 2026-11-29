"""EXP-102 A4f (b)(d): the explicit second-factor anchored tails vs the first-factor tails (whose doubling is inner()'s "2 x 2" shortcut),
per output y-sector k, at B0W2 and B0W4, beta = 1/2 + i s, s = 2, 4, 6.5, 8 (plain slices, s_cut inf). Plant: one second-factor residue x (1 + 1e-6).
first[k]  = Sum_p Sum_j f_j^(p) [Rfull(Rp_pj) o G_q(beta - i s_pj) - Rfull(Rm_pj) o G_q(beta + i s_pj)],  q = k - p
second[k] = Sum_q Sum_j f_j^(q) [G_p(beta - i s_qj) o Rfull(Rp_qj) - G_p(beta + i s_qj) o Rfull(Rm_qj)],  p = k - q   [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3
res = {}
for nm, (Lx, cut) in {"B0W2": (18, [8, 9]), "B0W4": (20, [8, 9, 10, 11])}.items():
    S = S3.Strip3D(Lx, 8, 16, cut, 3, s_cut=np.inf); Ny = S.Ny; res[nm] = {}
    for s in (2.0, 4.0, 6.5, 8.0):
        beta = 0.5 + 1j * s; first = np.zeros((Ny, S.N, S.N), dtype=complex); second = np.zeros_like(first); planted = None
        for p, sp in enumerate(S.sl):
            for j, sj in enumerate(sp.s):
                f = 2j * np.pi / np.expm1(2 * np.pi * sj); Rp, Rm = sp.Rfull(sp.Rp[j]), sp.Rfull(sp.Rm[j])
                for q in range(Ny):
                    k = (p + q) % Ny; Gm, Gpl = S.sl[q].G(beta - 1j * sj), S.sl[q].G(beta + 1j * sj)
                    first[k] += f * (Rp * Gm - Rm * Gpl)          # pole in factor 1 (sector p), partner factor 2 (sector q)
                    second[k] += f * (Gm * Rp - Gpl * Rm)         # pole in factor 2 (sector p here), partner factor 1 (sector q), Hadamard order swapped
        e = float(np.abs(first - second).max() / np.abs(first).max())
        # plant: one second-factor residue x (1 + 1e-6) (sector 0, pole 0)
        sp = S.sl[0]; f = 2j * np.pi / np.expm1(2 * np.pi * sp.s[0]); Rp = sp.Rfull(sp.Rp[0]); dP = np.zeros_like(first)
        for q in range(Ny): dP[q % Ny] += f * 1e-6 * (S.sl[q].G(beta - 1j * sp.s[0]) * Rp)
        ep = float(np.abs(first - (second + dP)).max() / np.abs(first).max())
        res[nm][s] = dict(e=e, plant=ep)
        print(f"{nm} s {s}: max|first - second| / max|first| = {e:.2e}; with plant: {ep:.2e} (ratio {ep / max(e, 1e-300):.1e})", flush=True)
json.dump(res, open(os.path.join(HERE, "exp081d_results", "exp102", "A4f.json"), "w"), indent=1)
