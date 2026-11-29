"""EXP-100 purity check (registration notes/EXP-100p_registration.md): the coincident twist derivative d(x) = d_n G_n(x,x)|_1 for the
strip cut A and for its complement A-bar (the two gaps) on the same Dirichlet slab must agree at EVERY site (pure slab state; the
sheet relabelling of all sites with t > tcut is a graph isomorphism of the n-sheeted lattice, so the identity holds term by term).
Also the full-slice cut (A u A-bar) must give d = 0 (a pure gauge twist). Same install path as production (exp081c_numerics, refine
"auto"), FULL residues (lowrank=False), s_cut = inf for the PRIMARY; production s_cut = 3.0 reported as SECONDARY (descriptive).
Usage: exp100_purity.py GEO  with GEO in {A2, B0W2, B0W4}  -> exp081d_results/exp100p/P_{GEO}.json      [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
D = os.path.join(HERE, "exp081d_results"); OUT = os.path.join(D, "exp100p"); os.makedirs(OUT, exist_ok=True)
import sigma3d as S3, exp081c_numerics as C
PASS_TOL, FAIL_TOL = 1e-9, 1e-6                                     # registered (section 3)
GEOS = {"A2": (2, dict(gL=5, gR=5, hT=4, Ny=16)), "B0W2": (2, dict(gL=8, gR=8, hT=4, Ny=16)), "B0W4": (4, dict(gL=8, gR=8, hT=4, Ny=16))}
FAIL = []; T0 = time.time()
def check(nm, ok, det=""):
    print(f"{nm:84s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
def d_of(W, g, cutx, s_cut, lowrank=False):
    Lx, Lt = g["gL"] + W + g["gR"], 2 * g["hT"]
    S = S3.Strip3D(Lx, Lt, g["Ny"], cutx, g["hT"] - 1, s_cut=s_cut); C.install(S, refine="auto", lowrank=lowrank, rank_drop=0)
    return S, C.coincident_dn_c(S)
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
GEO = sys.argv[1]; W, g = GEOS[GEO]; f = os.path.join(OUT, f"P_{GEO}.json")
if os.path.exists(f): print(f"REFUSE: {f} exists"); sys.exit(2)
Lx = g["gL"] + W + g["gR"]; A = list(range(g["gL"], g["gL"] + W)); Abar = [x for x in range(Lx) if x not in A]; FULL = list(range(Lx))
rec = dict(GEO=GEO, W=W, geometry=g, A=A, Abar=Abar)
# KA (production path): strip cut, s_cut 3.0, low-rank -> saddle_term_c must equal the stored route tsad (bitwise) where one exists
if GEO != "A2":
    ck = os.path.join(D, f"sigma_W{W}_P4_box4_c2_cp12_sc3.0_dd0_gL{g['gL']}_gR{g['gR']}_hT{g['hT']}_Ny{g['Ny']}_ckpt.json")
    S, _ = d_of(W, g, A, 3.0, lowrank=True); ts = C.saddle_term_c(S, S.B1()); st = json.load(open(ck))["tsad"]
    check(f"KA {GEO}: production-path saddle_term_c == stored EXP-100 route tsad (bitwise)", ts == st, f"{ts!r} vs {st!r}"); del S
for tag, sc in (("PRIMARY s_cut=inf", np.inf), ("SECONDARY s_cut=3.0", 3.0)):
    t = time.time(); _, dA = d_of(W, g, A, sc); _, dB = d_of(W, g, Abar, sc); _, dF = d_of(W, g, FULL, sc)
    m = float(np.abs(dA).max()); diff = float(np.abs(dA - dB).max()) / m; full = float(np.abs(dF).max()) / m
    imag = float(max(np.abs(dA.imag).max(), np.abs(dB.imag).max())) / m
    rec[tag] = dict(max_abs_dA=m, rel_maxdiff=diff, rel_full=full, rel_imag=imag, sec=time.time() - t,
                    worst_site=int(np.argmax(np.abs(dA - dB))), dA=[float(v) for v in dA.real], dAbar=[float(v) for v in dB.real])
    print(f"{GEO} {tag}: max|d_A| {m:.6e}; max|d_A - d_Abar|/max|d_A| {diff:.3e} (worst site {rec[tag]['worst_site']}); "
          f"max|d_full|/max|d_A| {full:.3e}; imag {imag:.1e} ({time.time()-t:.0f}s)", flush=True)
    if sc == np.inf:
        # must-fail plant: A-bar missing one site (the gap site next to the strip's left edge) must NOT match
        bad = [x for x in Abar if x != A[0] - 1]; _, dP = d_of(W, g, bad, sc); dp = float(np.abs(dA - dP).max()) / m
        check(f"{GEO} plant: A-bar minus site x = {A[0]-1} must differ by > {FAIL_TOL:g} rel", dp > FAIL_TOL, f"{dp:.3e}"); rec["plant_rel"] = dp
        band = "PASS" if diff <= PASS_TOL and full <= PASS_TOL else ("FAIL" if diff > FAIL_TOL or full > FAIL_TOL else "INCONCLUSIVE (numerics)")
        rec["band"] = band; print(f"{GEO} PURITY (registered, s_cut = inf): {band}", flush=True)
rec["failed"] = FAIL; rec["sec"] = time.time() - T0
tmp = f + ".tmp"; json.dump(rec, open(tmp, "w")); os.replace(tmp, f); sys.exit(1 if (FAIL or rec["band"] != "PASS") else 0)
