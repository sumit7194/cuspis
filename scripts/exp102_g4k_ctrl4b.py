"""EXP-102 G4-K.4b (registration in notes): SRC = the clean sum-rule gate at L64 (W2, W4; cpts 24; converged inner; 1/2 C[TrM] + C[TB] = 0) + plant;
KW4 = W4 node-level controls k2w / k3w / k6w + plant on dense n 16 / 24 built from the FFT kernel's G0 / A / M (production residues), s 0.25 / 2 / 3.   [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); _a = sys.argv[1:]; sys.argv = [sys.argv[0], "NONE"]
exec(open(os.path.join(HERE, "exp102_g4_K1.py")).read())                                               # KT, path_nodes, vrand, k1bound, chk, dense_ref ...
src = open(os.path.join(HERE, "exp102_g4k_sumrule.py")).read(); exec(src[src.index("def TrM_node"):src.index("def chk(")])
src = open(os.path.join(HERE, "exp102_g4k_sr_diag.py")).read(); exec(src[src.index("def TrM_conv"):src.index("L = 64; kern")])
exec(open(os.path.join(HERE, "exp102_g2w.py")).read().split("mode = sys.argv[1]")[0])
u_ = np.finfo(float).eps / 2
src = open(os.path.join(HERE, "exp102_g4k_row.py")).read(); exec(src[src.index("def Ek("):src.index("mode, L, W = _a[0]")])   # Ek (G4-K.3)
fails = []; D = os.path.join(HERE, "exp081d_results", "exp102")
if _a[0] == "SRC":                                                                          # SRC [L] [W] (G4-K.5c: L and W arguments; default L64, both W)
    L = int(_a[1]) if len(_a) > 1 else 64; Ws = (int(_a[2]),) if len(_a) > 2 else (2, 4); kern = X.kernels_3d(L, L); out = {}
    sys.path.insert(0, os.path.join(HERE, "..", "tools")); from runcfg import check
    check(requested=dict(L=_a[1]) if len(_a) > 1 else {}, parsed=dict(mode="SRC", L=L, W="/".join(map(str, Ws)), cpts=24), label=os.environ.get("RUN_LABEL", ""))
    for W in Ws:
        T = X.PTorus(L, L, W); lr = LR(L, W, kern, T); t = time.time()
        C_TrM, iT = X.cline_adaptive(lambda s: float(np.real(TrM_conv(lr, T, s))), cpts=24); C_TB, iB = X.cline_adaptive(lr.TB_node, cpts=24)
        e = abs(0.5 * C_TrM + C_TB) / abs(C_TB); out[str(W)] = dict(half_C_TrM=0.5 * C_TrM, C_TB=C_TB, e=e, smax=(iT["s_max"], iB["s_max"]))
        chk(f"SRc L{L} W{W} cpts 24: 1/2 C[TrM] + C[TB] == 0 (1e-8 rel; converged inner)", e <= 1e-8, f"e {e:.2e} (1/2 C[TrM] {0.5 * C_TrM:+.12e}, C[TB] {C_TB:+.12e}; s_max {iT['s_max']}/{iB['s_max']}; {time.time() - t:.0f} s)", fails)
        if W == 4:
            ep = abs(0.5 * C_TrM + C_TB * (1 + 1e-5)) / abs(C_TB * (1 + 1e-5))
            chk("SRc plant C[TB] x (1 + 1e-5) at W4: e >= 1e2 x tol and within x2 of predicted 1e-5", ep >= 1e-6 and 0.5 <= ep / 1e-5 <= 2, f"e {ep:.2e}", fails)
    json.dump(out, open(os.path.join(D, f"G4K_SRc_L{L}_W{'_'.join(map(str, Ws))}.json"), "w"), indent=1)
if _a[0] == "KW4":
    def dense_kernel_inputs(n, W):
        Td = X.PTorus(n, n, W, dense=True); Tf = X.PTorus(n, n, W); g = X.kernels_3d(n, n)[0]
        for p in range(n // 2 + 1):
            sl = Td.sl[p]; G0 = np.array([[g[p][(i // n - j // n) % n, (i % n - j % n) % n] for j in range(n * n)] for i in range(n * n)])
            sites = [s_ for lu in sl.links for s_ in lu]; sl.G0 = G0; sl.A = G0[:, sites]; sl.M = G0[np.ix_(sites, sites)]; sl.s, sl.Rp, sl.Rm = Tf.sl[p].s, Tf.sl[p].Rp, Tf.sl[p].Rm
        return Td
    W = 4; pre = {}; store = {}
    for n in (16, 24):
        Td = dense_kernel_inputs(n, W); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]; K = KT(n, W)
        C_ = sorted({cls(p, n) for p in range(n)}); mult = {c: sum(1 for p in range(n) if cls(p, n) == c) for c in C_}
        for s_ in (0.25, 2.0, 3.0):
            b = 0.5 + 1j * s_; Bb = Td.inner(1.0, b) if s_ < 1.5 else X.inner_path(Td, 1.0, b, 0.125, 10); Fd = 0.0; tl = 0.0; Ed = 0.0; dF = 0.0; el = 0.0; Xs = {}
            for k in range(n):
                Xk = Ad[k] @ (Bb[k] - B1d[k]); sg, ld = np.linalg.slogdet(np.eye(Td.N) + Xk); lam = np.linalg.eigvals(Xk); lam = lam[np.argsort(-np.abs(lam))]
                Fd += float(ld) - float(np.trace(Xk).real); tl += abs(np.sum(np.log(np.abs(1 + lam[32:])) - lam[32:].real)); Ed += Ek(lam[:32], s_)
                dF += 1e-6 * float(np.sum((lam / (1 + lam) - lam).real)); el = max(el, float(np.max(np.abs(1e-6 * lam / (1 + lam))))); Xs[k] = Xk
            pre[(n, s_)] = dict(Fd=Fd, tol2=2 * Ed + 2 * tl, dF=dF, rel=abs(dF / Fd), eps_lin=el); store[(n, s_)] = Xs if s_ == 2.0 else None
            print(f"PRE n {n} s {s_}: F_dense {Fd:+.10e}; k2w tol {2 * Ed + 2 * tl:.2e}; k2w plant predicted |dF| {abs(dF):.2e} (rel {abs(dF / Fd):.1e}, eps_lin {el:.1e})", flush=True)
            K.set_beta(b, path=True); F32 = 0.0; F64 = 0.0; E32 = 0.0; E64 = 0.0
            for c in C_:
                v0 = vrand(n, s_, c, 0).reshape(-1); f32, l32, _ = K.F(c, 32, v0=v0); f64, l64, _ = K.F(c, 64, v0=v0)
                F32 += mult[c] * f32; F64 += mult[c] * f64; E32 += mult[c] * Ek(l32, s_); E64 += mult[c] * Ek(l64, s_)
            pre[(n, s_)].update(F32=F32)
            chk(f"k2w n {n} W4 s {s_}: |F_Krylov - F_dense| <= 2 Sum E_k + 2 tail (abs)", abs(F32 - Fd) <= 2 * Ed + 2 * tl, f"|d| {abs(F32 - Fd):.2e} vs {2 * Ed + 2 * tl:.2e} (rel {abs(F32 - Fd) / abs(Fd):.1e})", fails)
            chk(f"k3w n {n} W4 s {s_}: |F64 - F32| <= E(64) + E(32) (abs)", abs(F64 - F32) <= E32 + E64, f"|d| {abs(F64 - F32):.2e} vs {E32 + E64:.2e}", fails)
            if s_ == 2.0:
                worst = 0.0
                for k in range(n):
                    v = vrand(n, s_, k, 0); bnd = k1bound(K, k, v, np.linalg.norm(K.Xv(k, v)))[0]; worst = max(worst, np.linalg.norm((Xs[k] - Xs[(n - k) % n]) @ v.reshape(-1)) / (2 * bnd))
                chk(f"k6w n {n} W4 s 2: dense |(X_k - X_(Ny-k)) v| <= 2 x k1' bound", worst <= 1.0, f"max / bound {worst:.2e}", fails)
            del Bb, Xs
        ok = [q for q in pre if q[0] == n and pre[q]["eps_lin"] <= 1e-2]
        if n == 24:
            okall = [q for q in pre if pre[q]["eps_lin"] <= 1e-2]; at = max(okall, key=lambda q: pre[q]["rel"]); nn, ss = at
            print(f"PRE k2w plant placed at (n, s) = {at}: predicted |dF| {abs(pre[at]['dF']):.2e}, ratio to k2w tol {abs(pre[at]['dF']) / pre[at]['tol2']:.1e}", flush=True)
            K2 = KT(nn, W); K2.set_beta(0.5 + 1j * ss, path=True); K2.tq_scale = 1 + 1e-6; Cn = sorted({cls(p, nn) for p in range(nn)}); mn = {c: sum(1 for p in range(nn) if cls(p, nn) == c) for c in Cn}
            Fp = sum(mn[c] * K2.F(c, 32, v0=vrand(nn, ss, c, 0).reshape(-1))[0] for c in Cn); dp = abs(Fp - pre[at]["Fd"]); r = dp / pre[at]["tol2"]
            chk(f"k2w plant Tq x (1 + 1e-6) at {at}: fires >= 1e2 x tol, within x2 of predicted {abs(pre[at]['dF']):.2e}", r >= 1e2 and 0.5 <= dp / abs(pre[at]["dF"]) <= 2, f"|d| {dp:.2e} (ratio {r:.1e}; / predicted {dp / abs(pre[at]['dF']):.2f})", fails)
print("FAILED: " + str(fails) if fails else "ALL CHECKS PASS", flush=True); sys.exit(1 if fails else 0)
