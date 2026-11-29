"""EXP-101 P2-lite (registration notes/EXP-101_registration.md, amendment 1): sigma-side IR diagnostics on a large periodic-x,
ANTIPERIODIC-t (x, t) torus L x L, y periodic with Ny sectors. The twist is the production rank-2W Woodbury (sigma3d.Slice._poles /
residue_K / coincident_dn), with the slice's cut-site columns A = G0 P taken from an FFT torus kernel instead of a Dirichlet inverse.
Reduction (amendment 1, section A1.2): in a translation-invariant background T(z) = -4 term1 and c are uniform, so
(T_sad - 2 Y_bulk) = Ny (T_c - c) Sum sigma-dot = const x Sum_X d(X); the kill test is the (2, 4) pair difference of window sums of d.
Modes: CONTROLS | PROBE | RUN  -> exp081d_results/exp101/   [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "exp081d_results", "exp101"); os.makedirs(OUT, exist_ok=True)
import sigma3d as S3
FAIL = []; T0 = time.time()
def check(nm, ok, det=""):
    print(f"{nm:88s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
def kernel(L, m2):
    """G0(dx, dt) on the periodic-x, antiperiodic-t torus, for dx, dt in 0..L-1 (dt read as the representative in [0, L))."""
    kx = 2 * np.pi * np.arange(L) / L; kt = 2 * np.pi * (np.arange(L) + 0.5) / L
    E = m2 + 4 - 2 * np.cos(kx)[:, None] - 2 * np.cos(kt)[None, :]
    g = np.fft.ifft2(1.0 / E) * np.exp(1j * np.pi * np.arange(L) / L)[None, :]
    return g.real
def gval(g, L, X, Y):
    """G(X, Y) for site arrays X = (x, t), Y = (x', t'): kernel at ((x - x') mod L, (t - t') mod L), sign -1 when t < t' (antiperiodic)."""
    dx = (X[0] - Y[0]) % L; dtr = X[1] - Y[1]; s = np.where(dtr < 0, -1.0, 1.0)
    return s * g[dx, dtr % L]
class TorusSlice(S3.Slice):
    def __init__(self, L, m2, cutx, tcut, dense=False):
        self.N = N = L * L; idx = lambda x, t: x * L + t; self.L = L
        self.links = [(idx(x, tcut), idx(x, tcut + 1)) for x in cutx]; sites = [s for lu in self.links for s in lu]
        self.P = sites; self.W = len(self.links)
        if dense:
            H0 = np.zeros((N, N))
            for x in range(L):
                for t in range(L):
                    i = idx(x, t); H0[i, i] = 4.0 + m2; j = idx((x + 1) % L, t); H0[i, j] = H0[j, i] = -1.0
                    j = idx(x, (t + 1) % L); v = -1.0 if t + 1 < L else +1.0; H0[i, j] = H0[j, i] = v      # antiperiodic wrap
            self.G0 = np.linalg.inv(H0); self.A = self.G0[:, sites]
        else:
            g = kernel(L, m2); allX = np.array([(i // L, i % L) for i in range(N)]).T
            self.A = np.column_stack([gval(g, L, allX, np.array([[s // L], [s % L]])) for s in sites])
        self.M = self.A[sites, :]; self.s, self.Rp, self.Rm = ([], [], []) if self.W == 0 else self._poles()
class TorusS:                                        # the minimal S interface sigma3d.coincident_dn needs (+ Strip3D methods when dense)
    def __init__(self, L, Ny, cutx, tcut, s_cut=3.0, dense=False):
        self.L, self.Lx, self.Lt, self.Ny, self.N, self.s_cut, self.cutx, self.tcut = L, L, L, Ny, L * L, s_cut, list(cutx), tcut
        uniq = {p: TorusSlice(L, 2 - 2 * np.cos(2 * np.pi * p / Ny), cutx, tcut, dense) for p in range(Ny // 2 + 1)}
        self.sl = [uniq[p if p <= Ny // 2 else Ny - p] for p in range(Ny)]
    conv_into = S3.Strip3D.conv_into; B1 = S3.Strip3D.B1
def geometry(L, W): x0 = L // 2 - W // 2; return list(range(x0, x0 + W)), L // 2 - 1
def d_of(L, Ny, W, s_cut=3.0, dense=False, drop=None):
    cutx, tcut = geometry(L, W); S = TorusS(L, Ny, cutx, tcut, s_cut, dense)
    if drop is not None:                             # plant: drop the largest-|residue| pole of sector 0
        sp = S.sl[0]; j = int(np.argmax([np.abs(R).max() for R in sp.Rp])); sp.s = [v if i != j else np.inf for i, v in enumerate(sp.s)]
    return S, S3.coincident_dn(S).real
def B1hat0(L, Ny):                                   # Sum_Delta B1_0(Delta) = Bhat_0(K = 0), with B1_0 = (2/Ny) Sum_p G0_p^2 (gauge invariant)
    return float(sum(2.0 / Ny * np.sum(kernel(L, 2 - 2 * np.cos(2 * np.pi * p / Ny)) ** 2) for p in range(Ny)))
def window_sums(d, L, W, Rs):
    cutx, tcut = geometry(L, W); x = np.arange(L * L) // L; t = np.arange(L * L) % L; out = {}
    for R in Rs:
        m = (x >= cutx[0] - R) & (x <= cutx[-1] + R) & (t >= tcut + 1 - R) & (t <= tcut + R); out[R] = float(d[m].sum())
    return out
mode = sys.argv[1]
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)

if mode == "CONTROLS":
    # K1: FFT kernel vs dense inverse of the antiperiodic torus H0 (L = 12), every entry
    L = 12; m2 = 2 - 2 * np.cos(2 * np.pi * 1 / 8); Td = TorusSlice(L, m2, [5, 6], 5, dense=True); g = kernel(L, m2)
    allX = np.array([(i // L, i % L) for i in range(L * L)]).T
    Gf = np.array([gval(g, L, allX, np.array([[i // L], [i % L]])) for i in range(L * L)]).T
    e = np.abs(Gf - Td.G0).max() / np.abs(Td.G0).max(); check("K1: FFT antiperiodic kernel == dense inverse of the torus H0 (L 12, all entries, 1e-12 rel)", e <= 1e-12, f"{e:.1e}")
    for p, nm in ((0, "p = 0 (massless sector)"),):
        g0 = kernel(L, 0.0); Td0 = TorusSlice(L, 0.0, [5, 6], 5, dense=True)
        Gf0 = np.array([gval(g0, L, allX, np.array([[i // L], [i % L]])) for i in range(L * L)]).T
        e0 = np.abs(Gf0 - Td0.G0).max() / np.abs(Td0.G0).max(); check(f"K1b: same at {nm}: antiperiodic t keeps it finite (1e-12 rel)", e0 <= 1e-12, f"{e0:.1e}")
    # K2: d through the FFT-column path == d through the dense-G0 path (same torus; L 12, Ny 8, W 2 and 4)
    for W in (2, 4):
        _, dd = d_of(12, 8, W, dense=True); _, df = d_of(12, 8, W, dense=False); e = np.abs(dd - df).max() / np.abs(dd).max()
        check(f"K2: torus d, FFT-column path == dense-G0 path (L 12, Ny 8, W {W}; 1e-10 rel)", e <= 1e-10, f"{e:.1e}")
    # K2c: the plain sigma3d d assembly == production exp081c d at the EXP-100 B0 geometry (Dirichlet box, W = 2)
    import exp081c_numerics as C
    Sb = S3.Strip3D(18, 8, 16, [8, 9], 3, s_cut=3.0); dplain = S3.coincident_dn(Sb).real
    Sp = S3.Strip3D(18, 8, 16, [8, 9], 3, s_cut=3.0); C.install(Sp, refine="auto", lowrank=True, rank_drop=0); dprod = C.coincident_dn_c(Sp).real
    e = np.abs(dplain - dprod).max() / np.abs(dprod).max(); check("K2c: plain sigma3d d == production exp081c d at B0 W2 (Dirichlet; 1e-8 rel)", e <= 1e-8, f"{e:.1e}")
    # K3: the reduction on a dense small torus (L 12, Ny 8, W 2): T_sad (production sigma3d.saddle_term) == Ny T_c Sum sigma-dot, T(z) uniform
    S, d = d_of(12, 8, 2, dense=True); Ny = S.Ny; Tsad, dchk, sig, _ = S3.saddle_term(S, return_checks=True)
    B1 = S.B1(); G0 = np.array([sl.G0 for sl in S.sl], dtype=complex); Ainv = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
    Mk = np.zeros_like(G0); S.conv_into(Mk, Ainv, G0, 1.0 / Ny); term1 = sum(np.einsum("ij,ji->i", G0[k] @ Mk[k], G0[k]) for k in range(Ny)).real / Ny
    Tz = -4 * term1; spread = (Tz.max() - Tz.min()) / abs(Tz.mean())
    check("K3a: T(z) = -4 term1 uniform on the torus (1e-10 rel spread)", spread <= 1e-10, f"{spread:.1e}")
    red = Ny * Tz.mean() * float(np.real(np.sum(sig))); e = abs(red - Tsad.real) / abs(Tsad.real)
    check("K3b: production T_sad == Ny T_c Sum sigma-dot (the reduction; 1e-10 rel)", e <= 1e-10, f"{Tsad.real!r} vs {red!r}")
    Bh = float(np.real(np.sum(B1[0][0, :]))); e = abs(float(np.real(np.sum(sig))) - 2 * float(np.real(np.sum(dchk))) / Bh) / abs(float(np.real(np.sum(sig))))
    check("K3c: Sum sigma-dot == 2 Sum d / Bhat1_0(0) (translation invariance; 1e-10 rel)", e <= 1e-10, f"{e:.1e}")
    Bk = B1hat0(12, 8); e = abs(Bk - Bh) / abs(Bh); check("K3d: kernel-based Bhat1_0(0) == dense B1 row sum (1e-12 rel)", e <= 1e-12, f"{Bk!r} vs {Bh!r}")
    # K4: plant -- dropping the largest-residue pole of sector 0 must move the pair window sum at R = 4 (L 32, Ny 16) by > 1e-3 rel
    _, d2 = d_of(32, 16, 2); _, d4 = d_of(32, 16, 4); P = window_sums(d2, 32, 2, [4])[4] - window_sums(d4, 32, 4, [4])[4]
    _, d2p = d_of(32, 16, 2, drop=True); Pp = window_sums(d2p, 32, 2, [4])[4] - window_sums(d4, 32, 4, [4])[4]
    check("K4: plant (drop sector-0 largest-residue pole, W 2) moves P(R = 4) by > 1e-3 rel", abs(Pp - P) > 1e-3 * abs(P), f"{abs(Pp - P) / abs(P):.2e}")
    print("CONTROLS: " + ("all PASS" if not FAIL else f"FAILED {FAIL}"), flush=True); sys.exit(1 if FAIL else 0)

if mode == "PROBE":                                  # wall times only; no value printed or written
    for L, Ny in ((128, 32), (256, 32)):
        for W in (2, 4):
            t = time.time(); d_of(L, Ny, W); print(f"PROBE d_of L {L} Ny {Ny} W {W}: {time.time() - t:.1f} s", flush=True)
        t = time.time(); B1hat0(L, Ny); print(f"PROBE B1hat0 L {L} Ny {Ny}: {time.time() - t:.1f} s", flush=True)
    sys.exit(0)

if mode == "RUN":
    RS = [4, 8, 16, 32, 64, 128]; res = dict(runs={})                 # PRIMARY = L512_Ny64_sc3.0 (amendment 1, A1.3); the rest are nuisance arms
    for L, Ny, sc in ((512, 64, 3.0), (256, 64, 3.0), (512, 32, 3.0), (256, 64, np.inf), (128, 64, 3.0), (64, 64, 3.0), (32, 64, 3.0)):
        key = f"L{L}_Ny{Ny}_sc{sc}"; t = time.time(); r = {}
        Bh = B1hat0(L, Ny); Rs = [R for R in RS if 2 * R + 4 <= L]
        for W in (2, 4):
            _, d = d_of(L, Ny, W, s_cut=sc); r[f"W{W}"] = dict(full=float(d.sum()), win=window_sums(d, L, W, Rs), sigdot_per_layer=2 * float(d.sum()) / Bh)
        r["Bhat1_0"] = Bh; r["P_win"] = {R: r["W2"]["win"][R] - r["W4"]["win"][R] for R in Rs}; r["P_full"] = r["W2"]["full"] - r["W4"]["full"]
        r["sec"] = time.time() - t; res["runs"][key] = r
        print(f"{key}: Bhat1_0(0) {Bh:.6e}; Sum sigma-dot per layer W2 {r['W2']['sigdot_per_layer']:+.6f} W4 {r['W4']['sigdot_per_layer']:+.6f}; "
              f"P_full {r['P_full']:+.6e}; P(R) {', '.join(f'{R}: {v:+.6e}' for R, v in r['P_win'].items())} ({r['sec']:.0f}s)", flush=True)
    json.dump(res, open(os.path.join(OUT, "p2lite.json"), "w"), indent=1, default=float); print("RUN written", flush=True)
