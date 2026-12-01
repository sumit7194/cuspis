"""EXP-102 G4-K.5d cross-machine reproducibility comparison (registered rule): Mac node (g4k_row/L128_W4_repro) vs Air node (L128_W4_airref), same s.
F_node = Sum_k m_k F_k: |Mac - Air| <= E_node(Mac) + E_node(Air) (Ek budgets); TrM and TB <= 1e-10 rel.   [model: Opus 5.5]"""
import json, glob, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp081d_results", "exp102", "g4k_row")
a = json.load(open(glob.glob(D + "/L128_W4_airref/node_*.json")[0])); m = json.load(open(glob.glob(D + "/L128_W4_repro/node_*.json")[0]))
assert abs(a["s"] - m["s"]) < 1e-12, (a["s"], m["s"]); Ny = 128; C = sorted({min(p, Ny - p) for p in range(Ny)}); mult = {c: sum(1 for p in range(Ny) if min(p, Ny - p) == c) for c in C}
F = lambda r: sum(mult[int(k)] * v["F"] for k, v in r["sectors"].items()); E = lambda r: sum(mult[int(k)] * v["E"] for k, v in r["sectors"].items())
dF = abs(F(m) - F(a)); tolF = E(m) + E(a); eT = abs(m["TrM"] - a["TrM"]) / abs(a["TrM"]); eB = abs(m["TB"] - a["TB"]) / abs(a["TB"])
worst_k = max(((abs(m["sectors"][k]["F"] - a["sectors"][k]["F"]), k) for k in a["sectors"]))
print(f"s {a['s']:.12f}: F_node Air {F(a):+.15e} Mac {F(m):+.15e} |d| {dF:.2e} vs E budget {tolF:.2e} -> {'PASS' if dF <= tolF else 'FAIL'}")
print(f"   TrM rel {eT:.1e}, TB rel {eB:.1e} (tol 1e-10) -> {'PASS' if max(eT, eB) <= 1e-10 else 'FAIL'}; worst sector |dF_k| {worst_k[0]:.1e} (k {worst_k[1]}); Air {a['sec'] / 60:.1f} min vs Mac {m['sec'] / 60:.1f} min")
sys.exit(0 if (dF <= tolF and max(eT, eB) <= 1e-10) else 1)
