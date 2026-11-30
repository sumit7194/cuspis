"""EXP-102 G4-K K1 (registration notes/EXP-102_registration.md G4-K.2 + G4-K.2a): full-torus g - Tr M by an FFT matvec + Arnoldi (ARPACK).
X_k = B1_k^-1 dB_k, dB_k = inner(1, beta)_k - B1_k, written (derived from sigma3d.Strip3D.inner, G_p(a) = G0_p - U_p K_p(a) U_p^T, Rfull = -U R U^T):
  Ny dB_k = Sum_r G0_{k-r} o (U_r Lam_r U_r^T)  +  Sum_r (U_r (x) U_{k-r}) T_{c(r), c(k-r)} (U_r (x) U_{k-r})^T
  Lam_c = Sum_nodes 2ww (-K_c(a1) - K_c(a2)) + Sum_{poles j of c} 4 f_j (-Rp_j + Rm_j)
  T_{c,d}[(a c'),(b d')] = Sum_nodes 2ww K_c(a1)_ab K_d(a2)_c'd' + Sum_{poles j of c} 4 f_j [Rp_j (x) K_d(beta - i s_j) - Rm_j (x) K_d(beta + i s_j)]
  CTRL  : k1 (n 12, 16), k2 / k3 / k4 / k5 (n 16, 24)
  PROBE L W s : one node at torus L, width W: matvec time, ARPACK time and matvec count per sector, RSS     [model: Opus 5.5]"""
import sys, os, time, resource, warnings, numpy as np, scipy.sparse.linalg as sla
from numpy.polynomial.legendre import leggauss
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X
warnings.simplefilter("ignore"); rss = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 30
F2, IF2 = np.fft.fft2, np.fft.ifft2
def cls(p, Ny): return min(p, Ny - p)

class KT:
    """FFT/low-rank operator X_k(beta) on the full periodic L x L slice, Ny = L sectors (as PTorus(L, L, W))."""
    def __init__(s, L, W, kern=None, npt=40):
        s.L, s.W, s.Ny, s.n2, s.npt = L, W, L, 2 * W, npt
        s.T = X.PTorus(L, L, W); s.kern = kern if kern is not None else X.kernels_3d(L, L); g, B, Binv, _ = s.kern
        sites = [x for lu in s.T.sl[0].links for x in lu]; cx = [x // L for x in sites]; ct = [x % L for x in sites]
        s.C = sorted({cls(p, L) for p in range(L)})
        s.U = {c: np.array([np.roll(np.roll(g[c], cx[a], 0), ct[a], 1) for a in range(s.n2)]) for c in s.C}     # U_c[a](x) = g_c(x - c_a)
        s.gh = F2(g); s.Bih = F2(Binv); s.Bh = F2(B)
    def set_beta(s, beta, plant=None):
        x, w = leggauss(s.npt); u = 0.5 * (x + 1); wu = 0.5 * w; n2 = s.n2
        nodes = []
        for ui, wi in zip(u, wu):
            nodes += [(ui * beta, (1 - ui) * beta, wi * beta), (beta + ui * (1 - beta), 1 - ui * (1 - beta), wi * (1 - beta))]
        Ka = {c: [s.T.sl[c].K(a1) for a1, _, _ in nodes] for c in s.C}; Kb = {c: [s.T.sl[c].K(a2) for _, a2, _ in nodes] for c in s.C}
        ww = np.array([2 * x_[2] for x_ in nodes])
        s.Lam = {}
        for c in s.C:
            sp = s.T.sl[c]; v = -np.einsum('n,nab->ab', ww, np.array(Ka[c]) + np.array(Kb[c]))
            for j, sj in enumerate(sp.s):
                f = 2j * np.pi / np.expm1(2 * np.pi * sj); v = v + 4 * f * (-sp.Rp[j] + sp.Rm[j])
            s.Lam[c] = v * (1 + plant) if (plant is not None and c == 1) else v
        s.Tq = {}
        KA = {c: np.array(Ka[c]) for c in s.C}; KB = {c: np.array(Kb[c]) for c in s.C}
        for c in s.C:
            sp = s.T.sl[c]; poles = [(4 * 2j * np.pi / np.expm1(2 * np.pi * sj), sp.Rp[j], sp.Rm[j], sj) for j, sj in enumerate(sp.s)]
            for d in s.C:
                t4 = np.einsum('n,nab,ncd->acbd', ww, KA[c], KB[d])
                for f4, Rp, Rm, sj in poles:
                    t4 = t4 + f4 * (np.einsum('ab,cd->acbd', Rp, s.T.sl[d].K(beta - 1j * sj)) - np.einsum('ab,cd->acbd', Rm, s.T.sl[d].K(beta + 1j * sj)))
                s.Tq[(c, d)] = t4.reshape(n2 * n2, n2 * n2)
    def dB(s, k, v):
        """Ny-normalised dB_k v, v of shape (L, L)."""
        L, Ny = s.L, s.Ny; y = np.zeros((L, L), dtype=complex)
        for r in range(Ny):
            c = cls(r, Ny); d = cls((k - r) % Ny, Ny); Uc = s.U[c]
            Z = np.tensordot(s.Lam[c], Uc * v, axes=(1, 0))                                     # z_a = Sum_b Lam_ab U_b v
            y += np.sum(Uc * IF2(F2(Z) * s.gh[(k - r) % Ny]), axis=0)
            V = (Uc[:, None] * s.U[d][None, :]).reshape(s.n2 * s.n2, -1)                          # on the fly (a (c, d) table is ~35 GiB at L128 W4)
            y += (V.T @ (s.Tq[(c, d)] @ (V @ v.reshape(-1)))).reshape(L, L)
        return y / Ny
    def Xv(s, k, v): return IF2(F2(s.dB(k, v)) * s.Bih[k])
    def ritz(s, k, m, ncv=None):
        N = s.L * s.L; cnt = [0]
        def mv(x): cnt[0] += 1; return s.Xv(k, x.reshape(s.L, s.L)).reshape(-1)
        op = sla.LinearOperator((N, N), matvec=mv, dtype=complex)
        lam = sla.eigs(op, k=m, which='LM', ncv=ncv or min(N - 1, 2 * m + 1), tol=0, return_eigenvectors=False, maxiter=100000)
        return lam[np.argsort(-np.abs(lam))], cnt[0]
    def F(s, k, m, ncv=None):
        lam, nmv = s.ritz(k, m, ncv); return float(np.sum(np.log(np.abs(1 + lam)) - lam.real)), lam, nmv

def dense_ref(n, W, s_list):
    """dense X_k (K0 construction): per s, list over k of (X_k, slogdet(I + X_k) - Re Tr X_k, eigenvalues sorted)."""
    Td = X.PTorus(n, n, W, dense=True); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]; out = {}
    for s in s_list:
        Bb = Td.inner(1.0, 0.5 + 1j * s); row = []
        for k in range(n):
            Xk = Ad[k] @ (Bb[k] - B1d[k]); sg, ld = np.linalg.slogdet(np.eye(Td.N) + Xk); lam = np.linalg.eigvals(Xk)
            row.append((Xk, float(ld) - float(np.trace(Xk).real), lam[np.argsort(-np.abs(lam))]))
        out[s] = row; del Bb
    return out

def chk(name, ok, detail, fails):
    print(f"{name:<92s} {'PASS' if ok else 'FAIL'}  {detail}", flush=True)
    if not ok: fails.append(name)

mode = sys.argv[1]
if mode == "CTRL":
    fails = []; rng = np.random.default_rng(20261130); W = 2
    for n in (12, 16):                                                                      # k1
        ref = dense_ref(n, W, (0.25, 3.0)); K = KT(n, W)
        for s in (0.25, 3.0):
            K.set_beta(0.5 + 1j * s); e = 0.0
            for k in range(n):
                Xk = ref[s][k][0]
                for _ in range(3):
                    v = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
                    a = K.Xv(k, v).reshape(-1); b = Xk @ v.reshape(-1); e = max(e, np.linalg.norm(a - b) / np.linalg.norm(b))
            chk(f"k1 n {n} s {s}: FFT matvec == dense X_k v (all sectors, 3 random v; 1e-12 rel)", e <= 1e-12, f"max rel {e:.1e}", fails)
    for n in (16, 24):                                                                      # k2 / k3 / k4 / k5
        S = (0.25, 1.0, 2.0, 3.0); ref = dense_ref(n, W, S); K = KT(n, W)
        for s in S:
            t = time.time(); K.set_beta(0.5 + 1j * s); Fd = sum(r[1] for r in ref[s]); F32 = []; F64 = []; nmv = 0; near = []
            for k in range(n):
                f32, lam, c = K.F(k, 32); f64, _, _ = K.F(k, 64); F32.append(f32); F64.append(f64); nmv += c
                if np.min(np.abs(1 + ref[s][k][2])) < 1e-5: near.append((k, f32 - ref[s][k][1]))
            e2 = abs(sum(F32) - Fd) / abs(Fd); e3 = abs(sum(F64) - sum(F32)) / abs(Fd)
            tail = max(abs(np.sum(np.log(np.abs(1 + r[2][32:])) - r[2][32:].real)) for r in ref[s]) / abs(Fd)
            chk(f"k2 n {n} s {s}: Krylov F (m 32) == dense slogdet F (1e-10 rel)", e2 <= 1e-10, f"rel {e2:.1e}  (F {Fd:+.10e}; {nmv / n:.0f} matvecs/sector; {time.time() - t:.0f} s)", fails)
            chk(f"k3 n {n} s {s}: m 32 -> 64 changes F by <= 1e-11 rel", e3 <= 1e-11, f"rel {e3:.1e}", fails)
            chk(f"k4 n {n} s {s}: dense plain tail beyond m 32 <= 1e-11 rel", tail <= 1e-11, f"rel {tail:.1e}", fails)
            if near: print(f"   near -1 sectors (min|1+lam| < 1e-5), Krylov - dense per sector, absolute: " + ", ".join(f"k{k} {d:+.1e}" for k, d in near), flush=True)
        if n == 16:                                                                          # k5 plant at s = 1
            K.set_beta(0.5 + 1j * 1.0, plant=1e-6); Fp = sum(K.F(k, 32)[0] for k in range(n)); Fd = sum(r[1] for r in ref[1.0])
            ep = abs(Fp - Fd) / abs(Fd)
            chk(f"k5 n 16 s 1: plant Lam_1 x (1 + 1e-6) makes k2 FAIL with residual >= 1e2 x tol", ep >= 1e-8, f"rel {ep:.1e} (ratio to tol {ep / 1e-10:.1e})", fails)
    print("FAILED: " + str(fails) if fails else "ALL K1 CONTROLS PASS", flush=True); sys.exit(1 if fails else 0)
if mode == "PROBE":
    L, W, s = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); t = time.time(); K = KT(L, W); t1 = time.time(); K.set_beta(0.5 + 1j * s); t2 = time.time()
    v = np.random.default_rng(1).standard_normal((L, L)) + 0j; t3 = time.time(); K.Xv(1, v); tm = time.time() - t3
    ks = [0, 1, L // 4]; res = []
    for k in ks:
        t4 = time.time(); f, lam, c = K.F(k, 32); res.append((k, f, c, time.time() - t4))
    print(f"PROBE L {L} W {W} s {s}: setup {t1 - t:.1f} s, set_beta {t2 - t1:.1f} s, one matvec {tm:.2f} s; " + "; ".join(f"k {k}: F {f:+.6e} ({c} matvecs, {dt:.0f} s)" for k, f, c, dt in res)
          + f"; est. node (Ny/2+1 classes... all {L} sectors) {np.mean([r[3] for r in res]) * L / 60:.1f} min; RSS {rss():.2f} GiB", flush=True)
