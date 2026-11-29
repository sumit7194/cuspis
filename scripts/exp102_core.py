"""EXP-102 core (registration notes/EXP-102_registration.md, A1 + A2). Periodic n x n (x, t) torus x Ny periodic y-sectors, zero mode
excluded (G0 = pseudo-inverse on the massless p = 0 sector; with Woodbury this is exactly the twisted propagator of the zero-mean
constrained theory, (Pi H(z) Pi)^+), or a mass m^2 (diagnostic). Production twist: sigma3d.Slice._poles / residue_K / K on the
cut-site block M. Windowed mode keeps only A_Omega = G0[Omega, cut], G0[Omega, Omega] so that the production Strip3D methods
(inner, B1, conv_into, Garr) act on Omega x Omega entries exactly. All C-line objects use sigma3d.C_line nodes. [model: Opus 5.5]"""
import numpy as np, sigma3d as S3
from numpy.polynomial.legendre import leggauss
SEG = (0.0, 0.5, 1.5, 3.0, 6.0)
def cline_nodes(cpts=12, seg=SEG):
    x, w = leggauss(cpts); out = []
    for lo, hi in zip(seg[:-1], seg[1:]):
        for xi, wi in zip(x, w):
            s = 0.5 * (hi - lo) * (xi + 1) + lo; out.append((s, 0.5 * (hi - lo) * wi * np.pi / np.cosh(np.pi * s) ** 2))
    return out
def kernel(L, m2, zexcl=True):
    """G0(dx, dt) on the periodic L x L torus for (4 + m2) - hopping; zero mode removed when m2 == 0 and zexcl."""
    k = 2 * np.pi * np.arange(L) / L; E = m2 + 4 - 2 * np.cos(k)[:, None] - 2 * np.cos(k)[None, :]
    Ei = np.zeros_like(E); m = E > 1e-14; Ei[m] = 1.0 / E[m]
    return np.real(np.fft.ifft2(Ei))
def geometry(L, W): x0 = L // 2 - W // 2; return list(range(x0, x0 + W)), L // 2 - 1
def window(L, W, R):
    cutx, tcut = geometry(L, W)
    return [(x, t) for x in range(cutx[0] - R, cutx[-1] + R + 1) for t in range(tcut + 1 - R, tcut + R + 1)]
class PSlice(S3.Slice):
    def __init__(self, L, m2, cutx, tcut, dense=False, win=None, zexcl=True):
        idx = lambda x, t: (x % L) * L + (t % L); self.L = L
        self.links = [(idx(x, tcut), idx(x, tcut + 1)) for x in cutx]; sites = [s for lu in self.links for s in lu]; self.W = len(self.links)
        if dense:
            N = L * L; H0 = np.zeros((N, N))
            for x in range(L):
                for t in range(L):
                    i = idx(x, t); H0[i, i] = 4.0 + m2; j = idx(x + 1, t); H0[i, j] = H0[j, i] = -1.0; j = idx(x, t + 1); H0[i, j] = H0[j, i] = -1.0
            self.G0 = np.linalg.pinv(H0, hermitian=True) if (m2 == 0 and zexcl) else np.linalg.inv(H0)
            self.N = N; self.A = self.G0[:, sites]; self.M = self.G0[np.ix_(sites, sites)]
        else:
            g = kernel(L, m2, zexcl); self.g = g
            cx = np.array([s // L for s in sites]); ct = np.array([s % L for s in sites])
            self.M = g[(cx[:, None] - cx[None, :]) % L, (ct[:, None] - ct[None, :]) % L]
            if win is not None:
                wx = np.array([p[0] for p in win]); wt = np.array([p[1] for p in win]); self.N = len(win)
                self.A = g[(wx[:, None] - cx[None, :]) % L, (wt[:, None] - ct[None, :]) % L]
                self.G0 = g[(wx[:, None] - wx[None, :]) % L, (wt[:, None] - wt[None, :]) % L]
            else: self.N = None; self.A = None; self.G0 = None
        self.s, self.Rp, self.Rm = self._poles()
class PTorus:
    """Strip3D-like container: production methods (conv_into, B1, Garr, inner, inner_beta0) bound to periodic slices."""
    conv_into = S3.Strip3D.conv_into; B1 = S3.Strip3D.B1; Garr = S3.Strip3D.Garr; inner = S3.Strip3D.inner
    inner_beta0 = S3.Strip3D.inner_beta0; _ib0_pair_087 = S3.Strip3D._ib0_pair_087
    def __init__(self, L, Ny, W, s_cut=np.inf, dense=False, R=None, m2IR=0.0, zexcl=True):
        cutx, tcut = geometry(L, W); win = None if (dense or R is None) else window(L, W, R)
        self.L, self.Lx, self.Lt, self.Ny, self.W, self.cutx, self.tcut, self.s_cut, self.drop_double = L, L, L, Ny, W, cutx, tcut, s_cut, False
        self.win = win; self.m2IR = m2IR
        uniq = {p: PSlice(L, m2IR + 2 - 2 * np.cos(2 * np.pi * p / Ny), cutx, tcut, dense, win, zexcl) for p in range(Ny // 2 + 1)}
        self.sl = [uniq[p if p <= Ny // 2 else Ny - p] for p in range(Ny)]; self.N = self.sl[0].N
def Kdot(sl, nodes):                                  # C-line Kdot = 1/2 C[K(a) + K(-a)], a = 1/2 + i s
    return sum(w * 0.5 * (sl.K(0.5 + 1j * s) + sl.K(0.5 - 1j * s)) for s, w in nodes)
def kernels_3d(L, Ny, m2IR=0.0, zexcl=True):
    """per y-sector p: G0_p(Delta) kernel, B1_p(Delta) = (2/Ny) Sum_q G0_q G0_{p-q}, its FFT inverse kernel B1inv_p(Delta), and
    Sigma1_p(Delta) = (4/Ny) Sum_q B1inv_q(Delta) G0_{p-q}(Delta) (the 3D product 4 B1^-1 G1 in y-sectors)."""
    g = np.array([kernel(L, m2IR + 2 - 2 * np.cos(2 * np.pi * p / Ny), zexcl and p == 0) for p in range(Ny)])
    gf = np.fft.fft(g, axis=0); B = np.real(np.fft.ifft(gf * gf, axis=0)) * 2.0 / Ny        # cyclic conv over p
    Bh = np.fft.fft2(B); Binv = np.real(np.fft.ifft2(1.0 / Bh))
    bf = np.fft.fft(Binv, axis=0); Sig = np.real(np.fft.ifft(bf * gf, axis=0)) * 4.0 / Ny
    return g, B, Binv, Sig
def A_trace(T, nodes, kern):
    """Term A (cut-trace form): -1/2 Sum_p Tr_2W[K_ren,p(cut) Kdot_p], K_ren,p = G0_p * Sigma1ren_p * G0_p (FFT), Sigma1ren = Sigma1 - Sigma~1(0) delta."""
    g, B, Binv, Sig = kern; L = T.L; Sig0 = float(np.sum(Sig[0]))
    sites = [s for lu in T.sl[0].links for s in lu]; cx = np.array([s // L for s in sites]); ct = np.array([s % L for s in sites])
    tot = 0.0
    for p in range(T.Ny):
        gh = np.fft.fft2(g[p]); Kr = np.real(np.fft.ifft2(gh * gh * (np.fft.fft2(Sig[p]) - Sig0)))
        Kc = Kr[(cx[:, None] - cx[None, :]) % L, (ct[:, None] - ct[None, :]) % L]
        tot += -0.5 * float(np.real(np.trace(Kc @ Kdot(T.sl[p], nodes))))
    return tot, Sig0
def R2_node(T, beta, Binv_win):
    """g(beta) - Tr M(beta) with M = (B1^-1 full torus restricted) dB_Omega; dB = inner(1, beta) - B1 on Omega (Sylvester)."""
    Bb = T.inner(1.0, beta); B1 = T.B1(); g = 0.0; tr = 0.0
    for k in range(T.Ny):
        Mk = Binv_win[k] @ (Bb[k] - B1[k]); g += S3.logdet(np.eye(T.N) + Mk); tr += np.trace(Mk)
    return complex(g), complex(tr)
def Binv_window(T, kern):
    _, _, Binv, _ = kern; L = T.L; wx = np.array([p[0] for p in T.win]); wt = np.array([p[1] for p in T.win])
    return np.array([Binv[k][(wx[:, None] - wx[None, :]) % L, (wt[:, None] - wt[None, :]) % L] for k in range(T.Ny)])

# ------------------------------------------------------------------ A4d: extended C-line with the tail rule
SEG_EXT = (0.0, 0.5, 1.5, 3.0, 6.0, 9.0, 12.0, 16.0, 20.0, 24.0, 28.0)
def cline_adaptive(F, cpts=12, seg0=SEG_EXT, step=4.0, tol=1e-9, smax_hard=80.0):
    """C[F] = Int_0^inf ds pi/cosh^2(pi s) F(1/2 + i s), with F given as a function of s. Panels seg0, extended by `step` until the last
    panel's max-abs contribution <= tol x max-abs total. Returns (total, info) with s_max, last_rel, remainder_rel (error bar only:
    |last| r / (1 - r), r = |last|/|previous|)."""
    seg = list(seg0); parts = []
    def panel(lo, hi): return sum(w * F(s) for s, w in cline_nodes(cpts, (lo, hi)))
    for lo, hi in zip(seg[:-1], seg[1:]): parts.append(panel(lo, hi))
    while True:
        tot = sum(parts); m = np.abs(tot).max() if np.ndim(tot) else abs(tot)
        last = np.abs(parts[-1]).max() if np.ndim(parts[-1]) else abs(parts[-1])
        prev = np.abs(parts[-2]).max() if np.ndim(parts[-2]) else abs(parts[-2])
        if last <= tol * m or seg[-1] >= smax_hard: break
        seg.append(seg[-1] + step); parts.append(panel(seg[-2], seg[-1]))
    r = last / prev if prev > 0 else np.inf; rem = (last * r / (1 - r)) / m if r < 1 else np.inf
    return tot, dict(s_max=seg[-1], last_rel=last / m, remainder_rel=rem, panels=len(parts))
def Kdot_adapt(sl):
    return cline_adaptive(lambda s: 0.5 * (sl.K(0.5 + 1j * s) + sl.K(0.5 - 1j * s)))
def A_trace_adapt(T, kern):
    """A_trace with the A4d extended C-line for Kdot in every sector; returns (A, Sig0, worst tail info)."""
    g, B, Binv, Sig = kern; L = T.L; Sig0 = float(np.sum(Sig[0]))
    sites = [s for lu in T.sl[0].links for s in lu]; cx = np.array([s // L for s in sites]); ct = np.array([s % L for s in sites])
    tot = 0.0; worst = dict(s_max=0, last_rel=0.0, remainder_rel=0.0); cache = {}
    for p in range(T.Ny):
        sl = T.sl[p]
        if id(sl) not in cache: cache[id(sl)] = Kdot_adapt(sl)
        kd, info = cache[id(sl)]
        for kk in ("s_max", "last_rel", "remainder_rel"): worst[kk] = max(worst[kk], info[kk])
        gh = np.fft.fft2(g[p]); Kr = np.real(np.fft.ifft2(gh * gh * (np.fft.fft2(Sig[p]) - Sig0)))
        Kc = Kr[(cx[:, None] - cx[None, :]) % L, (ct[:, None] - ct[None, :]) % L]
        tot += -0.5 * float(np.real(np.trace(Kc @ kd)))
    return tot, Sig0, worst
