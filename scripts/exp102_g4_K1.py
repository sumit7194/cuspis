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

def path_nodes(beta, h, cpts=10):
    """(a1, a2, ww) of exp102_core.inner_path (legs 0 -> 1/4 -> 1/4 + i Im b -> b, b -> 3/4 + i Im b -> 3/4 -> 1; sub-panels <= h), with
    inner()'s convention coef = 2 ww (inner_path's coef is 2 wi (hi - lo), so ww = wi (hi - lo))."""
    x, w = leggauss(cpts); u = 0.5 * (x + 1); wu = 0.5 * w; yb = beta.imag; out = []
    legs1 = [(0.0, 0.25), (0.25, 0.25 + 1j * yb), (0.25 + 1j * yb, beta)]; legs2 = [(beta, 0.75 + 1j * yb), (0.75 + 1j * yb, 0.75), (0.75, 1.0)]
    for legs, partner in ((legs1, lambda a: beta - a), (legs2, lambda a: 1 + beta - a)):
        for p, q in legs:
            m = max(1, int(np.ceil(abs(q - p) / h)))
            for k in range(m):
                lo = p + (q - p) * k / m; hi = p + (q - p) * (k + 1) / m
                for ui, wi in zip(u, wu): a1 = lo + ui * (hi - lo); out.append((a1, partner(a1), wi * (hi - lo)))
    return out

class KT:
    """FFT/low-rank operator X_k(beta) on the full periodic L x L slice, Ny = L sectors (as PTorus(L, L, W))."""
    def __init__(s, L, W, kern=None, npt=40):
        s.L, s.W, s.Ny, s.n2, s.npt = L, W, L, 2 * W, npt
        s.T = X.PTorus(L, L, W); s.kern = kern if kern is not None else X.kernels_3d(L, L); g, B, Binv, _ = s.kern
        sites = [x for lu in s.T.sl[0].links for x in lu]; cx = [x // L for x in sites]; ct = [x % L for x in sites]
        s.C = sorted({cls(p, L) for p in range(L)})
        s.U = {c: np.array([np.roll(np.roll(g[c], cx[a], 0), ct[a], 1) for a in range(s.n2)]) for c in s.C}     # U_c[a](x) = g_c(x - c_a)
        s.gh = F2(g); s.Bih = F2(Binv); s.Bh = F2(B)
    def set_beta(s, beta, plant=None, path=False):
        x, w = leggauss(s.npt); u = 0.5 * (x + 1); wu = 0.5 * w; n2 = s.n2
        nodes = []
        if path and beta.imag >= 1.5: nodes = path_nodes(beta, 0.125 if beta.imag <= 12 else 0.5)          # G4-K.6: production converged inner_path
        else:
            for ui, wi in zip(u, wu):
                nodes += [(ui * beta, (1 - ui) * beta, wi * beta), (beta + ui * (1 - beta), 1 - ui * (1 - beta), wi * (1 - beta))]
        Ka = {c: [s.T.sl[c].K(a1) for a1, _, _ in nodes] for c in s.C}; Kb = {c: [s.T.sl[c].K(a2) for _, a2, _ in nodes] for c in s.C}
        ww = np.array([2 * x_[2] for x_ in nodes])
        s.Lam = {}; s.LamAbs = {}; s.npieces = {}
        for c in s.C:
            sp = s.T.sl[c]; v = -np.einsum('n,nab->ab', ww, np.array(Ka[c]) + np.array(Kb[c]))
            va = np.einsum('n,nab->ab', np.abs(ww), np.abs(np.array(Ka[c])) + np.abs(np.array(Kb[c])))   # entrywise Sum |pieces| (k1' bound)
            for j, sj in enumerate(sp.s):
                f = 2j * np.pi / np.expm1(2 * np.pi * sj); v = v + 4 * f * (-sp.Rp[j] + sp.Rm[j]); va = va + 4 * abs(f) * (np.abs(sp.Rp[j]) + np.abs(sp.Rm[j]))
            s.Lam[c] = v * (1 + plant) if (plant is not None and c == 1) else v
            s.LamAbs[c] = va; s.npieces[c] = 2 * len(nodes) + 2 * len(sp.s)
        s.tq_scale = 1.0; s.drop = None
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
            if s.drop is not None and (c, d) == s.drop: continue
            y += s.tq_scale * (V.T @ (s.Tq[(c, d)] @ (V @ v.reshape(-1)))).reshape(L, L)
        return y / Ny
    def pair_part(s, k, v, pair):
        """the Tq contribution of one class pair (c, d) to X_k v (for the impact-placed k1' plant)."""
        L, Ny = s.L, s.Ny; y = np.zeros((L, L), dtype=complex)
        for r in range(Ny):
            c = cls(r, Ny); d = cls((k - r) % Ny, Ny)
            if (c, d) != pair: continue
            V = (s.U[c][:, None] * s.U[d][None, :]).reshape(s.n2 * s.n2, -1); y += (V.T @ (s.Tq[(c, d)] @ (V @ v.reshape(-1)))).reshape(L, L)
        return IF2(F2(y / Ny) * s.Bih[k])
    def lin_abs(s, k, va):
        """|y_abs| operator of the k1' bound: |B1^-1| * Sum_r |U_r| (|G0_{k-r}| * (Lam_abs_r |U_r| |v|)) / Ny, all pieces in absolute value."""
        L, Ny = s.L, s.Ny; y = np.zeros((L, L))
        if not hasattr(s, 'gah'): g, B, Binv, _ = s.kern; s.gah = F2(np.abs(g)); s.Biah = F2(np.abs(Binv))
        for r in range(Ny):
            c = cls(r, Ny); Ua = np.abs(s.U[c]); Z = np.tensordot(s.LamAbs[c], Ua * va, axes=(1, 0))
            y += np.sum(Ua * np.abs(np.real(IF2(F2(Z) * s.gah[(k - r) % Ny]))), axis=0)
        return np.abs(np.real(IF2(F2(y / Ny) * s.Biah[k])))
    def Xv(s, k, v): return IF2(F2(s.dB(k, v)) * s.Bih[k])
    def ritz(s, k, m, ncv=None, v0=None):
        N = s.L * s.L; cnt = [0]
        def mv(x): cnt[0] += 1; return s.Xv(k, x.reshape(s.L, s.L)).reshape(-1)
        op = sla.LinearOperator((N, N), matvec=mv, dtype=complex)
        lam = sla.eigs(op, k=m, which='LM', ncv=ncv or min(N - 1, 2 * m + 1), tol=0, return_eigenvectors=False, maxiter=100000, v0=v0)
        return lam[np.argsort(-np.abs(lam))], cnt[0]
    def F(s, k, m, ncv=None, v0=None):
        lam, nmv = s.ritz(k, m, ncv, v0); return float(np.sum(np.log(np.abs(1 + lam)) - lam.real)), lam, nmv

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
# ---------------------------------------------------------------- G4-K.2b amended controls (PRECHECK2 first, then CTRL2)
PC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp081d_results", "exp102", "G4_K1_precheck2.json"); U_ = np.finfo(float).eps / 2
def vrand(n, s, k, i): r = np.random.default_rng([n, int(round(s * 100)), k, i]); return r.standard_normal((n, n)) + 1j * r.standard_normal((n, n))
def k1bound(K, k, v, Xv_norm):
    c = max(K.npieces.values()) + 4 * np.log2(K.L * K.L); return c * U_ * np.linalg.norm(K.lin_abs(k, np.abs(v))) + 10 * U_ * Xv_norm, c
if mode == "PRECHECK2":
    import json; out = {"k1": {}, "k6": {}, "k3": {}, "k5": {}}; W = 2
    for n in (12, 16):
        K = KT(n, W); K.set_beta(0.5 + 0.25j); rows = []
        for k in range(n):
            for i in range(3):
                v = vrand(n, 0.25, k, i); b, c = k1bound(K, k, v, np.linalg.norm(K.Xv(k, v))); rows.append(b)
        out["k1"][str(n)] = rows; print(f"PRE k1' n {n} s 0.25: c = {c:.0f} (n_p {max(K.npieces.values())}); bound abs min / max {min(rows):.2e} / {max(rows):.2e}", flush=True)
        if n == 12:
            v = vrand(n, 0.25, 1, 0); pairs = sorted({(cls(r, n), cls((1 - r) % n, n)) for r in range(n)})
            imp = {pq: float(np.linalg.norm(K.pair_part(1, v, pq))) for pq in pairs}; best = max(imp, key=imp.get)
            out["k1_plant"] = dict(pair=list(best), impact=imp[best], bound=rows[3], ratio=imp[best] / rows[3])
            print(f"PRE k1' plant n 12 s 0.25 k 1 v0: drop pair {best}: |Delta| {imp[best]:.2e} vs bound {rows[3]:.2e} -> predicted ratio {imp[best] / rows[3]:.1e}", flush=True)
    for n in (16, 24):
        K = KT(n, W)
        for s_ in (0.25, 3.0):
            K.set_beta(0.5 + 1j * s_); out["k6"][f"{n}_{s_}"] = [2 * k1bound(K, k, vrand(n, s_, k, i), np.linalg.norm(K.Xv(k, vrand(n, s_, k, i))))[0] for k in range(n) for i in range(3)]
        ref = dense_ref(n, W, (0.25, 1.0, 2.0, 3.0))
        for s_ in (0.25, 1.0, 2.0, 3.0):
            fl = 0.0; tl = 0.0; dF = 0.0; F = 0.0; elin = 0.0
            for Xk, f, lam in ref[s_]:
                elin = max(elin, float(np.max(np.abs(1e-6 * lam / (1 + lam)))))
                fl += U_ * np.linalg.norm(Xk, 2) / np.min(np.abs(1 + lam)); tl += abs(np.sum(np.log(np.abs(1 + lam[32:])) - lam[32:].real))
                dF += 1e-6 * float(np.sum((lam / (1 + lam) - lam).real)); F += f
            out["k3"][f"{n}_{s_}"] = dict(floor=fl, tail=tl, tol=2 * fl + 2 * tl, F=F); out["k5"][f"{n}_{s_}"] = dict(dF=dF, rel=abs(dF / F), ratio=abs(dF / F) / 1e-10, eps_lin=elin)
            print(f"PRE n {n} s {s_}: k3' tol abs {2 * fl + 2 * tl:.2e} (floor {fl:.2e}, tail {tl:.2e}; rel {(2 * fl + 2 * tl) / abs(F):.1e}); k5' predicted dF {dF:+.3e} (rel {abs(dF / F):.1e}, ratio {abs(dF / F) / 1e-10:.1e}, eps_lin {elin:.1e}); k6 bound max {max(out['k6'].get(f'{n}_{s_}', [0])):.1e}", flush=True)
        del ref
    ok5 = [q for q in out["k5"] if out["k5"][q]["eps_lin"] <= 1e-2]; best = max(ok5, key=lambda q: out["k5"][q]["rel"]); out["k5_at"] = best   # G4-K.2b pre-run amendment
    print(f"PRE k5' placed by impact at (n, s) = {best}: predicted ratio {out['k5'][best]['ratio']:.1e}", flush=True)
    json.dump(out, open(PC, "w"), indent=1)
if mode == "CTRL2":
    import json; P = json.load(open(PC)); fails = []; W = 2
    for n in (12, 16):                                                                     # k1'
        ref = dense_ref(n, W, (0.25, 1.0, 2.0, 3.0)); K = KT(n, W)
        for s_ in (0.25, 1.0, 2.0, 3.0):
            K.set_beta(0.5 + 1j * s_); worst = 0.0; j = 0
            for k in range(n):
                for i in range(3):
                    v = vrand(n, s_, k, i); a = K.Xv(k, v).reshape(-1); b = ref[s_][k][0] @ v.reshape(-1); g_ = np.linalg.norm(a - b)
                    worst = max(worst, g_ / P["k1"][str(n)][j] if s_ == 0.25 else g_ / np.linalg.norm(b)); j += 1
            if s_ == 0.25: chk(f"k1' n {n} s 0.25: |FFT - dense| <= c u |y_abs| + 10 u |Xv| (derived, abs)", worst <= 1.0, f"max gap / bound {worst:.2e}", fails)
            else: chk(f"k1' n {n} s {s_}: FFT == dense, 1e-12 rel", worst <= 1e-12, f"max rel {worst:.1e}", fails)
            if n == 12 and s_ == 0.25:
                K.drop = tuple(P["k1_plant"]["pair"]); v = vrand(n, 0.25, 1, 0); g_ = np.linalg.norm(K.Xv(1, v).reshape(-1) - ref[s_][1][0] @ v.reshape(-1)); K.drop = None
                r_ = g_ / P["k1"]["12"][3]; chk(f"k1' plant (drop pair {tuple(P['k1_plant']['pair'])}) must fire >= 1e2 x bound (predicted {P['k1_plant']['ratio']:.1e})", r_ >= 1e2, f"ratio {r_:.1e}", fails)
        del ref
    for n in (16, 24):                                                                     # k2 / k3' / k5' / k6
        S = (0.25, 1.0, 2.0, 3.0); ref = dense_ref(n, W, S); K = KT(n, W)
        for s_ in S:
            K.set_beta(0.5 + 1j * s_); Fd = sum(r[1] for r in ref[s_]); F32 = 0.0; F64 = 0.0
            for k in range(n): F32 += K.F(k, 32)[0]; F64 += K.F(k, 64)[0]
            pk = P["k3"][f"{n}_{s_}"]; e2 = abs(F32 - Fd) / abs(Fd)
            chk(f"k2 n {n} s {s_}: Krylov F == dense slogdet F (1e-10 rel; unchanged)", e2 <= 1e-10, f"rel {e2:.1e} (derived 2 floor + tail would be {pk['tol'] / abs(Fd):.1e}, descriptive)", fails)
            chk(f"k3' n {n} s {s_}: |F32 - F64| <= 2 Sum u||X||/min|1+lam| + 2 tail (abs)", abs(F32 - F64) <= pk["tol"], f"|dF| {abs(F32 - F64):.2e} vs {pk['tol']:.2e}", fails)
            if f"{n}_{s_}" == P["k5_at"]:
                K.tq_scale = 1 + 1e-6; Fp = sum(K.F(k, 32)[0] for k in range(n)); K.tq_scale = 1.0; ep = abs(Fp - Fd) / abs(Fd); pr = P["k5"][P["k5_at"]]["rel"]
                chk(f"k5' plant Tq x (1 + 1e-6) at {P['k5_at']}: k2 must FAIL >= 1e2 x tol, within x2 of predicted {pr:.1e}", ep >= 1e-8 and 0.5 <= ep / pr <= 2, f"rel {ep:.2e} (ratio to tol {ep / 1e-10:.1e}; / predicted {ep / pr:.2f})", fails)
        for s_ in (0.25, 3.0):
            worst = 0.0; j = 0
            for k in range(n):
                for i in range(3):
                    v = vrand(n, s_, k, i).reshape(-1); worst = max(worst, np.linalg.norm(ref[s_][k][0] @ v - ref[s_][(n - k) % n][0] @ v) / P["k6"][f"{n}_{s_}"][j]); j += 1
            chk(f"k6 n {n} s {s_}: dense |(X_k - X_(Ny-k)) v| <= 2 x k1' bound", worst <= 1.0, f"max / bound {worst:.2e}", fails)
        del ref
    print("FAILED: " + str(fails) if fails else "ALL K1 (G4-K.2b) CONTROLS PASS", flush=True); sys.exit(1 if fails else 0)
if mode == "PROBE":
    L, W, s = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); t = time.time(); K = KT(L, W); t1 = time.time(); K.set_beta(0.5 + 1j * s); t2 = time.time()
    v = np.random.default_rng(1).standard_normal((L, L)) + 0j; t3 = time.time(); K.Xv(1, v); tm = time.time() - t3
    ks = [0, 1, L // 4]; res = []
    for k in ks:
        t4 = time.time(); f, lam, c = K.F(k, 32); res.append((k, f, c, time.time() - t4))
    print(f"PROBE L {L} W {W} s {s}: setup {t1 - t:.1f} s, set_beta {t2 - t1:.1f} s, one matvec {tm:.2f} s; " + "; ".join(f"k {k}: F {f:+.6e} ({c} matvecs, {dt:.0f} s)" for k, f, c, dt in res)
          + f"; est. node (Ny/2+1 classes... all {L} sectors) {np.mean([r[3] for r in res]) * L / 60:.1f} min; RSS {rss():.2f} GiB", flush=True)
