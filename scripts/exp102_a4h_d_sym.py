"""EXP-102 A4h(d) correction (post-processing of the saved A4h_d_CdB.npy / A4h_d_Q120.npy; no new inner call): the registered C[dB] is the TWO-SIDED
C-line, Int (pi/2)/cosh^2 dB(1/2 + is) ds over R = Int_0^inf pi/cosh^2 1/2 [dB(1/2+is) + dB(1/2-is)], and dB(1/2 - is) = dB(1/2 + is)^T (reflection, A4h(b)).
exp102_a4h_d.py accumulated dB(1/2 + is) only (one-sided): exact for traces, NOT for matrices. Here C[dB]_sym = 1/2 (CdB + CdB^T) per sector.   [model: Opus 5.5]"""
import os, json, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp081d_results", "exp102")
CdB = np.load(os.path.join(D, "A4h_d_CdB.npy")); Q = np.load(os.path.join(D, "A4h_d_Q120.npy")); Ny = CdB.shape[0]
print(f"antisymmetric parts: max|CdB - CdB^T|/max|CdB| {max(np.abs(CdB[k] - CdB[k].T).max() / np.abs(CdB[k]).max() for k in range(Ny)):.2e};  "
      f"max|Q - Q^T|/max|Q| {max(np.abs(Q[k] - Q[k].T).max() / np.abs(Q[k]).max() for k in range(Ny)):.2e};  max|Im CdB_sym|/max|CdB| "
      f"{max(np.abs((0.5 * (CdB[k] + CdB[k].T)).imag).max() / np.abs(CdB[k]).max() for k in range(Ny)):.2e}", flush=True)
out = []
for k in range(Ny):
    Cs = 0.5 * (CdB[k] + CdB[k].T); E = Cs + 2 * Q[k]; r = np.abs(E).max() / np.abs(2 * Q[k]).max(); i, j = np.unravel_index(np.argmax(np.abs(E)), E.shape)
    Er = E.real; nz = np.abs(Er) > 0.1 * np.abs(Er).max()
    out.append(dict(k=k, rel=float(r), argmax=[int(i), int(j)], n_big=int(nz.sum())))
    print(f"  sector {k:2d}: max|E_sym|/max|2Qdot| {r:.2e}  argmax site pair {i},{j} (x {i // 8},{j // 8} t {i % 8},{j % 8}); entries > 0.1 max: {nz.sum()}", flush=True)
json.dump(out, open(os.path.join(D, "A4h_d_sym.json"), "w"), indent=1)
