"""EXP-100 Neon line-2 check (registration notes/EXP-100L2_registration.md). Neon's claim (outside read, round 2; UNVERIFIED):
    1/2 (t0 + T_sad) - Y_A = 2 Sum_{X,Y in 3D} B1^-1(X,Y) G1(X,Y) [D(X,Y) - d(X)],   D(X,Y) = d_n G_n(X,Y)|_1 (same sheet),
Given line 1 (= the repo's identity KA, X_Lam = -2 Sum_3D B1^-1 G1 d), line 2 is equivalent to
    t0 == T0' := 4 Sum_{X,Y in 3D} B1^-1(X,Y) G1(X,Y) D(X,Y) = 4 Ny Sum_{x,x' in slice} Sum_{dy} A(x,x',dy) G(x,x',dy) D(x,x',dy).
D is coincident_dn_c with FULL residue matrices (same poles, same kernel _kdn, same s_cut); real-space dy arrays by inverse DFT of
the y-sectors, f(dy) = (1/Ny) Sum_p f_p e^{2 pi i p dy/Ny}. Production install (refine "auto", low-rank as the routes). t0 = the
route's stored t0 (inner_beta0, dn) from the EXP-100 / 081d checkpoint.
Controls: KA-d (diag D(dy=0) == coincident_dn_c d), KA-Lambda (real-space Sum A o G == pieces' Lambda), plant (D_p x 1.01 on slice p = 0 moves T0'
by its prediction).  Usage: exp100_line2.py GEO, GEO in {A2, B0W2, B0W4} -> exp081d_results/exp100L2/L_{GEO}.json  [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
D_ = os.path.join(HERE, "exp081d_results"); OUT = os.path.join(D_, "exp100L2"); os.makedirs(OUT, exist_ok=True)
import sigma3d as S3, exp081c_numerics as C
PASS_TOL, FAIL_TOL = 1e-9, 1e-6                                     # registered (section 3)
GEOS = {"A2": (2, dict(gL=5, gR=5, hT=4, Ny=16), "sigma_W2_P4_box4_c2_cp12_sc3.0_dd0_ckpt.json"),
        "B0W2": (2, dict(gL=8, gR=8, hT=4, Ny=16), "sigma_W2_P4_box4_c2_cp12_sc3.0_dd0_gL8_gR8_hT4_Ny16_ckpt.json"),
        "B0W4": (4, dict(gL=8, gR=8, hT=4, Ny=16), "sigma_W4_P4_box4_c2_cp12_sc3.0_dd0_gL8_gR8_hT4_Ny16_ckpt.json")}
FAIL = []; T0 = time.time()
def check(nm, ok, det=""):
    print(f"{nm:84s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
GEO = sys.argv[1]; W, g, ckn = GEOS[GEO]; f = os.path.join(OUT, f"L_{GEO}.json")
if os.path.exists(f): print(f"REFUSE: {f} exists"); sys.exit(2)
Lx, Lt, Ny = g["gL"] + W + g["gR"], 2 * g["hT"], g["Ny"]
S = S3.Strip3D(Lx, Lt, Ny, list(range(g["gL"], g["gL"] + W)), g["hT"] - 1, s_cut=3.0); C.install(S, refine="auto", lowrank=True, rank_drop=0)
N = S.N; st = json.load(open(os.path.join(D_, ckn))); t0 = st["t0"]
Dp = np.zeros((Ny, N, N), dtype=complex)                            # D_p: full-matrix version of coincident_dn_c, per slice p
for p, sp in enumerate(S.sl):
    for j, sj in enumerate(sp.s):
        if sj > S.s_cut: continue
        for R, a0, up in ((sp.Rp[j], 1j * sj, True), (sp.Rm[j], -1j * sj, False)):
            Dp[p] += (2j * np.pi) * sp.Rfull(R) * S3._kdn(a0, up)
d = C.coincident_dn_c(S); B1 = S.B1()
G0 = np.array([sl.G0 for sl in S.sl], dtype=complex); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
def real(Fp): return np.fft.fft(Fp, axis=0) / Ny                   # f(dy) = (1/Ny) Sum_p f_p e^{-2 pi i p dy/Ny} (even in p: sign immaterial)
Ar, Gr, Dr = real(A), real(G0), real(Dp)
dD = np.abs(np.diag(Dr[0]) - d).max() / np.abs(d).max()
check(f"{GEO} KA-d: diag D(dy=0) == coincident_dn_c d (1e-12 rel)", dD <= 1e-12, f"{dD:.1e}")
Lam_pieces = (A * G0).sum(axis=0).sum(axis=1) / Ny; Lam_real = (Ar * Gr).sum(axis=0).sum(axis=1)
dL = np.abs(Lam_real - Lam_pieces).max() / np.abs(Lam_pieces).max()
check(f"{GEO} KA-Lambda: real-space Sum_{{x',dy}} A o G == pieces' Lambda (1e-12 rel)", dL <= 1e-12, f"{dL:.1e}")
XLam = -2 * Ny * float(np.real(np.sum(Lam_pieces * d)))
L1 = None   # (a real-space line-1 'positive control' was dropped before registration: it cannot fail independently of KA-Lambda)
T0p = 4 * Ny * float(np.real(np.sum(Ar * Gr * Dr)))
Dq = Dp.copy(); Dq[0] *= 1.01; T0q = 4 * Ny * float(np.real(np.sum(Ar * Gr * real(Dq)))); pred = T0p + 0.01 * 4 * Ny * float(np.real(np.sum(Ar * Gr * real(np.where(np.arange(Ny)[:, None, None] == 0, Dp, 0)))))
check(f"{GEO} plant: D_0 x 1.01 moves T0' to its prediction (1e-10 rel) and moves it", abs(T0q - pred) <= 1e-10 * abs(T0p) and T0q != T0p, f"{T0q - pred:+.1e}")
rel = abs(T0p - t0) / abs(t0)
band = "PASS" if rel <= PASS_TOL else ("FAIL" if rel > FAIL_TOL else "INCONCLUSIVE (numerics)")
print(f"{GEO}: stored t0 {t0!r}; T0' = 4 Sum_3D B1^-1 o G1 o D = {T0p!r}; |T0' - t0|/|t0| = {rel:.3e}; T0'/t0 = {T0p / t0:.6f}", flush=True)
print(f"{GEO} LINE 2 (registered): {band}" + ("" if not FAIL else "  -- BUT A CONTROL FAILED: reading void"), flush=True)
rec = dict(GEO=GEO, W=W, geometry=g, t0=t0, T0prime=T0p, rel=rel, ratio=T0p / t0, band=band, XLam=XLam, L1=L1, failed=FAIL, sec=time.time() - T0)
tmp = f + ".tmp"; json.dump(rec, open(tmp, "w")); os.replace(tmp, f); sys.exit(1 if FAIL else 0)
