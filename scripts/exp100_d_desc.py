"""EXP-100 (d), DESCRIPTIVE additions (Bridge 2026-11-29; not part of the registered reading, registration unchanged):
the same Delta on the BULK-c-corrected dk (c = the stored torus values, exp085/E.json, both ends), and Sum sigma-dot per geometry.
Uses only the per-GEOM records of exp100_d.py (Sigma3D = Ny Sum_slice sigdot = Sum_3D sigdot; X_cA) plus stored values.
Bulk counterterm, as in exp085c_run READ: X_bulk(W) = 1/2 c Sigma3D(W) (S units). sigma-weighted mean c_A: <c_A> = 2 X_cA / Sigma3D.
Known-answer control: at convention A (stored exp085c G_W*P4.json), (dk - dY_bulk)/kappa_A(1) reproduces the stored 085c READ
bulk R_corr(k = 1) = -2.21849 (hi) / -2.62910 (lo) to its printed 5 decimals. [model: Opus 5.5]"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "exp081d_results"); OUT = os.path.join(D, "exp100d")
KFREE = 0.0396481; KAPPA_A1 = 0.017660021859253694; NY = {"A": 16, "B0": 16, "B1": 32}; FAIL = []
def check(nm, ok, det=""):
    print(f"{nm:84s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
def pair(X, Ny): return -(X[2] - X[4]) / Ny / (1 / 2 - 1 / 4)
ends = json.load(open(os.path.join(D, "exp085", "E.json")))["ends"]; B = json.load(open(os.path.join(D, "exp100_B.json")))
GA = {W: json.load(open(os.path.join(D, "exp085c", f"G_W{W}P4.json"))) for W in (2, 4)}
want = {"hi c(384)": -2.21849, "lo c(384)+3Delta": -2.62910}
for tag, c in ends.items():
    dYb = pair({W: 0.5 * c * GA[W]["Sigma3D"] for W in (2, 4)}, NY["A"]); v = (B["convA_k1"]["dk"] - dYb) / KAPPA_A1
    check(f"KA bulk [{tag}]: convention-A (dk - dY_bulk)/kappa_A(1) == stored 085c READ R_corr(1) (5e-6 abs)", abs(v - want[tag]) <= 5e-6, f"{v:+.6f} vs {want[tag]:+.5f}")
if len(sys.argv) > 1 and sys.argv[1] == "DRY": sys.exit(1 if FAIL else 0)
Gr = {(W, G): json.load(open(os.path.join(OUT, f"G_W{W}_{G}.json"))) for W in (2, 4) for G in ("B0", "B1")}
dk = {G: B["dk"][G]["value"] for G in ("B0", "B1")}; Dfull = (dk["B1"] - dk["B0"]) / dk["B1"]; res = dict(rows={}, bulk={}, A={})
print("per geometry (DESCRIPTIVE): Sigma3D = Sum_3D sigdot; per-layer = Sigma3D/Ny; <c_A> = 2 X_cA/Sigma3D", flush=True)
for G in ("A", "B0", "B1"):
    for W in (2, 4):
        r = GA[W] if G == "A" else Gr[(W, G)]; s3 = r["Sigma3D"]; cm = 2 * r["X_cA"] / s3
        res["rows"][f"{G} W{W}"] = dict(Sigma3D=s3, per_layer=s3 / NY[G], X_cA=r["X_cA"], cA_weighted=cm)
        print(f"  {G:2s} W{W}: Sigma3D {s3:+.6e}  per-layer {s3 / NY[G]:+.6e}  X_cA {r['X_cA']:+.9f}  <c_A> {cm:+.6f}", flush=True)
for G in ("B0", "B1"):
    sp = pair({W: Gr[(W, G)]["Sigma3D"] for W in (2, 4)}, NY[G]); print(f"  pair slope of Sigma3D at {G}: {sp:+.6e}", flush=True); res["rows"][f"pair_Sigma3D {G}"] = sp
dYA = {G: pair({W: Gr[(W, G)]["X_cA"] for W in (2, 4)}, NY[G]) for G in ("B0", "B1")}
dcA = {G: dk[G] - dYA[G] for G in dk}; DA = (dcA["B1"] - dcA["B0"]) / dk["B1"]; res["A"] = dict(dY=dYA, dk_corr=dcA, Delta_corr=DA, rho=DA / Dfull)
print(f"A (as registered, repeated for comparison): Delta_corr {DA:+.6f}, rho {DA / Dfull:+.4f}", flush=True)
for tag, c in ends.items():
    dYb = {G: pair({W: 0.5 * c * Gr[(W, G)]["Sigma3D"] for W in (2, 4)}, NY[G]) for G in ("B0", "B1")}
    dcb = {G: dk[G] - dYb[G] for G in dk}; Db = (dcb["B1"] - dcb["B0"]) / dk["B1"]
    res["bulk"][tag] = dict(c=c, dY=dYb, dk_corr=dcb, Delta_corr=Db, rho=Db / Dfull, R_D_corr={G: dcb[G] / KFREE for G in dcb})
    print(f"bulk [{tag}] c = {c:+.8f}: dY B0 {dYb['B0']:+.9f} B1 {dYb['B1']:+.9f}; dk_corr B0 {dcb['B0']:+.9f} B1 {dcb['B1']:+.9f}; Delta_corr {Db:+.6f}, rho {Db / Dfull:+.4f}", flush=True)
res["failed"] = FAIL; json.dump(res, open(os.path.join(D, "exp100d_desc.json"), "w"), indent=1, default=float)
print("DESCRIPTIVE: " + ("controls PASS" if not FAIL else f"FAILED {FAIL}")); sys.exit(1 if FAIL else 0)
