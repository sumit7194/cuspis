"""EXP-102 G2 / G3 on the outer C-line ladder cpts 12 / 24 / 48 (registration A5). Objects as exp102_run.py G2 / G3, verbatim except the cpts parameter.
  G2 -> exp081d_results/exp102/G2_A5.json      G3 -> exp081d_results/exp102/G3_A5.json (+ G3.json for exp102_g4.py, dk_A at cpts 24)   [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp081c_numerics as C, exp102_core as X
OUT = os.path.join(HERE, "exp081d_results", "exp102"); FAIL = []; LAD = (12, 24, 48)
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
def check(nm, ok, det=""):
    print(f"{nm:96s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
def dump(name, obj): json.dump(obj, open(os.path.join(OUT, name), "w"), indent=1, default=lambda o: complex(o).real if np.iscomplexobj(o) else float(o))
src = open(os.path.join(HERE, "exp102_run.py")).read(); exec(src[src.index("def band_dyadic"):src.index('if mode == "PLANTS"')])
mode = sys.argv[1]
if mode == "G2":
    res = {}
    for W in (2, 4):
        t = time.time(); T = X.PTorus(12, 12, W, dense=True); Ny = T.Ny; B1 = T.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
        G0 = np.array([sl.G0 for sl in T.sl], dtype=complex)
        t0 = C.t0_term(T, B1); Tsad = S3.saddle_term(T, B1).real; d = S3.coincident_dn(T); sig = np.linalg.solve(B1[0], 2 * d)
        Lam = (A * G0).sum(axis=0).sum(axis=1) / Ny; M = np.zeros_like(G0); T.conv_into(M, A, G0, 1.0 / Ny)
        term1 = sum(np.einsum("ij,ji->i", G0[k] @ M[k], G0[k]) for k in range(Ny)) / Ny; cA = (-4 * term1 + 2 * (B1[0] @ Lam)).real
        YA = 0.5 * Ny * float(np.real(np.sum(cA * sig))); lhs = 0.5 * (t0 + Tsad) - YA; kern = X.kernels_3d(12, 12)
        real = lambda F: np.fft.fft(F, axis=0) / Ny; Ar = real(A); Sren = 4 * M - 4 * Lam.real.mean() * np.eye(T.N)[None]
        print(f"G2 W{W}: t0 {t0!r}  T_sad {Tsad!r}  Y_A {YA!r}  lhs {lhs!r} ({time.time() - t:.0f} s)", flush=True); r = res[W] = dict(t0=t0, Tsad=Tsad, YA=YA, lhs=lhs)
        def Qs(s):
            Dpl = np.array([sl.G(0.5 + 1j * s) - sl.G0 for sl in T.sl]); Dmi = np.array([sl.G(0.5 - 1j * s) - sl.G0 for sl in T.sl]); return real(Dpl) * real(Dmi)
        for c in LAD:
            At, Sig0, tA = X.A_trace_adapt(T, kern, cpts=c); Gd = np.array([-(sl.A @ X.Kdot_adapt(sl, c)[0] @ sl.A.T) for sl in T.sl])
            Al = 0.5 * float(np.real(np.sum(Sren * Gd))); Qr, tQ = X.cline_adaptive(Qs, cpts=c); TB = Ny * float(np.real(np.sum(Ar * Qr))); rhs = At + TB
            e1 = abs(lhs - rhs) / abs(lhs); e2 = abs(Al - At) / abs(At); r[c] = dict(A_trace=At, A_local=Al, TermB=TB, rhs=rhs, e_identity=e1, e_A=e2, Kdot_smax=tA["s_max"], Q_smax=tQ["s_max"])
            print(f"   cpts {c:2d}: A_trace {At!r}  A_local {Al!r}  Term B {TB!r}  rhs {rhs!r}  e_identity {e1:.2e}  e_A {e2:.2e} (Kdot s_max {tA['s_max']}, Qdot s_max {tQ['s_max']})", flush=True)
            if c >= 24:
                check(f"G2 W{W} cpts {c}: A_trace + Term B == 1/2 (t0 + T_sad) - Y_A (1e-8 rel)", e1 <= 1e-8, f"e {e1:.1e}")
                check(f"G2 W{W} cpts {c}: A_local == A_trace (1e-8 rel)", e2 <= 1e-8, f"e {e2:.1e}")
        for k_ in ("A_trace", "TermB", "rhs"):
            print(f"   drift {k_}: 12->24 {r[24][k_] - r[12][k_]:+.3e}, 24->48 {r[48][k_] - r[24][k_]:+.3e}", flush=True)
        saved = [(sl, sl.K) for sl in set(T.sl)]
        for sl, K0 in saved: sl.K = (lambda a, K0=K0: K0(a) * (1 + 1e-5))
        Ap, _, _ = X.A_trace_adapt(T, kern, cpts=24)
        for sl, K0 in saved: sl.K = K0
        rp = abs((Ap + r[24]["TermB"]) - lhs) / abs(lhs) / 1e-8
        check(f"G2 W{W} plant (cpts 24): K x (1 + 1e-5) in EVERY sector moves the identity residual above 1e2 x tol", rp > 1e2, f"ratio {rp:.1e}")
    dump("G2_A5.json", dict(res=res, failed=FAIL)); print("FAILED:", FAIL or "none"); sys.exit(1 if FAIL else 0)
if mode == "G3":
    res = {}; nlist = [32, 64, 128, 256]
    for n in nlist:
        t = time.time(); kern = X.kernels_3d(n, n); res[n] = {}
        for c in LAD:
            row = {}
            for W in (2, 4): T = X.PTorus(n, n, W); row[W], _, row[f"t{W}"] = X.A_trace_adapt(T, kern, cpts=c)
            res[n][c] = dict(A2=row[2], A4=row[4], dk_A=-(row[2] - row[4]) / n / 0.25, smax=max(row["t2"]["s_max"], row["t4"]["s_max"]))
        print(f"G3 n {n}: dk_A cpts 12 {res[n][12]['dk_A']:+.12e}  24 {res[n][24]['dk_A']:+.12e}  48 {res[n][48]['dk_A']:+.12e}  (drift 24->48 {res[n][48]['dk_A'] - res[n][24]['dk_A']:+.2e}; {time.time() - t:.0f} s)", flush=True)
    bands = {c: band_dyadic({n: res[n][c]["dk_A"] for n in nlist}) for c in LAD}
    D = abs(res[256][24]["dk_A"] - res[128][24]["dk_A"]); dr = max(abs(res[n][48]["dk_A"] - res[n][24]["dk_A"]) for n in nlist); ok = dr <= 1e-3 * D and bands[48][0] == bands[24][0]
    for c in LAD: print(f"G3 band (cpts {c}; DESCRIPTIVE per A2.3): rel {bands[c][1]:.3e}, ratio {bands[c][2]:.3f} -> {bands[c][0]}", flush=True)
    print(f"G3 reading (cpts 24): {bands[24][0]}; ladder condition (max drift 24->48 {dr:.1e} <= 1e-3 x |Delta(128->256)| {1e-3 * D:.1e}, same class at 48): {'MET' if ok else 'NOT MET -> UNSETTLED'}", flush=True)
    band_plants(); dump("G3_A5.json", dict(res={str(n): v for n, v in res.items()}, bands={str(c): b for c, b in bands.items()}, ladder_ok=ok, failed=FAIL))
    dump("G3.json", dict(res={str(n): dict(dk_A=res[n][24]["dk_A"]) for n in nlist}, note="A5: cpts 24 values")); sys.exit(1 if FAIL else 0)
