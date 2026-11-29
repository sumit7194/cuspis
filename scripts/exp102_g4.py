"""EXP-102 Gate 4 (registration A1 + A2 + A3 + A4c): R2 = 1/2 C[log det(1 + M) - Tr M] on the window, node-split.
  NODE L R W cpts i j   -> exp081d_results/exp102/g4/L{L}_R{R}_W{W}_c{cpts}_{i}_{j}.json  (per node: s, w, g, TrM)
  READ                  -> combine; dk = dk_A (G3 A_trace) + dk_R2 per (L, R); A3 rule (R 4/8/12 at L 64); dyadic n-check (R 8: L 32/64/128);
                           48 vs 96 C-node check at L 128 (A2.4); band plants re-run.   [model: Opus 5.5]"""
import sys, os, json, time, glob, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import exp102_core as X
OUT = os.path.join(HERE, "exp081d_results", "exp102", "g4"); os.makedirs(OUT, exist_ok=True)
SEG = (0.0, 0.5, 1.5, 3.0, 6.0, 9.0, 12.0)            # A4f: C[g] and C[TB] (no Tr M) to s = 12, 72 nodes at cpts 12; the A4d tail rule is checked in READ
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
mode = sys.argv[1]
if mode == "NODE":
    L, R, W, cpts, i, j = map(int, sys.argv[2:8]); od = os.path.join(OUT, "ka") if os.environ.get("G4KA") else OUT; os.makedirs(od, exist_ok=True)
    f = os.path.join(od, f"L{L}_R{R}_W{W}_c{cpts}_{i}_{j}.json")
    if os.path.exists(f): print(f"REFUSE: {f} exists"); sys.exit(2)
    nodes = X.cline_nodes(cpts, SEG)[i:j]; T0 = time.time()
    kern = X.kernels_3d(L, L); T = X.PTorus(L, L, W, R=R); Bw = X.Binv_window(T, kern); rec = []
    for s, w in nodes:
        t = time.time(); g, tr = X.R2_node(T, 0.5 + 1j * s, Bw); tb = X.TB_node(T, s, Bw)
        rec.append(dict(s=s, w=w, g_re=g.real, g_im=g.imag, tr_re=tr.real, tr_im=tr.imag, tb_re=tb.real, tb_im=tb.imag, sec=time.time() - t))
        print(f"[{time.time() - T0:7.0f}s] L {L} R {R} W {W} s {s:.4f}: g {g.real:+.12e}  TB {tb.real:+.12e} ({time.time() - t:.0f}s)", flush=True)
    tmp = f + ".tmp"; json.dump(dict(L=L, R=R, W=W, cpts=cpts, i=i, j=j, N_Omega=T.N, nodes=rec), open(tmp, "w")); os.replace(tmp, f); sys.exit(0)
if mode == "READ":
    sys.argv = [sys.argv[0], "NONE"]; src = open(os.path.join(HERE, "exp102_run.py")).read()
    exec(src[src.index("def band_dyadic"):src.index('if mode == "PLANTS"')])        # band_dyadic, band_R2, band_plants (+ check, FAIL from below)
    FAIL = []
    def check(nm, ok, det=""):
        print(f"{nm:90s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
        if not ok: FAIL.append(nm)
    def recs_of(L, R, W, cpts):
        recs = [r for f in sorted(glob.glob(os.path.join(OUT, f"L{L}_R{R}_W{W}_c{cpts}_*.json"))) for r in json.load(open(f))["nodes"]]
        n_exp = len(X.cline_nodes(cpts, SEG)); assert len(recs) == n_exp, f"L{L} R{R} W{W} c{cpts}: {len(recs)} of {n_exp} nodes"; return recs
    def R2(L, R, W, cpts): return sum(r["w"] * (r["tb_re"] + 0.5 * r["g_re"]) for r in recs_of(L, R, W, cpts))        # A4e: R2 = Term B + 1/2 C[g]
    def tail(L, R, cpts=12):                # A4d tail rule on the R2 PAIR, per panel
        r2, r4 = recs_of(L, R, 2, cpts), recs_of(L, R, 4, cpts); parts = []
        for lo, hi in zip(SEG[:-1], SEG[1:]):
            f = lambda rr: sum(r["w"] * (r["tb_re"] + 0.5 * r["g_re"]) for r in rr if lo <= r["s"] < hi); parts.append(f(r2) - f(r4))
        tot = sum(parts); last = abs(parts[-1]) / abs(tot); rr = abs(parts[-1]) / abs(parts[-2]) if parts[-2] else np.inf
        rem = (abs(parts[-1]) * rr / (1 - rr)) / abs(tot) if rr < 1 else np.inf; return last, rem
    g3 = json.load(open(os.path.join(HERE, "exp081d_results", "exp102", "G3.json")))["res"]
    def dkA(L):
        if str(L) in g3: return g3[str(L)]["dk_A"]
        kern = X.kernels_3d(L, L); A = {W: X.A_trace(X.PTorus(L, L, W), X.cline_nodes(12, SEG), kern)[0] for W in (2, 4)}
        return -(A[2] - A[4]) / L / 0.25
    def dk(L, R, cpts=12): return dkA(L) + (-(R2(L, R, 2, cpts) - R2(L, R, 4, cpts)) / L / 0.25)
    rows = {}
    for L, R in ((64, 4), (64, 8), (64, 12), (32, 8), (128, 8)):
        rows[(L, R)] = dict(dk_A=dkA(L), dk_R2=-(R2(L, R, 2, 12) - R2(L, R, 4, 12)) / L / 0.25); rows[(L, R)]["dk"] = rows[(L, R)]["dk_A"] + rows[(L, R)]["dk_R2"]
        lr, rm = tail(L, R); rows[(L, R)].update(R2_last_rel=lr, R2_remainder_rel=rm, dk_remainder_rel=rm * abs(rows[(L, R)]["dk_R2"]) / abs(rows[(L, R)]["dk"]))
        print(f"L {L} R {R}: dk_A {rows[(L, R)]['dk_A']:+.10e}  dk_R2 {rows[(L, R)]['dk_R2']:+.10e}  dk {rows[(L, R)]['dk']:+.10e}; R2-pair tail: last panel {lr:.1e}, "
              f"remainder bound {rm:.1e} (on dk {rows[(L, R)]['dk_remainder_rel']:.1e}; error bar only)", flush=True)
        check(f"G4 tail rule L {L} R {R}: last panel <= 1e-9 rel (A4d)", lr <= 1e-9, f"{lr:.1e}")
        check(f"G4 decision bound L {L} R {R}: remainder on dk < 2e-4 rel (A4d)", rows[(L, R)]["dk_remainder_rel"] < 2e-4, f"{rows[(L, R)]['dk_remainder_rel']:.1e}")
    bR, relR, ratR = band_R2({R: rows[(64, R)]["dk"] for R in (4, 8, 12)})
    print(f"G4 R-rule (A3, L 64; dk = A + R2): |Delta(8->12)|/|dk| {relR:.3e}, ratio {ratR:.3f} -> {bR}", flush=True)
    ns = {L: rows[(L, 8)]["dk"] for L in (32, 64, 128)}; d1 = ns[128] - ns[64]; d0 = ns[64] - ns[32]
    print(f"G4 n-check (R 8; dyadic): |Delta(64->128)|/|dk| {abs(d1) / abs(ns[128]):.3e}, ratio {abs(d1 / d0):.3f}", flush=True)
    r48, r96 = R2(128, 8, 2, 12) - R2(128, 8, 4, 12), R2(128, 8, 2, 24) - R2(128, 8, 4, 24); e = abs(r48 - r96) / abs(r96)
    check("G4 48 vs 96 C-nodes (cpts 12 vs 24) at L 128, R 8: R2 pair drift <= 1e-6 rel (A2.4)", e <= 1e-6, f"{e:.1e}")
    ka = glob.glob(os.path.join(OUT, "ka", "*.json"))
    for f in ka:
        k = json.load(open(f)); n0 = k["nodes"][0]; L, R, W, c = k["L"], k["R"], k["W"], k["cpts"]
        whole = [r for g in sorted(glob.glob(os.path.join(OUT, f"L{L}_R{R}_W{W}_c{c}_*.json"))) for r in json.load(open(g))["nodes"] if r["s"] == n0["s"]][0]
        check(f"G4 split-vs-whole KA ({os.path.basename(f)}): node s = {n0['s']:.4f} bitwise between processes", whole["g_re"] == n0["g_re"] and whole["tr_re"] == n0["tr_re"])
    band_plants()
    json.dump(dict(rows={f"L{L}_R{R}": v for (L, R), v in rows.items()}, band_R=bR, rel_R=relR, ratio_R=ratR, failed=FAIL),
              open(os.path.join(HERE, "exp081d_results", "exp102", "G4.json"), "w"), indent=1, default=float)
    sys.exit(1 if FAIL else 0)
