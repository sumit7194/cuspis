"""EXP-102 A5(b): production CHECK at B0W4 (nothing in production changes). One discretisation varied at a time (registration A5(b)).  [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp081c_numerics as C, exp102_core as X
from numpy.polynomial.legendre import leggauss
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
D_ = os.path.join(HERE, "exp081d_results"); CK = json.load(open(os.path.join(D_, "sigma_W4_P4_box4_c2_cp12_sc3.0_dd0_gL8_gR8_hT4_Ny16_ckpt.json")))
Q = json.load(open(os.path.join(D_, "exp102a", "Q_B0W4.json"))); D0 = json.load(open(os.path.join(D_, "exp102", "A4h_d0.json"))); out = {}
def mk(sc): S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=sc); C.install(S, refine="auto", lowrank=True, rank_drop=0); return S
S = mk(3.0); B1 = S.B1(); ld1 = [S3.logdet(B1[k]) for k in range(S.Ny)]
def g(s): Bb = S.inner(1.0, 0.5 + 1j * s, 40); return float(sum((S3.logdet(Bb[k]) - ld1[k]).real for k in range(S.Ny)))
def line(cp, segs=((0.0, 0.5), (0.5, 1.5), (1.5, 3.0), (3.0, 6.0)), stored=False):
    x, w = leggauss(cp); tot = 0.0
    for lo, hi in segs:
        for xi, wi in zip(x, w):
            s = 0.5 * (hi - lo) * (xi + 1) + lo; wt = 0.5 * (hi - lo) * wi * np.pi / np.cosh(np.pi * s) ** 2
            tot += wt * (CK[f"g|{s:.15f}"] if stored else g(s))
    return tot
t = time.time(); keys = sorted(k for k in CK if k.startswith("g|")); ctrl = [(k, g(float(k[2:])), CK[k]) for k in (keys[3], keys[24], keys[45])]
okc = all(a == b for _, a, b in ctrl); print(f"(b1) control: 3 stored g nodes recomputed: {'bitwise PASS' if okc else 'FAIL ' + str([(k, a - b) for k, a, b in ctrl])} ({time.time() - t:.0f} s)", flush=True)
c12 = line(12, stored=True); out["Cg"] = {12: c12}; print(f"(b1) C[g] cpts 12 (stored nodes) {c12!r}", flush=True)
for cp in (24, 48):
    t = time.time(); out["Cg"][cp] = line(cp); print(f"(b1) C[g] cpts {cp} {out['Cg'][cp]!r}  (vs 12: {out['Cg'][cp] - c12:+.3e}) ({time.time() - t:.0f} s)", flush=True)
t = time.time(); p69 = line(12, segs=((6.0, 9.0),)); out["Cg_69"] = p69; print(f"(b1') C[g] panel [6, 9] (cpts 12, npt 40) {p69:+.3e} ({time.time() - t:.0f} s)", flush=True)
def t0v(SS, **kw):
    dB0 = SS.inner_beta0(1.0, dn=True, **kw); B = SS.B1(); return float(sum(np.trace(np.linalg.solve(B[k], dB0[k])) for k in range(SS.Ny)).real)
t0s = CK["t0"]; T = {}
t = time.time(); T["base"] = t0v(S); print(f"(b2) control: t0 recomputed {T['base']!r} vs stored {t0s!r}: {'bitwise PASS' if T['base'] == t0s else 'FAIL'} ({time.time() - t:.0f} s)", flush=True)
t = time.time(); T["npt128"] = t0v(S, npt=128); print(f"(b2) t0 npt 128 {T['npt128']!r} (vs stored {T['npt128'] - t0s:+.3e}) ({time.time() - t:.0f} s)", flush=True)
t = time.time(); T["M64"] = t0v(S, M=64); print(f"(b2') t0 residue M 64 {T['M64']!r} (vs stored {T['M64'] - t0s:+.3e}) ({time.time() - t:.0f} s)", flush=True)
t = time.time(); Sinf = mk(np.inf); T["scinf"] = t0v(Sinf); print(f"(b2'') t0 s_cut inf {T['scinf']!r} (vs stored {T['scinf'] - t0s:+.3e}); control vs diag -53.327055976288804: {'bitwise PASS' if T['scinf'] == -53.327055976288804 else 'differs ' + repr(T['scinf'] + 53.327055976288804)} ({time.time() - t:.0f} s)", flush=True)
out["t0"] = T
# (b3) T0'_line at cpts 48 on the extended line, same F as exp102_a4h_d0.py (installed S, s_cut 3.0: Qdot and T0'_line use G only)
def real(Fp): return np.fft.fft(Fp, axis=0) / S.Ny
G0 = np.array([sl.G0 for sl in S.sl], dtype=complex); A = np.array([np.linalg.inv(B1[k]) for k in range(S.Ny)]); Ar, Gr = real(A), real(G0)
def F(s):
    Dp = np.array([sl.G(0.5 + 1j * s) - sl.G0 for sl in S.sl]); Dm = np.array([sl.G(0.5 - 1j * s) - sl.G0 for sl in S.sl])
    return np.array([2 * S.Ny * complex(np.sum(Ar * real(Dp) * real(Dm))).real, 4 * S.Ny * float(np.real(np.sum(Ar * Gr * real(0.5 * (Dp + Dm)))))])
t = time.time(); L48, _ = X.cline_adaptive(F, cpts=48); print(f"(b3) extended line cpts 48: rhs {L48[0]!r}  T0'_line {L48[1]!r} ({time.time() - t:.0f} s)", flush=True)
lines = {"48node": (D0["i"]["rhs"], D0["i"]["T0p"]), "c12": (D0["c12"]["rhs"], D0["c12"]["T0p"]), "c24": (D0["c24"]["rhs"], D0["c24"]["T0p"]), "c48": (L48[0], L48[1])}
out["lines"] = lines; out["comb"] = {}
for tk, tv in T.items():
    for lk, (rhs, t0p) in lines.items():
        cmb = tv - t0p - rhs; out["comb"][f"{tk}|{lk}"] = cmb
        print(f"(b4) t0 {tk:6s} line {lk:6s}: t0 - T0'_line - rhs = {cmb:+.4e}", flush=True)
json.dump(out, open(os.path.join(D_, "exp102", "A5b_prodcheck.json"), "w"), indent=1, default=float)
