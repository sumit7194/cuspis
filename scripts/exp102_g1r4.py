"""EXP-102 G1 run 4 (registration A4f, 7d2b142): as run 3 (A4e) PLUS the A4.3-fixed pole list (relaxed filter) and refined residues (r 1e-3, M 64);: C[Tr M] at B0W4 on the A4d line (panels to 28, 120 nodes), with the converged inner:
s < 1.5 original inner (npt 40; converged to 1e-12); 1.5 <= s <= 12 inner_path h 0.125 c 10; s > 12 inner_path h 0.5 c 10 (weight < 1e-15 there).
  NODES i j -> exp081d_results/exp102/g1r3/n_{i}_{j}.json        COMBINE -> the gate reading against 14.54823745457646 (tol 1e-8) [model: Opus 5.5]"""
import sys, os, json, glob, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
OUT = os.path.join(HERE, "exp081d_results", "exp102", "g1r4"); os.makedirs(OUT, exist_ok=True); NODES = X.cline_nodes(12, X.SEG_EXT)
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
mode = sys.argv[1]
if mode == "NODES":
    i, j = int(sys.argv[2]), int(sys.argv[3]); f = os.path.join(OUT, f"n_{i}_{j}.json")
    if os.path.exists(f): print(f"REFUSE: {f} exists"); sys.exit(2)
    S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=np.inf)
    sys.argv = [sys.argv[0]]; exec(open(os.path.join(HERE, "exp102_a43.py")).read().split("S = S3.Strip3D")[0])     # relaxed_s
    for sl in set(S.sl):
        sl.s = relaxed_s(sl); sl.Rp = [sl.residue_K(1j * x, rad=1e-3, M=64) for x in sl.s]; sl.Rm = [sl.residue_K(-1j * x, rad=1e-3, M=64) for x in sl.s]
    print("pole counts per unique sector:", [len(S.sl[p].s) for p in range(9)], flush=True); Ny = S.Ny; B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)]); rec = []; T0 = time.time()
    for s, w in NODES[i:j]:
        b = 0.5 + 1j * s; t = time.time()
        Bb = S.inner(1.0, b) if s < 1.5 else X.inner_path(S, 1.0, b, 0.125 if s <= 12 else 0.5, 10)
        tr = float(np.real(sum(np.trace(A[k] @ (Bb[k] - B1[k])) for k in range(Ny)))); rec.append(dict(s=s, w=w, trM=tr))
        print(f"[{time.time() - T0:6.0f}s] s {s:.4f}: Tr M {tr:+.12e} ({time.time() - t:.0f}s)", flush=True)
    tmp = f + ".tmp"; json.dump(rec, open(tmp, "w")); os.replace(tmp, f); sys.exit(0)
if mode == "COMBINE":
    recs = sorted([r for f in glob.glob(os.path.join(OUT, "n_*.json")) for r in json.load(open(f))], key=lambda r: r["s"]); assert len(recs) == len(NODES)
    parts = [sum(r["w"] * r["trM"] for r in recs if lo <= r["s"] < hi) for lo, hi in zip(X.SEG_EXT[:-1], X.SEG_EXT[1:])]
    tot = sum(parts); last = abs(parts[-1]) / abs(tot); rr = abs(parts[-1]) / abs(parts[-2]); rem = abs(parts[-1]) * rr / (1 - rr) / abs(tot)
    tgt = 14.54823745457646; e = abs(tot - tgt) / tgt; tp = tot * (1 + 1e-5); pr = abs(tp - tot) / abs(tot)
    print(f"G1 run 4 B0W4: C[Tr M] = {tot!r} vs target {tgt!r}: e = {e:.3e} -> {'PASS' if e <= 1e-8 else 'FAIL'} (tol 1e-8)", flush=True)
    print(f"   per panel: " + ", ".join(f"[{lo},{hi}] {p:+.6e}" for (lo, hi), p in zip(zip(X.SEG_EXT[:-1], X.SEG_EXT[1:]), parts)), flush=True)
    print(f"   tail: last panel {last:.1e} rel, remainder bound {rem:.1e} (error bar only); plant (Tr M x (1 + 1e-5)): |plant - unplanted|/|unplanted| {pr:.1e} > 1e-6 -> {'PASS' if pr > 1e-6 else 'FAIL'}", flush=True)
    json.dump(dict(CTrM=tot, target=tgt, e=e, parts=parts, last=last, rem=rem, plant=pr), open(os.path.join(HERE, "exp081d_results", "exp102", "G1r4.json"), "w"), indent=1)
    sys.exit(0 if (e <= 1e-8 and pr > 1e-6) else 1)
