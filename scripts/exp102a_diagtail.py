"""EXP-102 gate (a) DIAGNOSTIC 3 (descriptive): per-panel contributions to 2 Tr(B1^-1 Qdot) on the C-line, extended past s = 6,
at B0W4 and B0W2 (production install, s_cut 3 for the slices' poles; Qdot uses exact G(a) and does not depend on s_cut). [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp081c_numerics as C
from numpy.polynomial.legendre import leggauss
for G, (Lx, cut) in {"B0W4": (20, [8, 9, 10, 11]), "B0W2": (18, [8, 9])}.items():
    S = S3.Strip3D(Lx, 8, 16, cut, 3, s_cut=3.0); C.install(S, refine="auto", lowrank=True, rank_drop=0); Ny = 16
    B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)]); real = lambda F: np.fft.fft(F, axis=0) / Ny; Ar = real(A)
    x, w = leggauss(12); tot = 0.0; parts = []
    for lo, hi in ((0.0, 0.5), (0.5, 1.5), (1.5, 3.0), (3.0, 6.0), (6.0, 9.0), (9.0, 12.0)):
        acc = 0.0
        for xi, wi in zip(x, w):
            s = 0.5 * (hi - lo) * (xi + 1) + lo; ws = 0.5 * (hi - lo) * wi * np.pi / np.cosh(np.pi * s) ** 2
            Dpl = np.array([sl.G(0.5 + 1j * s) - sl.G0 for sl in S.sl]); Dmi = np.array([sl.G(0.5 - 1j * s) - sl.G0 for sl in S.sl])
            acc += 2 * Ny * float(np.real(np.sum(Ar * real(Dpl) * real(Dmi)))) * ws
        parts.append((lo, hi, acc)); tot += acc
        print(f"{G} panel [{lo}, {hi}]: 2 Tr(B1^-1 Qdot) part {acc:+.6e}; cumulative {tot:+.9f}", flush=True)
