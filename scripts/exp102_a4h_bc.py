"""EXP-102 A4h (b) + (c) (registration A4h, 9f03051 + plant amendment), B0W4 (Lx 20, cut 8-11) and B0W2 (Lx 18, cut 8-9), run-4 pole set (relaxed_s, residues r 1e-3 M 64).
 (b1) |Tr M(1/2 - is) - Tr M(1/2 + is)|/|Tr M|, (b2) |Im Tr M(1/2 + is)|/|Tr M|, s = 2, 4, 7, inner_path h 0.125 c 10. PASS <= 1e-9.
 (c) inner(n, q/n) == honest (1/n) Sum_k 2 G^(k/n) o G^((q-k)/n) (conv/Ny), n = 2 (q 1), n = 3 (q 1, 2); production inner npt 40 and inner_path h 0.125 (diagnostic: h 1/32).
     PASS <= 1e-10 rel (max entry / max|B|). Plant (n = 2): drop in ONE sector the pole of largest |f_j(2)| max|Rfull_j| (by impact).   [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
_a = sys.argv; sys.argv = [sys.argv[0]]; exec(open(os.path.join(HERE, "exp102_a43.py")).read().split("S = S3.Strip3D")[0]); sys.argv = _a      # relaxed_s
FAIL = []; out = {}
def check(nm, ok, det=""):
    print(f"{nm:78s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
def build(Lx, cut):
    S = S3.Strip3D(Lx, 8, 16, cut, 3, s_cut=np.inf)
    for sl in S.sl:
        sl.s = relaxed_s(sl); sl.Rp = [sl.residue_K(1j * x, rad=1e-3, M=64) for x in sl.s]; sl.Rm = [sl.residue_K(-1j * x, rad=1e-3, M=64) for x in sl.s]
    return S
def honest(S, n, q):
    acc = np.zeros((S.Ny, S.N, S.N), dtype=complex); Fa = np.empty_like(acc); Fb = np.empty_like(acc)
    for k in range(n): S.Garr(k / n, Fa); S.Garr((q - k) / n, Fb); S.conv_into(acc, Fa, Fb, 2.0 / n)
    return acc / S.Ny
def rel(A, B): return float(np.max(np.abs(A - B)) / np.max(np.abs(B)))
for nm, (Lx, cut) in {"B0W4": (20, [8, 9, 10, 11]), "B0W2": (18, [8, 9])}.items():
    t0 = time.time(); S = build(Lx, cut); Ny = S.Ny; B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)]); r = out[nm] = {}
    print(f"== {nm}: pole counts {[len(S.sl[p].s) for p in range(Ny)]}, max s {max(max(sl.s) for sl in S.sl):.3f}, min s {min(min(sl.s) for sl in S.sl):.4f} ({time.time() - t0:.0f} s)", flush=True)
    tr = lambda Bb: complex(sum(np.trace(A[k] @ (Bb[k] - B1[k])) for k in range(Ny)))
    for s in (2.0, 4.0, 7.0):                                                                     # (b)
        tp = tr(X.inner_path(S, 1.0, 0.5 + 1j * s, 0.125, 10)); tm = tr(X.inner_path(S, 1.0, 0.5 - 1j * s, 0.125, 10))
        b1 = abs(tm - tp) / abs(tp); b2 = abs(tp.imag) / abs(tp); r[f"b_s{s}"] = dict(TrMp=[tp.real, tp.imag], TrMm=[tm.real, tm.imag], b1=b1, b2=b2)
        check(f"A4h(b1) {nm} s {s}: reflection |TrM(1/2-is) - TrM(1/2+is)|/|TrM| <= 1e-9", b1 <= 1e-9, f"{b1:.1e}")
        check(f"A4h(b2) {nm} s {s}: reality |Im TrM(1/2+is)|/|TrM| <= 1e-9", b2 <= 1e-9, f"{b2:.1e}")
    H = {}
    for n, q in ((2, 1), (3, 1), (3, 2)):                                                         # (c)
        H[(n, q)] = honest(S, n, q); e40 = rel(S.inner(n, q / n), H[(n, q)]); ep = rel(X.inner_path(S, n, q / n + 0j, 0.125, 10), H[(n, q)])
        ef = rel(X.inner_path(S, n, q / n + 0j, 1 / 32, 10), H[(n, q)]); r[f"c_n{n}q{q}"] = dict(npt40=e40, path=ep, path_h32=ef)
        check(f"A4h(c) {nm} n {n} q {q}: inner npt 40 == honest <= 1e-10", e40 <= 1e-10, f"{e40:.1e}")
        check(f"A4h(c) {nm} n {n} q {q}: inner_path h 0.125 == honest <= 1e-10", ep <= 1e-10, f"{ep:.1e}  (diag h 1/32: {ef:.1e})")
    imp = [(abs(2 * np.pi / np.expm1(4 * np.pi * sj)) * max(np.max(np.abs(sl.Rfull(sl.Rp[j]))), np.max(np.abs(sl.Rfull(sl.Rm[j])))), p, j)
           for p, sl in enumerate(S.sl) for j, sj in enumerate(sl.s)]
    im, pp, jj = max(imp); sl = S.sl[pp]; e_un = r["c_n2q1"]["path_h32"]; pred = 4 * im / Ny / np.max(np.abs(H[(2, 1)]))       # 2 x 2 tail weight 4 f R o G, |G| ~ O(1) scale: order-of-magnitude
    print(f"   plant: sector {pp}, pole s {sl.s[jj]:.4f}: impact |f| max|R| {im:.2e}; predicted rel shift ~ {pred:.1e} vs unplanted {e_un:.1e} (ratio {pred / max(e_un, 1e-300):.1e})", flush=True)
    keep = (sl.s, sl.Rp, sl.Rm); sl.s = [x for i, x in enumerate(keep[0]) if i != jj]; sl.Rp = [x for i, x in enumerate(keep[1]) if i != jj]; sl.Rm = [x for i, x in enumerate(keep[2]) if i != jj]
    epl = rel(X.inner_path(S, 2, 0.5 + 0j, 1 / 32, 10), H[(2, 1)]); sl.s, sl.Rp, sl.Rm = keep; r["plant"] = dict(sector=pp, s=keep[0][jj], impact=im, pred=pred, planted=epl, unplanted=e_un)
    check(f"A4h(c) plant {nm}: planted n 2 error > 1e3 x unplanted", epl > 1e3 * e_un, f"{epl:.1e} vs {e_un:.1e}")
    print(f"   {nm} done ({time.time() - t0:.0f} s)", flush=True)
json.dump(dict(res=out, failed=FAIL), open(os.path.join(HERE, "exp081d_results", "exp102", "A4h_bc.json"), "w"), indent=1, default=float)
print("FAILED:", FAIL if FAIL else "none", flush=True); sys.exit(1 if FAIL else 0)
