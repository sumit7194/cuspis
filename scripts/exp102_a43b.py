"""EXP-102 A4.3 (b) (descriptive; the direct test of the 12% claim): Kdot from the pole-tail form with the FIXED filter (A4.3 i)
and REFINED residues (r = 1e-3, M = 64; A4.3 ii) against the C-line Kdot, per sector at B0W4; and the pole-tail D -> T0' at B0W4
rebuilt the same way, against T0'_line (gate (a) diagnostic: -38.778818446557516). [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
sys.argv = [sys.argv[0]]; exec(open(os.path.join(HERE, "exp102_a43.py")).read().split("S = S3.Strip3D")[0])   # relaxed_s
NODES = X.cline_nodes(12, (0.0, 0.5, 1.5, 3.0, 6.0, 9.0)); S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=np.inf); Ny = 16
worst = 0.0; Dp = []
for p in range(Ny):
    sl = S.sl[p]; s1 = relaxed_s(sl)
    Rp = [sl.residue_K(1j * s, rad=1e-3, M=64) for s in s1]; Rm = [sl.residue_K(-1j * s, rad=1e-3, M=64) for s in s1]
    kp = sum((2j * np.pi) * (a * S3._kdn(1j * s, True) + b * S3._kdn(-1j * s, False)) for s, a, b in zip(s1, Rp, Rm))
    kl = X.Kdot(sl, NODES); e = np.abs(kl - kp).max() / np.abs(kl).max(); worst = max(worst, e)
    if p <= 8: print(f"p {p}: |Kdot_poles(fixed, refined) - Kdot_line| / |Kdot_line| = {e:.2e}", flush=True)
    Dp.append(-(sl.A @ kp @ sl.A.T))
Dp = np.array(Dp); B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)]); G0 = np.array([sl.G0 for sl in S.sl], dtype=complex)
real = lambda F: np.fft.fft(F, axis=0) / Ny; T0p = 4 * Ny * float(np.real(np.sum(real(A) * real(G0) * real(Dp))))
print(f"T0' from the fixed, refined pole-tail D = {T0p!r}; T0'_line = -38.778818446557516; T0'_poles (old) = -39.023291127950706; "
      f"rel diff to line {abs(T0p + 38.778818446557516) / 38.778818446557516:.2e}", flush=True)
json.dump(dict(worst_Kdot=worst, T0p_fixed=T0p), open(os.path.join(HERE, "exp081d_results", "exp102", "A43b.json"), "w"))
