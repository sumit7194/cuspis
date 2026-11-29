"""EXP-102 G4 prep W1 (registration note above; descriptive): windowed vs full C[g] and C[Tr M] on the periodic n = 16 W2 torus, R = 2 / 3 / 4,
cline_nodes(12, SEG to 12), production inner (npt 40) on both sides.   [model: Opus 5.5]"""
import sys, os, json, time, warnings, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X
warnings.simplefilter("ignore"); n, W = 16, 2; SEG = (0.0, 0.5, 1.5, 3.0, 6.0, 9.0, 12.0); nodes = X.cline_nodes(12, SEG); kern = X.kernels_3d(n, n)
Td = X.PTorus(n, n, W, dense=True); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]
Tw = {R: X.PTorus(n, n, W, R=R) for R in (2, 3, 4)}; Bw = {R: X.Binv_window(Tw[R], kern) for R in Tw}; B1w = {R: Tw[R].B1() for R in Tw}
def gt(T, A, B1, s):
    Bb = T.inner(1.0, 0.5 + 1j * s); g = 0.0; tr = 0.0; neg = 0
    for k in range(n):
        Mk = A[k] @ (Bb[k] - B1[k]); sg, ld = np.linalg.slogdet(np.eye(T.N) + Mk); g += ld; tr += complex(np.trace(Mk)).real; neg += complex(sg).real < 0
    return g, tr, int(neg)
rows = []; t0 = time.time()
for s, w in nodes:
    r = dict(s=s, w=w); r["full"] = gt(Td, Ad, B1d, s)
    for R in Tw: r[R] = gt(Tw[R], Bw[R], B1w[R], s)
    rows.append(r)
    print(f"s {s:7.4f}: g full {r['full'][0]:+.6e} (neg {r['full'][2]}) | " + " | ".join(f"R{R} rel {abs(r[R][0] - r['full'][0]) / abs(r['full'][0]):.1e} neg {r[R][2]}" for R in Tw) + f"  ({time.time() - t0:.0f} s)", flush=True)
print("\n=== C-line totals (weights pi/cosh^2) and per-panel C-weighted differences ===", flush=True)
for nm, idx in (("C[g]", 0), ("C[Tr M]", 1)):
    full = sum(r["w"] * r["full"][idx] for r in rows)
    print(f"{nm} full {full:+.10e}" + "".join(f" | R{R} {sum(r['w'] * r[R][idx] for r in rows):+.10e} (rel {abs(sum(r['w'] * r[R][idx] for r in rows) - full) / abs(full):.2e})" for R in Tw), flush=True)
    for lo, hi in zip(SEG[:-1], SEG[1:]):
        sub = [r for r in rows if lo <= r["s"] < hi]
        print(f"   {nm} panel [{lo:g}, {hi:g}]: full part {sum(r['w'] * r['full'][idx] for r in sub):+.3e}; weighted diff " + ", ".join(f"R{R} {sum(r['w'] * (r[R][idx] - r['full'][idx]) for r in sub):+.2e}" for R in Tw), flush=True)
json.dump([dict(s=r["s"], w=r["w"], full=r["full"], **{f"R{R}": r[R] for R in Tw}) for r in rows], open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp081d_results", "exp102", "G4_W1.json"), "w"), indent=1)
