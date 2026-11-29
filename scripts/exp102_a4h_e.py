"""EXP-102 A4h(e) (registration A4h(e)): C[dB] matrices on SEG_EXT at cpts 24 and 48 (node-interleaved workers), against Qdot at 12 / 24 / 48.
  NODES cpts w nw -> exp081d_results/exp102/a4he/CdB_c{cpts}_w{w}of{nw}.npy  (one-sided weighted sum of dB(1/2+is) over nodes i % nw == w)
  READ            -> the registered report (nothing read before both doublings are in). Inner settings as G1 run 4: S.inner npt 40 for s < 1.5,
                     inner_path h 0.125 for s <= 12, h 0.5 beyond; run-4 pole set (relaxed_s, residues r 1e-3 M 64).   [model: Opus 5.5]"""
import sys, os, json, glob, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
mode = sys.argv[1]; _a = sys.argv; sys.argv = [sys.argv[0]]; exec(open(os.path.join(HERE, "exp102_a43.py")).read().split("S = S3.Strip3D")[0]); sys.argv = _a
D = os.path.join(HERE, "exp081d_results", "exp102"); OUT = os.path.join(D, "a4he"); os.makedirs(OUT, exist_ok=True)
S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=np.inf)
for sl in S.sl:
    sl.s = relaxed_s(sl); sl.Rp = [sl.residue_K(1j * x, rad=1e-3, M=64) for x in sl.s]; sl.Rm = [sl.residue_K(-1j * x, rad=1e-3, M=64) for x in sl.s]
Ny = S.Ny; B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
if mode == "NODES":
    cp, w, nw = map(int, sys.argv[2:5]); f = os.path.join(OUT, f"CdB_c{cp}_w{w}of{nw}.npy")
    if os.path.exists(f): print(f"REFUSE: {f} exists"); sys.exit(2)
    nodes = [nd for i, nd in enumerate(X.cline_nodes(cp, X.SEG_EXT)) if i % nw == w]; acc = np.zeros((Ny, S.N, S.N), dtype=complex); T0 = time.time()
    for i, (s, wt) in enumerate(nodes):
        b = 0.5 + 1j * s; Bb = S.inner(1.0, b) if s < 1.5 else X.inner_path(S, 1.0, b, 0.125 if s <= 12 else 0.5, 10); acc += wt * (Bb - B1); del Bb
        if i % 10 == 9: print(f"[{time.time() - T0:5.0f} s] c{cp} w{w}: {i + 1}/{len(nodes)} (s {s:.3f})", flush=True)
    tmp = f + ".tmp.npy"; np.save(tmp, acc); os.replace(tmp, f); print(f"done c{cp} w{w} ({time.time() - T0:.0f} s)", flush=True); sys.exit(0)
if mode == "READ":
    TARGET = 14.54823745457646; C12 = np.load(os.path.join(D, "A4h_d_CdB.npy"))
    def Cd(cp):
        fs = sorted(glob.glob(os.path.join(OUT, f"CdB_c{cp}_w*of*.npy"))); nw = int(fs[0].split("of")[-1].split(".")[0]); assert len(fs) == nw, f"c{cp}: {len(fs)} of {nw}"
        return sum(np.load(f) for f in fs)
    def Qline(cp):
        Q = np.zeros((Ny, S.N, S.N), dtype=complex)
        for s, wt in X.cline_nodes(cp, X.SEG_EXT):
            Dp = np.array([sl.G(0.5 + 1j * s) - sl.G0 for sl in S.sl]); Dm = np.array([sl.G(0.5 - 1j * s) - sl.G0 for sl in S.sl]); S.conv_into(Q, Dp, Dm, wt / Ny)
        return Q
    sym = lambda C: 0.5 * (C + np.transpose(C, (0, 2, 1))); tr = lambda M: float(sum(np.trace(A[k] @ M[k]).real for k in range(Ny)))
    Cs = {12: sym(C12), 24: sym(Cd(24)), 48: sym(Cd(48))}; Qs = {c: Qline(c) for c in (12, 24, 48)}
    mid = [(9 * 8 + 3, 9 * 8 + 4), (9 * 8 + 4, 9 * 8 + 3), (10 * 8 + 3, 10 * 8 + 4), (10 * 8 + 4, 10 * 8 + 3)]
    E = {c: Cs[c] + 2 * Qs[c] for c in (12, 24, 48)}; res = dict(rows={})
    def midmax(Ec): return max(abs(Ec[k][i, j]) / np.abs(2 * Qs[48][k]).max() for k in range(Ny) for i, j in mid)
    for c in (12, 24, 48):
        r = dict(trC=tr(Cs[c]), trQ2=2 * tr(Qs[c]), E_mid=midmax(E[c]), E_max=max(np.abs(E[c][k]).max() / np.abs(2 * Qs[48][k]).max() for k in range(Ny)),
                 E_mid_s0=abs(E[c][0][76, 75]) / np.abs(2 * Qs[48][0]).max())
        r["gap"] = r["trC"] + r["trQ2"]; r["e"] = abs(r["gap"]) / TARGET; r["gap_vs_Q48"] = r["trC"] + 2 * tr(Qs[48]); res["rows"][c] = r
        print(f"cpts {c:2d}: C[TrM] {r['trC']!r}  -2Tr(Ainv Qdot) {-r['trQ2']!r}  gap {r['gap']:+.4e} (e {r['e']:.3e}; vs Qdot48 {r['gap_vs_Q48']:+.4e}) | "
              f"E_sym middle links max {r['E_mid']:.3e} (sector 0 (76,75) {r['E_mid_s0']:.3e}), E_sym max {r['E_max']:.3e}", flush=True)
    for nm, Z in (("C[dB]", Cs), ("Qdot", Qs)):
        d1 = max(np.abs(Z[12][k] - Z[24][k]).max() / np.abs(Z[48][k]).max() for k in range(Ny)); d2 = max(np.abs(Z[24][k] - Z[48][k]).max() / np.abs(Z[48][k]).max() for k in range(Ny))
        t1 = tr(Z[12]) - tr(Z[24]); t2 = tr(Z[24]) - tr(Z[48]); res[nm] = dict(mat12_24=d1, mat24_48=d2, tr12_24=t1, tr24_48=t2)
        print(f"doubling drift {nm}: matrix 12->24 {d1:.2e}, 24->48 {d2:.2e}; trace 12->24 {t1:+.3e}, 24->48 {t2:+.3e} (rate {abs(t2 / t1) if t1 else float('nan'):.3f})", flush=True)
    rho = res["rows"][24]["E_mid"] / res["rows"][12]["E_mid"]; m12, m24, m48 = (res["rows"][c]["E_mid"] for c in (12, 24, 48))
    rate = abs(m24 - m48) / abs(m12 - m24) if m12 != m24 else float("nan")
    cls = "Q" if rho <= 0.1 else ("P" if rho <= 0.5 else "R"); within10 = 0.9 <= rho <= 1.1
    conf = True if cls == "R" else (m48 <= m24 * min(1.0, 2 * (m24 / m12)))      # keeps falling at <= 2x the 12->24 factor
    gapQ = cls == "Q" and min(res["rows"][24]["e"], res["rows"][48]["e"]) <= 1e-7
    print(f"rho = E_mid(24)/E_mid(12) = {rho:.3f}; E_mid 12/24/48 = {m12:.3e} / {m24:.3e} / {m48:.3e}; observed rate |E24-E48|/|E12-E24| = {rate:.3f}", flush=True)
    print(f"A4h(e) class: {cls}{' (within 10%)' if within10 else ''}; cpts-48 confirmation: {'yes' if conf else 'NO -> UNSETTLED'}" + (f"; (Q) gap criterion (<= 1e-7): {'met' if gapQ else 'NOT met'}" if cls == "Q" else ""), flush=True)
    kp = int(np.argmax([abs(np.trace(A[k] @ Cs[24][k]).real) for k in range(Ny)])); Ep = Cs[24].copy(); Ep[kp] *= (1 + 1e-6); Ep += 2 * Qs[24]
    ch = [np.abs(Ep[k] - E[24][k]).max() for k in range(Ny)]; pred = 1e-6 * np.abs(Cs[24][kp]).max(); ok = all(ch[k] == 0 for k in range(Ny) if k != kp) and abs(ch[kp] - pred) <= 0.1 * pred
    print(f"plant (c 24): sector {kp} x (1 + 1e-6): change there {ch[kp]:.3e} (pred {pred:.3e}), elsewhere max {max(ch[k] for k in range(Ny) if k != kp):.1e} -> {'PASS' if ok else 'FAIL'}", flush=True)
    res.update(rho=rho, rate=rate, cls=cls, within10=within10, confirmed=bool(conf), plant_ok=bool(ok))
    json.dump(res, open(os.path.join(D, "A4h_e.json"), "w"), indent=1, default=float)
