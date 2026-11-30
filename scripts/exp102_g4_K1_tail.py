"""EXP-102 G4-K K1 design diagnostic (descriptive, before K1 code): does PLAIN truncation (no Tr X^2 closure) converge in m?
Dense W2 tori n = 16, 24; s 0.25 / 1 / 3; per (n, s): max over sectors of the plain tail T_m and closure tail E_m, relative to |F|, at m = 8..96.   [model: Opus 5.5]"""
import sys, os, numpy as np, warnings
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X
warnings.simplefilter("ignore"); MS = (8, 12, 16, 24, 32, 48, 64, 96)
for n in (16, 24):
    Td = X.PTorus(n, n, 2, dense=True); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]
    for s in (0.25, 1.0, 3.0):
        Bb = Td.inner(1.0, 0.5 + 1j * s); L = []
        for k in range(n):
            lam = np.linalg.eigvals(Ad[k] @ (Bb[k] - B1d[k])); L.append(lam[np.argsort(-np.abs(lam))])
        F = abs(sum(np.sum(np.log(np.abs(1 + l)) - l.real) for l in L)); Tm = []; Em = []
        for m in MS:
            Tm.append(max(abs(np.sum(np.log(np.abs(1 + l[m:])) - l[m:].real)) for l in L) / F)
            Em.append(max(abs(np.sum(np.log(np.abs(1 + l[m:])) - l[m:].real + 0.5 * (l[m:] ** 2).real)) for l in L) / F)
        lm = [np.abs(L[0][m]) for m in MS]
        print(f"n {n} s {s}: |F| {F:.3e}\n   m        " + " ".join(f"{m:8d}" for m in MS) + "\n   plain T  " + " ".join(f"{v:8.1e}" for v in Tm)
              + "\n   closed E " + " ".join(f"{v:8.1e}" for v in Em) + "\n   |lam_m| k0 " + " ".join(f"{v:8.1e}" for v in lm), flush=True)
        del Bb
