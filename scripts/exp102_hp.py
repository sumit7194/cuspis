"""EXP-102 G4-K.2c: the ORIGINAL dense formula of sigma3d.Strip3D.inner(1, beta) - B1, evaluated entrywise in arb (python-flint)
at a chosen precision, with NO use of the Lam / Tq decomposition. Independent reference for k1'' and the HP sign test.
  inner: Sum_nodes 2ww Sum_p G^{a1}_p o G^{a2}_{k-p} + Sum_p Sum_j 4 f_j (Rfull_p(Rp_j) o G^{beta - i s_j}_{k-p} - Rfull_p(Rm_j) o G^{beta + i s_j}_{k-p}), / Ny
  B1 = (2/Ny) Sum_p G0_p o G0_{k-p};  G_p(a) = G0_p - A_p K_p(a) A_p^T, K = C (I + M C)^-1, Rfull = -A R A^T
Nodes a1, a2 and weights are the production float64 values (computed exactly as sigma3d does, then taken exactly). G0 from its momentum
sum in arb; poles refined by Newton on det(I + M C(z)) in arb; residues by the production contour (radius rule, 32 points).   [model: Opus 5.5]"""
import sys, os, time, numpy as np, flint
from numpy.polynomial.legendre import leggauss
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X
from flint import arb, acb, acb_mat, arb_mat
def cls(p, Ny): return min(p, Ny - p)
def A_(z): return acb(complex(z).real, complex(z).imag) if not isinstance(z, acb) else z

class HP:
    def __init__(s, L, W, prec=300, residues='hp'):
        flint.ctx.prec = prec; s.L, s.W, s.Ny, s.N, s.n2 = L, W, L, L * L, 2 * W; L_ = L
        cutx, tcut = X.geometry(L, W); idx = lambda x, t: (x % L) * L + (t % L)
        s.sites = [v for x in cutx for v in (idx(x, tcut), idx(x, tcut + 1))]
        s.C = sorted({cls(p, L) for p in range(L)}); pi = arb.pi()
        s.G0 = {}; s.A = {}; s.M = {}; s.G0l = {}
        cosk = [(2 * pi * j / L).cos() for j in range(L)]
        for c in s.C:
            m2 = 2 - 2 * (2 * pi * c / L).cos()
            Ei = [[None] * L for _ in range(L)]
            for a in range(L):
                for b in range(L):
                    E = m2 + 4 - 2 * cosk[a] - 2 * cosk[b]
                    Ei[a][b] = arb(0) if (c == 0 and a == 0 and b == 0) else 1 / E
            g = [[sum((Ei[a][b] * ((2 * pi * (a * dx + b * dt) / L).cos()) for a in range(L) for b in range(L)), arb(0)) / (L * L) for dt in range(L)] for dx in range(L)]
            ent = [g[(i // L - j // L) % L][(i % L - j % L) % L] for i in range(s.N) for j in range(s.N)]
            s.G0l[c] = [acb(e) for e in ent]
            s.A[c] = acb_mat([[g[(i // L - st // L) % L][(i % L - st % L) % L] for st in s.sites] for i in range(s.N)])
            s.M[c] = acb_mat([[g[(si // L - sj // L) % L][(si % L - sj % L) % L] for sj in s.sites] for si in s.sites])
        s.At = {c: s.A[c].transpose() for c in s.C}
        s.poles = {}
        for c in s.C:
            sl = X.PSlice(L, 2 - 2 * np.cos(2 * np.pi * c / L), cutx, tcut)            # production float64 pole list (FFT-mode slice)
            sv = list(sl.s); rads = [min(1e-6, 0.3 * min([abs(si - sj) for sj in sv if sj != si] + [1.0])) for si in sv]
            out = []
            for j, (s0, rad) in enumerate(zip(sv, rads)):
                if residues == 'f64':                                                       # production float64 s_j and residues, taken exactly
                    cv = lambda R: acb_mat([[acb(complex(z).real, complex(z).imag) for z in row] for row in R]); out.append((arb(float(s0)), cv(sl.Rp[j]), cv(sl.Rm[j])))
                else:
                    sj = s.refine(c, s0); Rp = s.residue(c, acb(0, 1) * sj, rad); Rm = s.residue(c, -acb(0, 1) * sj, rad); out.append((sj, Rp, Rm))
            s.poles[c] = out
    def Cm(s, z):
        Z = [[acb(0)] * s.n2 for _ in range(s.n2)]
        for j in range(s.W): Z[2 * j + 1][2 * j] = -(z - 1); Z[2 * j][2 * j + 1] = -(1 / z - 1)
        return acb_mat(Z)
    def K(s, c, a):
        z = (2 * acb.pi() * acb(0, 1) * A_(a)).exp(); Cz = s.Cm(z); I = acb_mat([[acb(int(i == j)) for j in range(s.n2)] for i in range(s.n2)])
        return Cz * (I + s.M[c] * Cz).inv()
    def refine(s, c, s0):
        I = acb_mat([[acb(int(i == j)) for j in range(s.n2)] for i in range(s.n2)]); f = lambda z: (I + s.M[c] * s.Cm(z)).det()
        z = acb(float(np.exp(-2 * np.pi * s0))); h = arb(2) ** (-(flint.ctx.prec // 3)); tol = arb(2) ** (-flint.ctx.prec + 30)
        for _ in range(200):
            d = (f(z + h) - f(z - h)) / (2 * h); dz = (f(z) / d).mid(); z = (z - dz).mid()
            if abs(dz).mid() < tol * abs(z).mid(): break
        return -(z.real.mid()).log() / (2 * arb.pi())                                     # s_j = -log z / 2 pi
    def residue(s, c, a0, rad, Mc=32):
        tot = acb_mat(s.n2, s.n2)
        for m in range(Mc):
            e = (2 * acb.pi() * acb(0, 1) * m / Mc).exp() * arb(rad); tot = tot + s.K(c, a0 + e) * e
        return tot * (acb(1) / Mc)
    def Gl(s, c, a=None, Kmat=None):
        Km = s.K(c, a) if Kmat is None else Kmat; P = (s.A[c] * Km * s.At[c]).entries()
        return [g0 - x for g0, x in zip(s.G0l[c], P)]
    def dB(s, beta, ks=None, verbose=False):
        """{k: acb_mat dB_k} for k in ks (default: one representative per class; dB_{Ny-k} = dB_k, k6)."""
        Ny, N = s.Ny, s.N; ks = ks if ks is not None else s.C; t0 = time.time()
        x, w = leggauss(40); u = 0.5 * (x + 1); wu = 0.5 * w; b64 = complex(beta)
        acc = {k: [acb(0)] * (N * N) for k in ks}
        nodes = []
        for ui, wi in zip(u, wu):
            nodes += [(ui * b64, (1 - ui) * b64, wi * b64), (b64 + ui * (1 - b64), 1 - ui * (1 - b64), wi * (1 - b64))]   # production float64 values
        for ni, (a1, a2, ww) in enumerate(nodes):
            Ga = {c: s.Gl(c, a1) for c in s.C}; Gb = {c: s.Gl(c, a2) for c in s.C}; wt = A_(2 * ww); H = {}
            for k in ks:
                for p in range(Ny):
                    key = (cls(p, Ny), cls((k - p) % Ny, Ny))
                    if key not in H: H[key] = [wt * a * b for a, b in zip(Ga[key[0]], Gb[key[1]])]
                    acc[k] = [x_ + h for x_, h in zip(acc[k], H[key])]
            if verbose and ni % 20 == 0: print(f"   node {ni}/{len(nodes)} ({time.time() - t0:.0f} s)", flush=True)
        bh = acb(complex(beta).real, complex(beta).imag)
        for p in range(Ny):                                                                # pole tails (n = 1)
            c = cls(p, Ny)
            for sj, Rp, Rm in s.poles[c]:
                f = 2 * acb.pi() * acb(0, 1) / ((2 * acb.pi() * sj).exp() - 1)
                Rpf = [-x for x in (s.A[c] * Rp * s.At[c]).entries()]; Rmf = [-x for x in (s.A[c] * Rm * s.At[c]).entries()]
                Gm = {d: s.Gl(d, bh - acb(0, 1) * sj) for d in s.C}; Gp = {d: s.Gl(d, bh + acb(0, 1) * sj) for d in s.C}
                for k in ks:
                    d = cls((k - p) % Ny, Ny); acc[k] = [x_ + 4 * f * (rp * gm - rm * gp) for x_, rp, gm, rm, gp in zip(acc[k], Rpf, Gm[d], Rmf, Gp[d])]
        out = {}
        for k in ks:
            B1 = s.B1l(k); out[k] = acb_mat(N, N, [x_ / Ny - b for x_, b in zip(acc[k], B1)])
        return out
    def B1l(s, k):
        Ny = s.Ny; acc = [acb(0)] * (s.N * s.N)
        for p in range(Ny):
            c, d = cls(p, Ny), cls((k - p) % Ny, Ny); acc = [x + a * b for x, a, b in zip(acc, s.G0l[c], s.G0l[d])]
        return [x * 2 / Ny for x in acc]
    def B1m(s, k): return acb_mat(s.N, s.N, s.B1l(k))
