"""EXP-102 KN diagnostic (descriptive; why KN fired): the integer-n check at the G level with INSTALLED (exp081c exact, refined)
residues at B0W2 and B0W4: honest (1/n) Sum_k [G(k/n) - G0] vs the pole-tail closed form I0 + Sum_j 2 pi i (Rp - Rm)/(e^{2 pi n s} - 1),
n = 1..8, s_cut inf; growth along n = 1 + i tau normalised by max |honest| over n = 2..8. Also plain-Slice residues for contrast. [model: Opus 5.5]"""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp081c_numerics as C
a = np.arange(400) / 400
for nm, (Lx, cut) in {"B0W2": (18, [8, 9]), "B0W4": (20, [8, 9, 10, 11])}.items():
    for inst in (True, False):
        S = S3.Strip3D(Lx, 8, 16, cut, 3, s_cut=np.inf)
        if inst: C.install(S, refine="auto", lowrank=True, rank_drop=0)
        worst = 0.0; grow = 0.0
        for p in range(9):
            sl = S.sl[p]; I0 = sum(sl.G(ai) - sl.G0 for ai in a) / len(a)
            def Gp(n): return I0 + sum((2j * np.pi) * (sl.Rfull(Rp) - sl.Rfull(Rm)) / (np.exp(2 * np.pi * n * s) - 1) for s, Rp, Rm in zip(sl.s, sl.Rp, sl.Rm))
            hs = {n: sum(sl.G(k / n) - sl.G0 for k in range(n)) / n for n in range(1, 9)}; sc = max(np.abs(h).max() for n, h in hs.items() if n > 1)
            worst = max(worst, max(np.abs(Gp(n) - hs[n]).max() / sc for n in range(1, 9)))
            grow = max(grow, max(np.abs(Gp(1 + 1j * t)).max() for t in np.linspace(0, 4, 33)) / sc)
        print(f"{nm} {'INSTALLED exact residues' if inst else 'plain Slice residues   '}: max over n = 1..8 of |pole-tail - honest| / max|honest| = {worst:.3e}; "
              f"max over tau of |G_poles(1 + i tau)| / max|honest| = {grow:.3e}", flush=True)
