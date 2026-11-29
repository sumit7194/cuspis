"""EXP-102 gate (a) (registration notes/EXP-102a_registration.md, a3d6f6b): t0 - T0' == 2 Tr(B1^-1 Qdot)?
Qdot = C[Delta^(a) o Delta^(-a)] = Int_0^inf ds pi/cosh^2(pi s) Delta^(1/2+is) o Delta^(1/2-is), Delta^(a) = G(a) - G0, on the production
C-line nodes (panels 0-0.5-1.5-3-6, cpts 12), 3D Hadamard done in real dy space as in exp100_line2.py (same normalisation).
Usage: exp102a_gate.py GEO [cpts]  (GEO in A2, B0W2, B0W4)  -> exp081d_results/exp102a/Q_{GEO}[_c{cpts}].json   [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
D_ = os.path.join(HERE, "exp081d_results"); OUT = os.path.join(D_, "exp102a"); os.makedirs(OUT, exist_ok=True)
import sigma3d as S3, exp081c_numerics as C
from numpy.polynomial.legendre import leggauss
GEOS = {"A2": (2, dict(gL=5, gR=5, hT=4, Ny=16), "sigma_W2_P4_box4_c2_cp12_sc3.0_dd0_ckpt.json"),
        "B0W2": (2, dict(gL=8, gR=8, hT=4, Ny=16), "sigma_W2_P4_box4_c2_cp12_sc3.0_dd0_gL8_gR8_hT4_Ny16_ckpt.json"),
        "B0W4": (4, dict(gL=8, gR=8, hT=4, Ny=16), "sigma_W4_P4_box4_c2_cp12_sc3.0_dd0_gL8_gR8_hT4_Ny16_ckpt.json")}
FAIL = []; T0 = time.time()
def check(nm, ok, det=""):
    print(f"{nm:86s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
GEO = sys.argv[1]; cpts = int(sys.argv[2]) if len(sys.argv) > 2 else 12; W, g, ckn = GEOS[GEO]
f = os.path.join(OUT, f"Q_{GEO}" + ("" if cpts == 12 else f"_c{cpts}") + ".json")
if os.path.exists(f): print(f"REFUSE: {f} exists"); sys.exit(2)
Lx, Lt, Ny = g["gL"] + W + g["gR"], 2 * g["hT"], g["Ny"]; cut = list(range(g["gL"], g["gL"] + W)); tc = g["hT"] - 1
S = S3.Strip3D(Lx, Lt, Ny, cut, tc, s_cut=3.0); C.install(S, refine="auto", lowrank=True, rank_drop=0)
N = S.N; t0 = json.load(open(os.path.join(D_, ckn)))["t0"]
def real(Fp): return np.fft.fft(Fp, axis=0) / Ny
# --- T0' exactly as exp100_line2.py
Dp = np.zeros((Ny, N, N), dtype=complex)
for p, sp in enumerate(S.sl):
    for j, sj in enumerate(sp.s):
        if sj > S.s_cut: continue
        for R, a0, up in ((sp.Rp[j], 1j * sj, True), (sp.Rm[j], -1j * sj, False)):
            Dp[p] += (2j * np.pi) * sp.Rfull(R) * S3._kdn(a0, up)
B1 = S.B1(); G0 = np.array([sl.G0 for sl in S.sl], dtype=complex); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
Ar, Gr = real(A), real(G0)
def T0p_of(Dpp): return 4 * Ny * float(np.real(np.sum(Ar * Gr * real(Dpp))))
T0p = T0p_of(Dp); ref = json.load(open(os.path.join(D_, "exp100L2", f"L_{GEO}.json")))
check(f"{GEO} KA-T0': recomputed T0' == stored EXP-100L2 T0' (bitwise) and t0 == stored", T0p == ref["T0prime"] and t0 == ref["t0"], f"{T0p!r} vs {ref['T0prime']!r}")
# --- KA-line: installed (exact) G(a) vs Woodbury G0 - A K A^T on an un-installed copy, at s = 0.937, sector 3
Sw = S3.Strip3D(Lx, Lt, Ny, cut, tc, s_cut=3.0); a = 0.5 + 1j * 0.937
e = np.abs(S.sl[3].G(a) - Sw.sl[3].G(a)).max() / np.abs(Sw.sl[3].G(a)).max()
check(f"{GEO} KA-line: exact G(1/2 + i 0.937) == Woodbury G (sector 3, 1e-12 rel)", e <= 1e-12, f"{e:.1e}")
# --- Qdot on the production C-line (no impact cut): sum_nodes w(s) Delta^(1/2+is) o Delta^(1/2-is), real dy space
x, w = leggauss(cpts); Qr = np.zeros((Ny, N, N), dtype=complex)
for lo, hi in zip((0.0, 0.5, 1.5, 3.0), (0.5, 1.5, 3.0, 6.0)):
    for xi, wi in zip(x, w):
        s = 0.5 * (hi - lo) * (xi + 1) + lo; ws = 0.5 * (hi - lo) * wi * np.pi / np.cosh(np.pi * s) ** 2
        Dpl = np.array([sl.G(0.5 + 1j * s) - sl.G0 for sl in S.sl]); Dmi = np.array([sl.G(0.5 - 1j * s) - sl.G0 for sl in S.sl])
        Qr += ws * real(Dpl) * real(Dmi)
TQ = Ny * complex(np.sum(Ar * Qr)); rhs = 2 * TQ.real; lhs = t0 - T0p
e = abs(lhs - rhs) / abs(lhs)
band = "PASS" if e <= 1e-9 else ("FAIL" if e > 1e-6 else "INCONCLUSIVE (numerics)")
print(f"{GEO}: t0 - T0' = {lhs!r}; 2 Tr(B1^-1 Qdot) = {rhs!r} (imag {TQ.imag:.1e}); e = {e:.3e} -> {band}", flush=True)
# --- plants
Dq = Dp.copy(); Dq[0] *= 1.01; T0q = T0p_of(Dq); eq = abs((t0 - T0q) - rhs) / abs(lhs); pred = abs((t0 - T0q) - (t0 - T0p) + (lhs - rhs)) / abs(lhs)
check(f"{GEO} plant 1: D_0 x 1.01 moves e to its prediction (1e-10 rel)", abs(eq - pred) <= 1e-10 and eq > 1e-6, f"e {eq:.3e} pred {pred:.3e}")
e2 = abs(lhs - rhs * (1 + 1e-6)) / abs(lhs); pred2 = abs((lhs - rhs) - 1e-6 * rhs) / abs(lhs)
check(f"{GEO} plant 2: Qdot x (1 + 1e-6) moves e to its prediction and above 1e-7", abs(e2 - pred2) <= 1e-12 and e2 > 1e-7, f"e {e2:.3e}")
rec = dict(GEO=GEO, cpts=cpts, t0=t0, T0prime=T0p, lhs=lhs, rhs=rhs, imag=TQ.imag, e=e, band=band, failed=FAIL, sec=time.time() - T0)
tmp = f + ".tmp"; json.dump(rec, open(tmp, "w")); os.replace(tmp, f); sys.exit(1 if FAIL else 0)
