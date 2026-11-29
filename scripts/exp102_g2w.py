"""EXP-102 A8: windowed (FFT, low-rank) G2 on the periodic zero-mode-excluded torus (registration A8, 2ec12b9).
Identity: A_trace + Term B == 1/2 (t0 + T_sad) - Y_A.  G_p = G0_p - U_p K_p U_p^T, U_p(x, a) = g_p(x - c_a); tau_k(X, Y) = Tr(Binv_k (X o Y)).
  CTRL12 : every piece == the dense code at n = 12 W2 (c1, c2)
  RUN n  : W2 and W4 at torus size n (c3 at W2; the reading at W4; plant c4 at W4), cpts 24 and 48            [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
RAD, MC = 1e-3, 64
F2, IF2 = np.fft.fft2, np.fft.ifft2
def cls(p, Ny): return min(p, Ny - p)
class LR:
    """Low-rank FFT machinery for PTorus(L, L, W) (FFT mode). Class-summed contraction tensors over ordered sector pairs (p, q), k = p + q."""
    def __init__(s, L, W, kern, T):
        s.L, s.W, s.Ny, s.T = L, W, L, T; g, B, Binv, Sig = kern; s.g, s.B, s.Binv, s.Sig = g, B, Binv, Sig; n2 = 2 * W
        sites = [x for lu in T.sl[0].links for x in lu]; s.cx = [x // L for x in sites]; s.ct = [x % L for x in sites]
        s.C = sorted({cls(p, L) for p in range(L)})
        s.U = {c: np.array([np.roll(np.roll(g[c], s.cx[a], 0), s.ct[a], 1) for a in range(n2)]) for c in s.C}      # U_c[a](x) = g_c(x - c_a)
        s.Tt = {}; s.Lq = {}; s.Lp = {}; s.Cc = {}; t = time.time(); bh = {}
        for p in range(L):
            for q in range(L):
                k = (p + q) % L; cp, cq = cls(p, L), cls(q, L)
                if k not in bh: bh[k] = F2(Binv[k])
                V = (s.U[cp][:, None] * s.U[cq][None, :]).reshape(n2 * n2, L, L)
                cv = np.real(IF2(F2(V) * bh[k])); Tm = V.reshape(n2 * n2, -1) @ cv.reshape(n2 * n2, -1).T          # T[(a c), (b d)]
                Tt = Tm.reshape(n2, n2, n2, n2).transpose(0, 2, 1, 3).reshape(n2 * n2, n2 * n2)                # -> [(a b), (c d)]
                Pq = F2(Binv[k] * g[q]); Pp = F2(Binv[k] * g[p])
                Lqp = s.U[cp].reshape(n2, -1) @ np.real(IF2(F2(s.U[cp]) * Pq)).reshape(n2, -1).T                 # L_{k; G0_q; U_p}
                Lpq = s.U[cq].reshape(n2, -1) @ np.real(IF2(F2(s.U[cq]) * Pp)).reshape(n2, -1).T                 # L_{k; G0_p; U_q}
                cc = L * L * float(np.sum(Binv[k] * g[p] * g[q]))
                key = (cp, cq)
                for D_, v in ((s.Tt, Tt), (s.Lq, Lqp), (s.Lp, Lpq), (s.Cc, cc)): D_[key] = D_.get(key, 0) + v
        s.prec = time.time() - t
    def K(s, c, a): return s.T.sl[c].K(a)
    def tau(s, cp, cq, K1=None, K2=None, R1=None, R2=None, const=True):
        """tau summed over the class pair of G-type factors: factor 1 = G0_p - U K1 U^T (or -U R1 U^T if R1), factor 2 likewise."""
        key = (cp, cq); v = s.Cc[key] if (const and R1 is None and R2 is None) else 0.0
        A1 = -R1 if R1 is not None else (-K1 if K1 is not None else None); A2 = -R2 if R2 is not None else (-K2 if K2 is not None else None)   # factor = [G0] + U A U^T
        if R2 is None and A1 is not None: v = v + np.sum(A1 * s.Lq[key])                 # tau(U A1 U^T, G0_q) = sum(A1 o L_{G0_q; U_p})
        if R1 is None and A2 is not None: v = v + np.sum(A2 * s.Lp[key])                 # tau(G0_p, U A2 U^T)
        if A1 is not None and A2 is not None: v = v + A1.reshape(-1) @ s.Tt[key] @ A2.reshape(-1)
        return v
    # ---- pieces
    def TB_node(s, x):
        Kp = {c: s.K(c, 0.5 + 1j * x) for c in s.C}; Km = {c: s.K(c, 0.5 - 1j * x) for c in s.C}
        v = sum((-Kp[cp]).reshape(-1) @ s.Tt[(cp, cq)] @ (-Km[cq]).reshape(-1) for cp in s.C for cq in s.C)
        return float(np.real(v)) / s.Ny
    def t0(s, rad=RAD, M=MC, Kscale=1.0):
        th = 2 * np.pi * np.arange(M) / M; tot = 0j
        def ker(al, up): e = np.exp(-2j * np.pi * al) if up else np.exp(2j * np.pi * al); return 2j * np.pi * al * e / (e - 1) ** 2
        for cp in s.C:
            for cq in s.C:
                sa, sb = s.T.sl[cp], s.T.sl[cq]
                locs = [(a0, "a") for sj in sa.s for a0 in (1j * sj, -1j * sj)] + [(a0, "b") for sj in sb.s for a0 in (-1j * sj, 1j * sj)]
                merged = []
                for a0, tag in locs:
                    hit = [m for m in merged if abs(m[0] - a0) < 1e-2 * rad]
                    if hit: hit[0][1].add(tag)
                    else: merged.append([a0, {tag}])
                for a0, tags in merged:
                    up = a0.imag > 0
                    if len(tags) == 2:
                        t_ = 0
                        for t in th:
                            dz = rad * np.exp(1j * t); al = a0 + dz
                            t_ = t_ + 2 * s.tau(cp, cq, K1=Kscale * sa.K(al), K2=Kscale * sb.K(-al)) * ker(al, up) * dz
                        tot += (2j * np.pi) * t_ / M
                    elif "a" in tags:
                        j = int(np.argmin([abs(abs(a0.imag) - sj) for sj in sa.s])); RK = sa.Rp[j] if up else sa.Rm[j]
                        tot += (2j * np.pi) * 2 * s.tau(cp, cq, R1=Kscale * RK, K2=Kscale * sb.K(-a0)) * ker(a0, up)
                    else:
                        j = int(np.argmin([abs(abs(a0.imag) - sj) for sj in sb.s])); RK = sb.Rp[j] if (-a0).imag > 0 else sb.Rm[j]
                        tot += (2j * np.pi) * 2 * (-1) * s.tau(cp, cq, K1=Kscale * sa.K(a0), R2=Kscale * RK) * ker(a0, up)   # G_p o (-Rfull_q)
        return float(np.real(tot)) / s.Ny
    def d_sig(s):
        L, Ny = s.L, s.Ny; d = np.zeros((L, L), dtype=complex)
        for p in range(Ny):
            c = cls(p, Ny); sp = s.T.sl[c]
            for j, sj in enumerate(sp.s):
                for RK, a0, up in ((sp.Rp[j], 1j * sj, True), (sp.Rm[j], -1j * sj, False)):
                    diagR = -np.einsum("ax,ab,bx->x", s.U[c].reshape(2 * s.W, -1), RK, s.U[c].reshape(2 * s.W, -1)).reshape(L, L)
                    d += (2j * np.pi) * diagR * S3._kdn(a0, up)
        d /= Ny; sig = np.real(IF2(F2(s.Binv[0]) * F2(2 * d))); return d, sig
    def Tsad(s, sig):
        L, Ny = s.L, s.Ny; Ssig = float(np.sum(sig)); tot = 0.0; gh = {r: F2(s.g[r]) for r in range(Ny)}
        for k in range(Ny):
            for q in range(Ny):
                r = (k - q) % Ny; P = s.Binv[k] * s.g[q]; Cv = float(np.sum(s.g[r] * np.real(IF2(F2(P) * gh[r])))); tot += Cv
        return -4.0 / Ny * Ssig * tot
    def YA(s, sig):
        L, Ny = s.L, s.Ny; Lam = sum(float(np.sum(s.Binv[k] * s.g[k])) for k in range(Ny)) / Ny
        term1 = sum(float(np.real(IF2(F2(s.g[k]) * F2(s.Sig[k] / 4.0) * F2(s.g[k])))[0, 0]) for k in range(Ny)) / Ny
        cA = -4 * term1 + 2 * Lam * float(np.sum(s.B[0])); return 0.5 * Ny * cA * float(np.sum(sig)), dict(Lam=Lam, term1=term1, cA=cA)
def pieces(L, W, cpts_list=(24, 48), kern=None, plantK=None):
    kern = kern or X.kernels_3d(L, L); T = X.PTorus(L, L, W)
    if plantK:
        for sl in set(T.sl):
            K0, Rp0, Rm0 = sl.K, sl.Rp, sl.Rm; sl.K = (lambda a, K0=K0: K0(a) * (1 + plantK))
    t = time.time(); lr = LR(L, W, kern, T); out = dict(prec_sec=lr.prec)
    t0 = lr.t0(); d, sig = lr.d_sig(); Ts = lr.Tsad(sig); YA, yinfo = lr.YA(sig); lhs = 0.5 * (t0 + Ts) - YA
    out.update(t0=t0, Tsad=Ts, YA=YA, lhs=lhs, d=d, sig=sig, yinfo=yinfo)
    for c in cpts_list:
        At, _, tA = X.A_trace_adapt(T, kern, cpts=c); TB, tB = X.cline_adaptive(lr.TB_node, cpts=c)
        out[c] = dict(A_trace=At, TermB=float(TB), rhs=At + float(TB), e=abs(lhs - (At + float(TB))) / abs(lhs), smax=(tA["s_max"], tB["s_max"]))
    out["sec"] = time.time() - t; return out
mode = sys.argv[1]; D = os.path.join(HERE, "exp081d_results", "exp102")
if mode == "CTRL12":
    w = pieces(12, 2, (24,))
    Td = X.PTorus(12, 12, 2, dense=True); B1 = Td.B1(); Ny = Td.Ny; A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
    dB0 = Td.inner_beta0(1.0, dn=True, rad=RAD, M=MC); t0d = float(sum(np.trace(np.linalg.solve(B1[k], dB0[k])) for k in range(Ny)).real)
    Tsd, dd, sigd, gap = S3.saddle_term(Td, B1, return_checks=True); Tsd = float(Tsd.real)
    G0 = np.array([sl.G0 for sl in Td.sl], dtype=complex); Lam = (A * G0).sum(axis=0).sum(axis=1) / Ny; Mm = np.zeros_like(G0); Td.conv_into(Mm, A, G0, 1.0 / Ny)
    term1 = sum(np.einsum("ij,ji->i", G0[k] @ Mm[k], G0[k]) for k in range(Ny)) / Ny; cA = (-4 * term1 + 2 * (B1[0] @ Lam)).real
    YAd = 0.5 * Ny * float(np.real(np.sum(cA * np.linalg.solve(B1[0], 2 * dd))))
    G2 = json.load(open(os.path.join(D, "G2_A5.json")))["res"]["2"]["24"]
    rows = [("A_trace", w[24]["A_trace"], G2["A_trace"]), ("Term B", w[24]["TermB"], G2["TermB"]), ("t0 (rad 1e-3, M 64)", w["t0"], t0d), ("T_sad", w["Tsad"], Tsd), ("Y_A", w["YA"], YAd)]
    ok = True
    for nm, a, b in rows:
        e = abs(a - b) / abs(b); ok &= e <= 1e-11; print(f"(c1) {nm:22s} windowed {a!r}  dense {b!r}  rel {e:.1e} -> {'PASS' if e <= 1e-11 else 'FAIL'}", flush=True)
    ed = np.abs(w["d"].reshape(-1) - dd).max() / np.abs(dd).max(); ok &= ed <= 1e-12
    print(f"(c2) d(x) windowed == dense: {ed:.1e} -> {'PASS' if ed <= 1e-12 else 'FAIL'}; dense gap check {gap:.1e}; windowed identity e (cpts 24) {w[24]['e']:.2e}; precompute {w['prec_sec']:.0f} s", flush=True)
    json.dump(dict(rows=[(n_, a, b) for n_, a, b in rows], d_err=float(ed), e_w=w[24]["e"], ok=bool(ok)), open(os.path.join(D, "A8_ctrl12.json"), "w"), indent=1)
    sys.exit(0 if ok else 1)
if mode == "RUN":
    n = int(sys.argv[2]); kern = X.kernels_3d(n, n); res = {}
    for W in (2, 4):
        r = pieces(n, W, (24, 48), kern); res[W] = {k_: v for k_, v in r.items() if k_ not in ("d", "sig")}
        for c in (24, 48): print(f"n {n} W{W} cpts {c}: A_trace {r[c]['A_trace']!r} Term B {r[c]['TermB']!r} rhs {r[c]['rhs']!r} | t0 {r['t0']!r} T_sad {r['Tsad']!r} Y_A {r['YA']!r} lhs {r['lhs']!r} | e {r[c]['e']:.2e} (s_max {r[c]['smax']}; {r['sec']:.0f} s)", flush=True)
        lab = "(c3) W2 control" if W == 2 else "READING W4"
        print(f"{lab}: identity <= 1e-8 at cpts 24 and 48: {'PASS' if max(r[24]['e'], r[48]['e']) <= 1e-8 else 'FAIL'}", flush=True)
    p = pieces(n, 4, (24,), kern, plantK=1e-5); rp = abs(p[24]["rhs"] - res[4]["lhs"]) / abs(res[4]["lhs"]) / 1e-8
    print(f"(c4) plant K x (1 + 1e-5) every sector, W4: residual ratio to tol {rp:.1e} -> {'PASS' if rp > 1e2 else 'FAIL'}", flush=True)
    json.dump(dict(res=res, plant_ratio=rp), open(os.path.join(D, f"A8_run{n}.json"), "w"), indent=1, default=lambda o: float(np.real(o)) if np.isscalar(o) else str(o))
