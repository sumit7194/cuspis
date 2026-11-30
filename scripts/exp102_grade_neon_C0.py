"""Descriptive check for grading Neon's derivation (5) (Bridge request): on our cubic lattice (Laplacian 6 - 2 Sum cos, zero mode excluded,
L^3 torus), G(0) vs Watson W/2 = 0.252731; our bubble B1 = 2 G o G (4x Neon's 1/2 G^2), its BZ average = B1(x = 0) = 2 G(0)^2, its value at
the BZ corner (pi, pi, pi) vs 4 x G(0)/12; and B1~(p) - 1/(4|p|) (continuum, our normalisation) along the diagonal and axes.   [model: Opus 5.5]"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools")); from runcfg import check
L = int(sys.argv[1]) if len(sys.argv) > 1 else 64; check(requested=dict(L=sys.argv[1]) if len(sys.argv) > 1 else {}, parsed=dict(L=L))
g, B, Binv, _ = X.kernels_3d(L, L); G0 = float(np.mean([g[p][0, 0] for p in range(L)]))           # 3D G(0) = (1/Ny) Sum_p g_p(0,0)
Bt = np.array([np.real(np.fft.fft2(B[p])) for p in range(L)])                                       # B1~(px, pt; py) (3D Fourier of B1 = 2 G o G)
k = 2 * np.pi * np.arange(L) / L; kk = np.where(k > np.pi, k - 2 * np.pi, k)
def Btil(ix, it, iy): return Bt[iy, ix, it]
print(f"L {L}: G(0) = {G0:.6f} (Watson W/2 = 0.252731; zero mode excluded, finite L)")
print(f"  BZ average of B1~ = {Bt.mean():.6f}; B1(x=0) = {float(np.mean([B[p][0, 0] for p in range(L)])):.6f}; 2 G(0)^2 = {2 * G0 ** 2:.6f}")
c = L // 2; print(f"  B1~(pi,pi,pi) = {Btil(c, c, c):.6f}; 4 G(0)/12 = {G0 / 3:.6f}; continuum 1/(4|p|) there = {1 / (4 * np.sqrt(3) * np.pi):.6f}; diff {Btil(c, c, c) - 1 / (4 * np.sqrt(3) * np.pi):+.5f}")
for name, idx in (("diagonal", lambda j: (j, j, j)), ("axis x", lambda j: (j, 0, 0))):
    out = []
    for j in (1, 2, 4, 8, L // 4, L // 2):
        ix, it, iy = idx(j); p = np.sqrt(kk[ix] ** 2 + kk[it] ** 2 + kk[iy] ** 2); out.append(f"|p| {p:.3f}: B1~ - 1/(4|p|) = {Btil(ix, it, iy) - 1 / (4 * p):+.5f}")
    print(f"  {name}: " + "; ".join(out))
