"""EXP-102 G4-K.9 (B): deflated stochastic tail closure (registration in notes). tailB(K, k, s, m, p) -> F_m, the Hutchinson estimate of Tr(X22^2),
sigma, B3, |lambda_m|, matvecs. Mode B1: validation against dense n 16 / 24 W4 (kernel inputs, production inner), s 0.25 / 2 / 3, every class,
with the PRE-ratio refusal for the plant B1p.   [model: Opus 5.5]"""
import sys, os, time, numpy as np, scipy.sparse.linalg as sla
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "tools")); _a = sys.argv[1:]; sys.argv = [sys.argv[0], "NONE"]
exec(open(os.path.join(HERE, "exp102_g4_K1.py")).read())
from pregate import require
u_ = np.finfo(float).eps / 2
def tailB(K, k, s, m=32, p=64, L=None):
    L = L or K.L; N = L * L; cnt = [0]
    def mv(x): cnt[0] += 1; return K.Xv(k, x.reshape(L, L)).reshape(-1)
    op = sla.LinearOperator((N, N), matvec=mv, dtype=complex)
    lam, V = sla.eigs(op, k=m, which='LM', ncv=min(N - 1, 2 * m + 1), tol=0, maxiter=100000, v0=vrand(L, s, k, 0).reshape(-1))
    o = np.argsort(-np.abs(lam)); lam = lam[o]; V = V[:, o]; Q, _ = np.linalg.qr(V)
    P = lambda x: x - Q @ (Q.conj().T @ x)
    Fm = float(np.sum(np.log(np.abs(1 + lam)) - lam.real)); cs = []; fr = []
    for i in range(p):                                                                  # G4-K.9 pre-run amendment: cubic order
        z = np.random.default_rng([L, int(round(s * 1000)), k, i, 7]).choice([-1.0, 1.0], N).astype(complex)
        w = P(mv(P(z))); y = P(mv(P(w))); y3 = P(mv(P(y)))
        cs.append(-0.5 * complex(z @ y).real + complex(z @ y3).real / 3); fr.append(float(np.vdot(w, w).real))
    cs = np.array(cs); corr = float(cs.mean()); sig = float(np.std(cs, ddof=1) / np.sqrt(p)); lm = float(np.min(np.abs(lam)))
    B3 = lm ** 2 / (4 * (1 - lm)) * float(np.mean(fr)) if lm < 1 else float("inf")                     # = B4 of the amendment
    return dict(Fm=Fm, corr=corr, sig=sig, B3=B3, lam_m=lm, Etail=3 * sig + B3, mv=cnt[0], lam=lam, nx=float(np.max(np.abs(lam))))
if _a and _a[0] == "B1":
    def dense_kernel_inputs(n, W):                                                       # as exp102_g4k_ctrl4b.py KW4
        Td = X.PTorus(n, n, W, dense=True); Tf = X.PTorus(n, n, W); g = X.kernels_3d(n, n)[0]
        for p_ in range(n // 2 + 1):
            sl = Td.sl[p_]; G0 = np.array([[g[p_][(i // n - j // n) % n, (i % n - j % n) % n] for j in range(n * n)] for i in range(n * n)])
            sites = [s_ for lu in sl.links for s_ in lu]; sl.G0 = G0; sl.A = G0[:, sites]; sl.M = G0[np.ix_(sites, sites)]; sl.s, sl.Rp, sl.Rm = Tf.sl[p_].s, Tf.sl[p_].Rp, Tf.sl[p_].Rm
        return Td
    fails = []; rows = []
    for n in (16, 24):
        Td = dense_kernel_inputs(n, 4); B1d = Td.B1(); K = KT(n, 4)
        for s_ in (0.25, 2.0, 3.0):
            b = 0.5 + 1j * s_; Bb = Td.inner(1.0, b) if s_ < 1.5 else X.inner_path(Td, 1.0, b, 0.125, 10); K.set_beta(b, path=True)
            for c in sorted({cls(q, n) for q in range(n)}):
                Xk = np.linalg.inv(B1d[c]) @ (Bb[c] - B1d[c]); lam = np.linalg.eigvals(Xk); lam = lam[np.argsort(-np.abs(lam))]; nx = np.linalg.norm(Xk, 2)
                T = float(np.sum(np.log(np.abs(1 + lam[32:])) - lam[32:].real)); fl = float(np.sum(u_ * nx / np.abs(1 + lam[32:]))); Fk = float(np.sum(np.log(np.abs(1 + lam)) - lam.real))
                t = time.time(); r = tailB(K, c, s_, 32, 64, n)
                if r["lam_m"] >= 0.5: print(f"REFUSE node n {n} s {s_} k {c}: |lambda_m| {r['lam_m']:.2f} >= 0.5", flush=True); fails.append(f"refuse n{n} s{s_} k{c}"); continue
                rows.append(dict(n=n, s=s_, k=c, T=T, Fk=Fk, corr=r["corr"], Etail=r["Etail"], fl=fl, sig=r["sig"], B3=r["B3"], mv=r["mv"], lam_m=r["lam_m"], sec=time.time() - t))
            del Bb
    pr = max(abs(x["corr"]) / (x["Etail"] + 2 * x["fl"]) for x in rows); at = max(rows, key=lambda x: abs(x["corr"]) / (x["Etail"] + 2 * x["fl"]))   # plant: drop the closure's 1/2 factor -> approx 2 x corr
    print(f"PRE B1p: predicted ratio (max over sectors) {pr:.1e} at n {at['n']} s {at['s']} k {at['k']}", flush=True); require("B1p plant (drop the 1/2)", pr, 10.0)
    for x in rows:
        d = abs(x["T"] - x["corr"]); ok = d <= x["Etail"] + 2 * x["fl"]
        print(f"B1 n {x['n']} W4 s {x['s']} k {x['k']:2d}: tail T {x['T']:+.4e}  closure {x['corr']:+.4e}  |d| {d:.1e} <= {x['Etail'] + 2 * x['fl']:.1e} (3sig {3 * x['sig']:.1e}, B4 {x['B3']:.1e}, floor {x['fl']:.1e}; E_tail/|F_k| {x['Etail'] / abs(x['Fk']):.1e}; |lam_m| {x['lam_m']:.1e}; mv {x['mv']}; {x['sec']:.1f} s) {'PASS' if ok else 'FAIL'}", flush=True)
        if not ok: fails.append(f"B1 n{x['n']} s{x['s']} k{x['k']}")
    dp = abs(at["T"] - 2 * at["corr"]); okp = dp > at["Etail"] + 2 * at["fl"]
    print(f"B1p plant at n {at['n']} s {at['s']} k {at['k']}: |T - 2 closure| {dp:.1e} vs bound {at['Etail'] + 2 * at['fl']:.1e} -> {'FIRES (PASS)' if okp else 'DOES NOT FIRE (FAIL)'}", flush=True)
    if not okp: fails.append("B1p")
    gain = [abs(x["T"]) / max(abs(x["T"] - x["corr"]), 1e-300) for x in rows]
    print(f"descriptive: closure reduces |tail| by median x{np.median(gain):.1e} (min x{min(gain):.1e}); matvecs per sector {min(x['mv'] for x in rows)}-{max(x['mv'] for x in rows)}", flush=True)
    print("FAILED: " + str(fails) if fails else "ALL B1 CHECKS PASS", flush=True); sys.exit(1 if fails else 0)
