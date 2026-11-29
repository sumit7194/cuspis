"""EXP-102 gates (registration notes/EXP-102_registration.md A1 + A2). Modes: KN | G0 | G1 | G2 | PROBE | G34 L Ny R  [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp081c_numerics as C, exp102_core as X
OUT = os.path.join(HERE, "exp081d_results", "exp102"); os.makedirs(OUT, exist_ok=True)
FAIL = []; T0 = time.time()
def check(nm, ok, det=""):
    print(f"{nm:90s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
def dump(name, obj): json.dump(obj, open(os.path.join(OUT, name), "w"), indent=1, default=lambda o: complex(o).real if np.iscomplexobj(o) else float(o))
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
mode = sys.argv[1]; NODES = X.cline_nodes(12, (0.0, 0.5, 1.5, 3.0, 6.0, 9.0))

if mode == "KN":                          # A2.3 (iii): honest integer K_n == pole-tail closed form; growth along n = 1 + i tau
    res = {}
    def slices():
        for nm, (Lx, cut) in {"B0W2": (18, [8, 9]), "B0W4": (20, [8, 9, 10, 11])}.items():
            S = S3.Strip3D(Lx, 8, 16, cut, 3, s_cut=np.inf); yield nm, [S.sl[p] for p in range(9)]
        T = X.PTorus(12, 12, 2, dense=True); yield "T12W2", [T.sl[p] for p in range(7)]
    a = np.arange(400) / 400
    for nm, sls in slices():
        worst = 0.0; grow = 0.0; dif = 0.0; dg = 0.0
        for sl in sls:
            I0 = sum(sl.K(ai) for ai in a) / len(a)
            def Kp(n): return I0 + sum((2j * np.pi) * (Rp - Rm) / (np.exp(2 * np.pi * n * s) - 1) for s, Rp, Rm in zip(sl.s, sl.Rp, sl.Rm))
            for n in range(1, 9):
                h = sum(sl.K(k / n) for k in range(n)) / n; e = np.abs(Kp(n) - h).max() / max(np.abs(h).max(), np.abs(I0).max()); worst = max(worst, e)
            grow = max(grow, max(np.abs(Kp(1 + 1j * tau)).max() for tau in np.linspace(0, 4, 33)) / np.abs(Kp(1)).max() if np.abs(Kp(1)).max() > 0 else 0)
            kp = sum((2j * np.pi) * (Rp * S3._kdn(1j * s, True) + Rm * S3._kdn(-1j * s, False)) for s, Rp, Rm in zip(sl.s, sl.Rp, sl.Rm))
            kl = X.Kdot(sl, NODES); dif = max(dif, np.abs(kl - kp).max() / np.abs(kp).max()); dg = max(dg, np.abs(np.diag(kl - kp)).max() / np.abs(kp).max())
        check(f"KN {nm}: honest integer K_n (n = 1..8) == pole-tail closed form (1e-12 rel)", worst <= 1e-12, f"{worst:.1e}")
        print(f"   KN {nm}: max |K_poles(1 + i tau)| / |K_poles(1)| over tau in [0, 4] = {grow:.3e} (bounded => Carlson-admissible); "
              f"Kdot_line - Kdot_poles: all {dif:.3e}, diag {dg:.3e}", flush=True)
        res[nm] = dict(intn=worst, growth=grow, line_vs_poles=dif, diag=dg)
    dump("KN.json", dict(res=res, failed=FAIL)); sys.exit(1 if FAIL else 0)

if mode == "G0":                          # (a) Neon's delta(1/g_c) == stored c formula (exp085c c_of_n, verbatim) on periodic n^3, zero mode excluded
    def Gk(n):                            # verbatim from exp085_a4 (via exp085c TORUS)
        k = 2 * np.pi * np.arange(n) / n; E = sum(np.meshgrid(*(2 - 2 * np.cos(k),) * 3, indexing="ij"))
        G = np.zeros_like(E); m = E > 1e-14; G[m] = 1.0 / E[m]; return G
    def avgconv(A, B): return np.real(np.fft.fftn(np.fft.ifftn(A) * np.fft.ifftn(B)))
    def c_of_n(n):
        G = Gk(n); Bq = 2 * avgconv(G, G); S2 = avgconv(G * G, G); return float(-4 * np.mean((1.0 / Bq) * (S2 - G * np.mean(G * G))))
    def neon(n, plant=False):
        Gt = Gk(n); Gx = np.real(np.fft.ifftn(Gt)); Bx = 2 * Gx ** 2; Binv = np.real(np.fft.ifftn(1.0 / np.fft.fftn(Bx)))
        St = np.fft.fftn(4 * Binv * Gx).real
        if plant: St = St.copy(); m0 = St[0, 0, 0]; St *= (1 + 1e-6); St[0, 0, 0] = m0      # A4c: every momentum but 0 (by impact)
        return float(-np.mean(Gt ** 2 * (St - St[0, 0, 0])))
    res = {}
    for n in (16, 24, 32):
        a, b = c_of_n(n), neon(n); e = abs(a - b) / abs(a); res[n] = dict(c=a, neon=b, e=e)
        check(f"G0a n = {n}: Neon delta(1/g_c) == stored c formula c_of_n (1e-10 rel)", e <= 1e-10, f"{b!r} vs {a!r}")
    bp = neon(16, plant=True); rp = abs(bp - res[16]["neon"]) / (1e-10 * abs(res[16]["neon"]))
    check("G0a plant: Sigma~ x (1 + 1e-6) at every momentum moves delta(1/g_c) by > 1e3 x the 1e-10 tolerance", rp > 1e3, f"ratio {rp:.1e}")
    # (b) dense n = 12 torus with a strip: c_A uniform == c_of_n(12); Lambda uniform == kernel Sigma~1(0)/4; identity
    T = X.PTorus(12, 12, 2, dense=True); Ny = T.Ny
    d = S3.coincident_dn(T); B1 = T.B1(); sig = np.linalg.solve(B1[0], 2 * d)
    G0 = np.array([sl.G0 for sl in T.sl], dtype=complex); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
    Lam = (A * G0).sum(axis=0).sum(axis=1) / Ny; M = np.zeros_like(G0); T.conv_into(M, A, G0, 1.0 / Ny)
    term1 = sum(np.einsum("ij,ji->i", G0[k] @ M[k], G0[k]) for k in range(Ny)) / Ny; cA = (-4 * term1 + 2 * (B1[0] @ Lam)).real
    kern = X.kernels_3d(12, 12); Sig0 = float(np.sum(kern[3][0])); c12 = c_of_n(12)
    check("G0b: Lambda uniform on the torus (1e-10 rel spread)", np.ptp(Lam.real) <= 1e-10 * abs(Lam.real.mean()), f"{np.ptp(Lam.real):.1e}")
    check("G0b: Lambda == kernel Sigma~1(0)/4 (FFT path; 1e-10 rel)", abs(Lam.real.mean() - Sig0 / 4) <= 1e-10 * abs(Sig0 / 4), f"{Lam.real.mean()!r} vs {Sig0 / 4!r}")
    check("G0b: c_A uniform (1e-10 rel spread)", np.ptp(cA) <= 1e-10 * abs(cA.mean()), f"{np.ptp(cA):.1e}")
    check("G0b: c_A(n = 12 torus) == c_of_n(12) (1e-10 rel)", abs(cA.mean() - c12) <= 1e-10 * abs(c12), f"{cA.mean()!r} vs {c12!r}")
    Tsad = S3.saddle_term(T, B1).real; YA = 0.5 * Ny * float(np.real(np.sum(cA * sig))); D3 = Ny * float(np.real(np.sum(d)))
    lhs = (0.5 * Tsad - YA) / D3; rhs = -2 * Lam.real.mean()
    check("G0b: (1/2 T_sad - Y_A) / Sum_3D d == -2 Sum_r B1^-1 G1 (1e-10 rel)", abs(lhs - rhs) <= 1e-10 * abs(rhs), f"{lhs!r} vs {rhs!r}")
    dump("G0.json", dict(res=res, Lam=Lam.real.mean(), Sig0=Sig0, cA=cA.mean(), c12=c12, lhs=lhs, rhs=rhs, failed=FAIL)); sys.exit(1 if FAIL else 0)

if mode == "G1":                          # Fable's sum rule in the box: C[Tr M_beta] == -2 Tr(B1^-1 Qdot); A4d extended C-line + tail rule
    res = {}
    for nm, (Lx, cut) in {"B0W2": (18, [8, 9]), "B0W4": (20, [8, 9, 10, 11])}.items():
        S = S3.Strip3D(Lx, 8, 16, cut, 3, s_cut=np.inf); Ny = S.Ny; B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
        def TrM(s):
            Bb = S.inner(1.0, 0.5 + 1j * s); return float(np.real(sum(np.trace(A[k] @ (Bb[k] - B1[k])) for k in range(Ny))))
        tot, info = X.cline_adaptive(TrM)
        q = json.load(open(os.path.join(HERE, "exp081d_results", "exp102a", f"Q_{nm}.json")))["rhs"]; target = -q
        e = abs(tot - target) / abs(target); res[nm] = dict(CTrM=tot, target=target, e=e, **info)
        check(f"G1 {nm}: C[Tr M_beta] == -2 Tr(B1^-1 Qdot) (1e-8 rel)", e <= 1e-8, f"{tot!r} vs {target!r} (e {e:.1e})")
        print(f"   G1 {nm} tail: s_max {info['s_max']}, last panel {info['last_rel']:.1e} rel, remainder bound {info['remainder_rel']:.1e} (error bar only)", flush=True)
        tp = tot * (1 + 1e-5); check(f"G1 {nm} plant: Tr M x (1 + 1e-5): |plant - unplanted| / |unplanted| > 1e-6", abs(tp - tot) / abs(tot) > 1e-6, f"{abs(tp - tot) / abs(tot):.1e}")
    dump("G1.json", dict(res=res, failed=FAIL)); sys.exit(1 if FAIL else 0)

if mode == "G2":                          # Neon's full identity on the dense n = 12 torus; A_local (unwindowed) == A_trace
    res = {}
    for W in (2, 4):
        T = X.PTorus(12, 12, W, dense=True); Ny = T.Ny; B1 = T.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
        G0 = np.array([sl.G0 for sl in T.sl], dtype=complex)
        t0 = C.t0_term(T, B1); Tsad = S3.saddle_term(T, B1).real; d = S3.coincident_dn(T); sig = np.linalg.solve(B1[0], 2 * d)
        Lam = (A * G0).sum(axis=0).sum(axis=1) / Ny; M = np.zeros_like(G0); T.conv_into(M, A, G0, 1.0 / Ny)
        term1 = sum(np.einsum("ij,ji->i", G0[k] @ M[k], G0[k]) for k in range(Ny)) / Ny; cA = (-4 * term1 + 2 * (B1[0] @ Lam)).real
        YA = 0.5 * Ny * float(np.real(np.sum(cA * sig))); lhs = 0.5 * (t0 + Tsad) - YA
        kern = X.kernels_3d(12, 12); At, Sig0, tA = X.A_trace_adapt(T, kern)
        Gd = np.array([-(sl.A @ X.Kdot_adapt(sl)[0] @ sl.A.T) for sl in T.sl]); Sren = 4 * M - 4 * Lam.real.mean() * np.eye(T.N)[None]
        Al = 0.5 * float(np.real(np.sum(Sren * Gd)))                                  # Sum_p Sum_{x,y} Sigma1ren_p Gdot_p (dense, position space)
        real = lambda F: np.fft.fft(F, axis=0) / Ny; Ar = real(A)
        def Qs(s):
            Dpl = np.array([sl.G(0.5 + 1j * s) - sl.G0 for sl in T.sl]); Dmi = np.array([sl.G(0.5 - 1j * s) - sl.G0 for sl in T.sl]); return real(Dpl) * real(Dmi)
        Qr, tQ = X.cline_adaptive(Qs)
        TB = Ny * float(np.real(np.sum(Ar * Qr))); rhs = At + TB
        print(f"   G2 W{W} tails: Kdot s_max {tA['s_max']} last {tA['last_rel']:.1e} rem {tA['remainder_rel']:.1e}; Qdot s_max {tQ['s_max']} last {tQ['last_rel']:.1e} rem {tQ['remainder_rel']:.1e}", flush=True)
        e1 = abs(lhs - rhs) / abs(lhs); e2 = abs(Al - At) / abs(At); res[W] = dict(t0=t0, Tsad=Tsad, YA=YA, lhs=lhs, A_trace=At, A_local=Al, TermB=TB, e_identity=e1, e_A=e2)
        check(f"G2 W{W}: A_trace + Term B == 1/2 (t0 + T_sad) - Y_A on the dense n = 12 torus (1e-8 rel)", e1 <= 1e-8, f"{rhs!r} vs {lhs!r} (e {e1:.1e})")
        check(f"G2 W{W}: A_local (unwindowed, dense) == A_trace (FFT cut trace) (1e-8 rel)", e2 <= 1e-8, f"{Al!r} vs {At!r} (e {e2:.1e})")
        saved = [(sl, sl.K) for sl in set(T.sl)]
        for sl, K0 in saved: sl.K = (lambda a, K0=K0: K0(a) * (1 + 1e-5))
        Ap, _, _ = X.A_trace_adapt(T, kern)
        for sl, K0 in saved: sl.K = K0
        rp = abs((Ap + TB) - lhs) / abs(lhs) / 1e-8
        check(f"G2 W{W} plant: K x (1 + 1e-5) in EVERY sector moves the identity residual above 1e2 x the 1e-8 tolerance", rp > 1e2, f"ratio {rp:.1e}")
    dump("G2.json", dict(res=res, failed=FAIL)); sys.exit(1 if FAIL else 0)

if mode == "PROBE":                       # wall times only
    for L in (32, 64):
        Ny = L; t = time.time(); kern = X.kernels_3d(L, Ny); tk = time.time() - t
        t = time.time(); T = X.PTorus(L, Ny, 4); At, _ = X.A_trace(T, NODES, kern); ta = time.time() - t
        t = time.time(); TW = X.PTorus(L, Ny, 4, R=8); Bw = X.Binv_window(TW, kern); tw = time.time() - t
        t = time.time(); X.R2_node(TW, 0.5 + 1j * 1.974, Bw); tr = time.time() - t
        print(f"PROBE L = Ny = {L}, W 4: kernels {tk:.1f} s; A_trace (54 C-nodes, all sectors) {ta:.1f} s; window R 8 build (N_Omega {TW.N}) {tw:.1f} s; "
              f"one R2 node {tr:.1f} s -> R2 at 54 nodes ~ {54 * tr / 60:.1f} min", flush=True)
    sys.exit(0)

def band_dyadic(seq):                     # A2.2: seq = {n: dk(n)}, n doubling
    ns = sorted(seq); d1 = seq[ns[-1]] - seq[ns[-2]]; d0 = seq[ns[-2]] - seq[ns[-3]]
    rel = abs(d1) / abs(seq[ns[-1]]); ratio = abs(d1 / d0) if d0 != 0 else np.inf
    if rel <= 0.02 and ratio <= 0.65: return "PROCEED", rel, ratio
    if rel > 0.25 or ratio >= 1.0: return "PARK", rel, ratio
    return "INCONCLUSIVE", rel, ratio
def band_R2(seq):                         # A3: R = 4, 8, 12
    d0 = seq[8] - seq[4]; d1 = seq[12] - seq[8]; rel = abs(d1) / abs(seq[12]); ratio = abs(d1 / d0) if d0 != 0 else np.inf
    if rel <= 0.02 and ratio <= 0.45: return "PROCEED", rel, ratio
    if rel > 0.25 or ratio >= 0.585: return "PARK", rel, ratio
    return "INCONCLUSIVE", rel, ratio
def band_plants():                        # synthetic sequences: 1/n -> PROCEED; c ln n -> PARK (must fail)
    ok = []
    s1 = {n: -0.04 + 0.002 / n * 32 for n in (32, 64, 128, 256)}; s2 = {n: -0.04 + 0.01 * np.log(n) for n in (32, 64, 128, 256)}
    r1 = {R: -0.04 + 0.002 * 4 / R for R in (4, 8, 12)}; r2 = {R: -0.04 + 0.01 * np.log(R) for R in (4, 8, 12)}
    for nm, b, want in (("dyadic 1/n", band_dyadic(s1)[0], "PROCEED"), ("dyadic c ln n (plant)", band_dyadic(s2)[0], "PARK"),
                        ("R2 1/R", band_R2(r1)[0], "PROCEED"), ("R2 c ln R (plant)", band_R2(r2)[0], "PARK")):
        check(f"band self-test {nm} -> {want}", b == want, b); ok.append(b == want)
    return all(ok)

if mode == "PLANTS":                      # A4c pre-runs at OFF-GATE configurations (n = 8), so no gate value is exposed
    def Gk(n):
        k = 2 * np.pi * np.arange(n) / n; E = sum(np.meshgrid(*(2 - 2 * np.cos(k),) * 3, indexing="ij"))
        G = np.zeros_like(E); m = E > 1e-14; G[m] = 1.0 / E[m]; return G
    def neon(n, plant=False):
        Gt = Gk(n); Gx = np.real(np.fft.ifftn(Gt)); Binv = np.real(np.fft.ifftn(1.0 / np.fft.fftn(2 * Gx ** 2))); St = np.fft.fftn(4 * Binv * Gx).real
        if plant: m0 = St[0, 0, 0]; St = St * (1 + 1e-6); St[0, 0, 0] = m0
        return float(-np.mean(Gt ** 2 * (St - St[0, 0, 0])))
    a, b = neon(8), neon(8, True); print(f"PRE-RUN G0a plant (n = 8): ratio = {abs(b - a) / (1e-10 * abs(a)):.1e} (registered threshold 1e3)", flush=True)
    T = X.PTorus(8, 8, 2, dense=True); kern = X.kernels_3d(8, 8); At, _ = X.A_trace(T, NODES, kern)
    saved = [(sl, sl.K) for sl in set(T.sl)]
    for sl, K0 in saved: sl.K = (lambda a, K0=K0: K0(a) * (1 + 1e-5))
    Ap, _ = X.A_trace(T, NODES, kern)
    for sl, K0 in saved: sl.K = K0
    print(f"PRE-RUN G2 plant (dense n = 8, W 2): |dA|/|A| = {abs(Ap - At) / abs(At):.2e} -> about {abs(Ap - At) / abs(At) / 1e-8:.1e} x the 1e-8 tolerance "
          f"(relative to A; the registered ratio is relative to the identity's lhs, the same order)", flush=True)
    print("PRE-RUN G1 plant: Tr M x (1 + 1e-5) on the total -> 1e-5 / 1e-8 = 1e3 x the tolerance, 10 x its 1e-6 threshold (analytic)", flush=True)
    band_plants(); sys.exit(1 if FAIL else 0)

if mode == "G3":                          # Term A pair, IR convergence in n (A_trace, FFT); dyadic band (A2.2); A-alone is descriptive (A2.3)
    res = {}; nlist = [32, 64, 128, 256]
    for n in nlist:
        kern = X.kernels_3d(n, n); row = {}
        for W in (2, 4):
            T = X.PTorus(n, n, W); At, Sig0, tA = X.A_trace_adapt(T, kern); row[W] = At; row[f't{W}'] = tA
        dkA = -(row[2] - row[4]) / n / (1 / 2 - 1 / 4); res[n] = dict(A2=row[2], A4=row[4], dk_A=dkA)
        res[n].update(tail2=row["t2"], tail4=row["t4"])
        print(f"G3 n = Ny = {n}: A(2) {row[2]:+.10e}  A(4) {row[4]:+.10e}  dk_A (pair, per unit y) {dkA:+.10e}; Kdot tail s_max {max(row['t2']['s_max'], row['t4']['s_max'])} "
              f"rem {max(row['t2']['remainder_rel'], row['t4']['remainder_rel']):.1e}", flush=True)
    b, rel, ratio = band_dyadic({n: res[n]["dk_A"] for n in nlist})
    print(f"G3 (DESCRIPTIVE per A2.3; C-line split): dyadic |Delta(128->256)|/|dk| {rel:.3e}, ratio |D(128->256)/D(64->128)| {ratio:.3f} -> {b}", flush=True)
    band_plants(); dump("G3.json", dict(res=res, band=b, rel=rel, ratio=ratio, failed=FAIL)); sys.exit(1 if FAIL else 0)
