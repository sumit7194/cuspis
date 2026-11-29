"""EXP-102 A6 root-scan verification (descriptive): is each negative-real pencil root a genuine K pole on Re a = 1/2, or rounding?
Genuine roots come in reciprocal pairs (z, 1/z), since K(-a) = K(a)^T. Direct test: |K(1/2 + i s)| at the candidate s against s +- 1e-3 and +- 1e-2
(a simple pole gives a ratio ~ 10 between the two offsets and a large peak), in float64 and in mpmath at 50 digits (the K formula (C^-1 + M)^-1).
Controls: T12W4 sector 0 s 0.5527 (genuine); a random s with no root (must give ratio ~ 1).   [model: Opus 5.5]"""
import sys, os, json, numpy as np, mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); exec(open(os.path.join(HERE, "exp102_rootscan.py")).read().split("res = {}; hits = []")[0])
mp.mp.dps = 50
def Kmp(M, a):
    z = mp.exp(2j * mp.pi * a); W = M.shape[0] // 2; A = mp.matrix([[mp.mpf(float(M[i, j])) for j in range(2 * W)] for i in range(2 * W)])
    for j in range(W): A[2 * j, 2 * j + 1] += 1 / (-(z - 1)); A[2 * j + 1, 2 * j] += 1 / (-(1 / z - 1))
    return mp.inverse(A)
def nrm(Km): return max(abs(Km[i, j]) for i in range(Km.rows) for j in range(Km.cols))
def test(M, s):
    v = {d: nrm(Kmp(M, mp.mpf("0.5") + 1j * (mp.mpf(s) + d))) for d in (0, mp.mpf("1e-3"), mp.mpf("1e-2"))}
    return float(v[0]), float(v[mp.mpf("1e-3")] / v[mp.mpf("1e-2")])
rows = []
T = X.PTorus(12, 12, 4, dense=True); pk, rr = test(T.sl[0].M, 0.552701); print(f"CONTROL genuine T12W4 sector 0 s 0.5527: |K| {pk:.2e}, |K(s+1e-3)|/|K(s+1e-2)| {rr:.2f}", flush=True)
pk, rr = test(T.sl[0].M, 1.7); print(f"CONTROL no-root T12W4 sector 0 s 1.7: |K| {pk:.2e}, ratio {rr:.2f}", flush=True)
scan = json.load(open(os.path.join(HERE, "exp081d_results", "exp102", "A6_rootscan.json")))
for nm, ts in scan["prod_hits"]:
    parts = nm.split(); Lx, Lt, Ny, W = int(parts[1]), int(parts[3]), int(parts[5]), int(parts[7]); x0, x1 = map(int, parts[10].split("-")); tc = int(parts[12])
    for p, sl in scan["res"][nm]["online"]:
        M = dirichlet_M(Lx, Lt, 2 - 2 * np.cos(2 * np.pi * p / Ny), list(range(x0, x1 + 1)), tc)
        for s in sl:
            paired = any(abs(s + t) < 1e-4 for t in sl); pk, rr = test(M, abs(s))
            rows.append(dict(geom=nm, p=p, s=s, paired=paired, peak=pk, ratio=rr))
            print(f"{nm[:44]:44s} sector {p:2d} s {s:+.4f} paired {str(paired):5s}: HP |K(1/2+i|s|)| {pk:.2e}, |K(+1e-3)|/|K(+1e-2)| {rr:.2f} -> {'POLE' if rr > 5 else 'no pole'}", flush=True)
json.dump(rows, open(os.path.join(HERE, "exp081d_results", "exp102", "A6_rootverify.json"), "w"), indent=1)
print("GENUINE on-line poles in production geometries:", [(r["geom"][:30], r["p"], r["s"]) for r in rows if r["ratio"] > 5] or "none", flush=True)
