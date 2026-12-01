"""EXP-102 G4-K.5e re-check (registered rule): rho_panel(L128) from the 3 RHO draws at s 0.0012 (F_0 = the Mac repro node, 38842be), then the FRESH
node s 0.0063: |F(Mac) - F(Air)| <= E(Mac) + E(Air) + 2 rho |F|; TrM / TB <= 1e-10 rel.   [model: Opus 5.5]"""
import json, glob, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp081d_results", "exp102", "g4k_row")
Ny = 128; C = sorted({min(p, Ny - p) for p in range(Ny)}); mult = {c: sum(1 for p in range(Ny) if min(p, Ny - p) == c) for c in C}
F = lambda r: sum(mult[int(k)] * v["F"] for k, v in r["sectors"].items()); E = lambda r: sum(mult[int(k)] * v["E"] for k, v in r["sectors"].items())
F0 = F(json.load(open(glob.glob(D + "/L128_W4_repro/node_*.json")[0])))
d = [json.load(open(f)) for f in sorted(glob.glob(D + "/L128_W4_rho/rho_*_d*.json"))]; assert len(d) == 3, len(d)
rels = [abs(x["Fp"] - F0) / abs(F0) for x in d]; rho = max(rels)
print(f"rho_panel(L128, [0, 0.5]) from s 0.0012: draws {[f'{x:.2e}' for x in rels]} -> rho = {rho:.3e} (L64 W4 same panel: 7.1e-11)")
a = json.load(open(glob.glob(D + "/L128_W4_airref2/node_*.json")[0])); m = json.load(open(glob.glob(D + "/L128_W4_repro2/node_*.json")[0]))
assert abs(a["s"] - m["s"]) < 1e-12
dF = abs(F(m) - F(a)); tol = E(m) + E(a) + 2 * rho * abs(F(a)); eT = abs(m["TrM"] - a["TrM"]) / abs(a["TrM"]); eB = abs(m["TB"] - a["TB"]) / abs(a["TB"])
ok = dF <= tol and max(eT, eB) <= 1e-10
print(f"FRESH node s {a['s']:.12f}: |F(Mac) - F(Air)| = {dF:.2e} vs tol {tol:.2e} (E {E(m) + E(a):.1e} + 2 rho|F| {2 * rho * abs(F(a)):.1e}); TrM {eT:.1e}, TB {eB:.1e} -> {'PASS: start (B)' if ok else 'FAIL: (B) stays off'}")
sys.exit(0 if ok else 1)
