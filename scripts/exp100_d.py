"""EXP-100 step (d) (registration notes/EXP-100d_registration.md): the prescription-A counterterm at the EXP-100 box geometries B0, B1,
and Delta_B on the corrected dk. Geometry-argument copy of exp085c_run.py: build() takes (W, gL, gR, hT, Ny) [P = 4 fixed: k = 1];
pieces() is VERBATIM from exp085c_run.py; the GEOM record has the same keys and formulas (X_cA = 1/2 Sum_3D c_A sigdot, S units).
Modes:  KA            convention-A W2P4, W4P4 through THIS build(): X_cA, X_Lam, Tsad, Sigma3D and the c_A list == stored exp085c G_W*P4.json, bitwise
        GEOM W G      W in {2, 4}, G in {B0, B1}: per-geometry pieces -> exp081d_results/exp100d/G_W{W}_{G}.json; checks: T_sad two ways,
                      saddle_term_c == the EXP-100 route's stored tsad (bitwise), identity KA + planted break
        READ          the registered reading (needs the 4 GEOM files + exp100_B.json)
        DRY           READ's controls on the stored convention-A data only (no B0/B1 value) [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
D = os.path.join(HERE, "exp081d_results"); OUT = os.path.join(D, "exp100d"); os.makedirs(OUT, exist_ok=True)
FAIL = []; T0 = time.time(); P = 4; KFREE = 0.0396481; KAPPA_A1 = 0.017660021859253694
GEOS = {"A2": dict(gL=5, gR=5, hT=4, Ny=16), "A4": dict(gL=4, gR=4, hT=4, Ny=16),          # convention A at P = 4 (W = 2, 4)
        "B0": dict(gL=8, gR=8, hT=4, Ny=16), "B1": dict(gL=16, gR=16, hT=8, Ny=32)}
ROUTE_CK = {"B0": "", "B1": "_100B"}                                                         # EXP-100 route checkpoints (B1 = merged)
def check(nm, ok, det=""):
    print(f"{nm:84s} {'PASS' if ok else 'FAIL'}  {det}", flush=True)
    if not ok: FAIL.append(nm)
import sigma3d as S3, exp081c_numerics as C
def build(W, g):                                       # exp085c_run.build with the geometry as arguments (same calls, same order)
    gL, gR, hT, Ny = g["gL"], g["gR"], g["hT"], g["Ny"]; Lx, Lt = gL + W + gR, 2 * hT; x0 = gL
    lowrank = True                                     # every checkpoint in play carries "ranks" (EXP-081d / EXP-100 routes are low-rank)
    S = S3.Strip3D(Lx, Lt, Ny, list(range(x0, x0 + W)), hT - 1, s_cut=3.0); U = C.install(S, refine="auto", lowrank=lowrank, rank_drop=0)
    return S, U, lowrank
def pieces(S):                                         # VERBATIM from exp085c_run.pieces
    Ny, N = S.Ny, S.N
    d = C.coincident_dn_c(S); B1 = S.B1(); sig = np.linalg.solve(B1[0], 2 * d)              # sigdot: production path (phase C)
    G0 = np.array([sl.G0 for sl in S.sl], dtype=complex); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
    Lam = (A * G0).sum(axis=0).sum(axis=1) / Ny                                               # rowsum((1/Ny) sum_k A_k o G_k)
    M = np.zeros_like(G0); S.conv_into(M, A, G0, 1.0 / Ny)                                    # M_k = (1/Ny) sum_q A_q o G_(k-q)
    term1 = sum(np.einsum("ij,ji->i", G0[k] @ M[k], G0[k]) for k in range(Ny)) / Ny
    cA = -4 * term1 + 2 * (B1[0] @ Lam); Tz = -4 * term1                                     # T(z) = -4 term1 (tadpole)
    return dict(d=d, B1=B1, sig=sig, Lam=Lam, term1=term1, cA=cA, Tz=Tz, G0=G0, M=M)
def record(W, g):
    S, U, lr = build(W, g); Ny, Lt = S.Ny, S.Lt; pc = pieces(S)
    Tsad_prod = C.saddle_term_c(S, pc["B1"]); Tsad_mine = Ny * float(np.real(np.sum(pc["Tz"] * pc["sig"])))
    check(f"W{W} {g}: T_sad (term1 path) == saddle_term_c to 1e-10 rel", abs(Tsad_mine - Tsad_prod) <= 1e-10 * abs(Tsad_prod), f"{Tsad_mine!r} vs {Tsad_prod!r}")
    def identity_gap(sig):
        lhs = 0.5 * Tsad_prod; rhs = 0.5 * Ny * float(np.real(np.sum(pc["cA"] * sig))) - 2 * Ny * float(np.real(np.sum(pc["Lam"] * pc["d"])))
        return abs(lhs - rhs), lhs
    gap, lhs = identity_gap(pc["sig"])
    check(f"W{W}: identity KA 1/2 T_sad == 1/2 Sum c_A sigdot - 2 Ny Sum Lambda d (1e-12 rel)", gap <= 1e-12 * abs(lhs), f"gap {gap:.1e}")
    # amendment 1 (notes/EXP-100d_registration.md section 7): the plant is placed where it has impact, at z* = argmax |c_A sigdot|, and
    # scaled so its predicted gap is 1e3 x the tolerance (1e-9 |lhs|); it must FIRE and match its prediction within 10 %.
    # (The run-1 plant, sigdot[18] x (1 + 1e-6), was a fixed index from exp085c: at B1 it sits at the x-wall, 15 sites from the strip.)
    w = np.abs(pc["cA"] * pc["sig"]); zs = int(np.argmax(w)); pred = 1e-9 * abs(lhs); eps = pred / (0.5 * Ny * float(w[zs]))
    sp = pc["sig"].copy(); sp[zs] *= (1 + eps); gp, _ = identity_gap(sp)
    check(f"W{W}: identity KA planted break sigdot[z*={zs}] x (1+{eps:.1e}) must FAIL (gap > 1e-12 |lhs|)", gp > 1e-12 * abs(lhs), f"gap {gp:.2e}")
    check(f"W{W}: planted break matches its predicted gap {pred:.2e} within 10 %", abs(gp - pred) <= 0.1 * pred, f"ratio {gp / pred:.4f}")
    check(f"W{W}: plant is small (eps <= 1e-3)", eps <= 1e-3, f"eps {eps:.1e}")
    Sig3D = float(np.real(Ny * np.sum(pc["sig"])))
    rec = dict(W=W, P=P, Ny=Ny, Lx=S.Lx, Lt=Lt, cutx=list(S.cutx), tcut=S.tcut, geometry=g,
               X_cA=0.5 * Ny * float(np.real(np.sum(pc["cA"] * pc["sig"]))),            # 1/2 Sum_3D c_A sigdot  (S units)
               X_Lam=-2 * Ny * float(np.real(np.sum(pc["Lam"] * pc["d"]))),              # -2 Sum_3D Lambda d      (S units)
               Tsad=Tsad_prod, Sigma3D=Sig3D, cuspis_081e=os.environ.get("CUSPIS_081E"), sumabsLam=float(np.sum(np.abs(pc["Lam"]))), cA=[float(v) for v in pc["cA"].real],
               imag_max=float(max(np.abs(pc["cA"].imag).max(), np.abs(pc["Lam"].imag).max())), sec=time.time() - T0)
    return rec
mode = sys.argv[1]
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"):
    print("REFUSE: CUSPIS_081E / CUSPIS_087 set (the routes ran with both unset)"); sys.exit(2)

if mode == "KA":
    for W, nm in ((2, "A2"), (4, "A4")):
        rec = record(W, GEOS[nm]); ref = json.load(open(os.path.join(D, "exp085c", f"G_W{W}P4.json")))
        for key in ("X_cA", "X_Lam", "Tsad", "Sigma3D", "cA"):
            check(f"KA convention-A W{W}P4: {key} == stored exp085c G_W{W}P4.json (bitwise)", rec[key] == ref[key],
                  f"{rec[key]!r}" if key != "cA" else f"{len(rec[key])} entries")
    sys.exit(1 if FAIL else 0)

if mode == "GEOM":
    W, G = int(sys.argv[2]), sys.argv[3]; g = GEOS[G]; f = os.path.join(OUT, f"G_W{W}_{G}.json")
    if os.path.exists(f): print(f"REFUSE: {f} exists"); sys.exit(2)
    ck = os.path.join(D, f"sigma_W{W}_P4_box4_c2_cp12_sc3.0_dd0_gL{g['gL']}_gR{g['gR']}_hT{g['hT']}_Ny{g['Ny']}{ROUTE_CK[G]}_ckpt.json")
    rec = record(W, g); stored = json.load(open(ck))["tsad"]
    check(f"GEOM W{W} {G}: saddle_term_c == the EXP-100 route's stored tsad (bitwise)", rec["Tsad"] == stored, f"{rec['Tsad']!r} vs {stored!r}")
    f1 = os.path.join(OUT, f"G_W{W}_{G}_run1.json")                       # amendment 1: determinism against the kept run-1 record
    if os.path.exists(f1):
        r1 = json.load(open(f1))
        for key in ("X_cA", "X_Lam", "Tsad", "Sigma3D", "cA"): check(f"GEOM W{W} {G}: {key} == run-1 record (bitwise, determinism)", rec[key] == r1[key])
    rec["failed"] = len(FAIL); tmp = f + ".tmp"; json.dump(rec, open(tmp, "w"), indent=1); os.replace(tmp, f)
    print(f"GEOM W{W} {G} written ({time.time()-T0:.0f}s); max imag {rec['imag_max']:.1e}", flush=True); sys.exit(1 if FAIL else 0)

# ----------------------------------------------------------------- reading (registered: notes/EXP-100d_registration.md section 3)
TAU = 0.01; HALF = 0.5
def pair(X, a=2, b=4, Ny=None): return -(X[a] - X[b]) / Ny / (1 / a - 1 / b)
def reading(dk, dY):
    """dk, dY: {"B0": .., "B1": ..} in dk units. Returns the registered quantities and band."""
    dc = {G: dk[G] - dY[G] for G in dk}
    DB = (dk["B1"] - dk["B0"]) / dk["B1"]                                      # raw Delta_B (EXP-100 part B)
    Dp = (dc["B1"] - dc["B0"]) / dk["B1"]                                      # PRIMARY: corrected change, raw denominator
    rho = Dp / DB                                                              # residual fraction of the raw shift
    Ds = (dc["B1"] - dc["B0"]) / dc["B1"] if dc["B1"] != 0 else float("nan")  # SECONDARY (self-normalised; conditioning flag)
    illc = abs(dc["B1"]) < 0.25 * abs(dk["B1"])
    band = ("EXPLAINS: the IR bias is the counterterm's box integral" if abs(Dp) <= TAU else
            "PARTLY EXPLAINS" if abs(rho) <= HALF else "ELSEWHERE: the bias is not the counterterm's box integral")
    return dict(dk_corr=dc, Delta_B=DB, Delta_corr=Dp, rho=rho, overshoot=rho < 0, Delta_self=Ds, ill_conditioned=illc, band=band)
def convA_controls():
    ref = json.load(open(os.path.join(D, "exp085c", "result.json"))); B = json.load(open(os.path.join(D, "exp100_B.json")))
    XA = {2: json.load(open(os.path.join(D, "exp085c", "G_W2P4.json")))["X_cA"], 4: json.load(open(os.path.join(D, "exp085c", "G_W4P4.json")))["X_cA"]}
    dYA = pair(XA, Ny=16); dkA = B["convA_k1"]["dk"]
    check("KAN-Y: dY at convention A / kappa_A(1) == stored exp085c Y(1) (1e-12 rel)", abs(dYA / KAPPA_A1 - ref["Y"]["1"]) <= 1e-12 * abs(ref["Y"]["1"]), f"{dYA / KAPPA_A1!r} vs {ref['Y']['1']!r}")
    check("KAN-corr: (dk - dY) at convention A / kappa_A(1) == stored R_corr^A(1) (1e-12 rel)", abs((dkA - dYA) / KAPPA_A1 - ref["RA1"]["1"]) <= 1e-12 * abs(ref["RA1"]["1"]), f"{(dkA - dYA) / KAPPA_A1!r} vs {ref['RA1']['1']!r}")
    return B
def selftests(dk, dY):
    r0 = reading(dk, {G: 0.0 for G in dk})
    check("zero control: dY x 0 reproduces the raw Delta_B (exp100_B.json), bitwise", r0["Delta_corr"] == r0["Delta_B"], f"{r0['Delta_corr']!r}")
    dYp = dict(dY); dYp["B1"] = 1.02 * dY["B1"]; rp = reading(dk, dYp)
    pred = ((dk["B1"] - 1.02 * dY["B1"]) - (dk["B0"] - dY["B0"])) / dk["B1"]
    check("plant: c_A x 1.02 at B1 (dY(B1) x 1.02) moves Delta_corr to its prediction (1e-12 abs)", abs(rp["Delta_corr"] - pred) <= 1e-12, f"{rp['Delta_corr'] - pred:+.1e}")
    check("plant moves Delta_corr at all (a plant that cannot fail is not a plant)", rp["Delta_corr"] != reading(dk, dY)["Delta_corr"] or dY["B1"] == 0)
    syn = {"EXPLAINS: the IR bias is the counterterm's box integral": ({"B0": 1.0, "B1": 1.6}, {"B0": 0.5, "B1": 1.1}),
           "PARTLY EXPLAINS": ({"B0": 1.0, "B1": 1.6}, {"B0": 0.5, "B1": 0.9}),
           "ELSEWHERE: the bias is not the counterterm's box integral": ({"B0": 1.0, "B1": 1.6}, {"B0": 0.5, "B1": 0.55})}
    for want, (a, b) in syn.items(): check(f"band self-test -> {want[:30]}", reading(a, b)["band"] == want, reading(a, b)["band"][:30])

if mode == "DRY":
    B = convA_controls(); dk = {G: B["dk"][G]["value"] for G in ("B0", "B1")}
    selftests(dk, {"B0": 0.0123, "B1": 0.0456})                                # synthetic dY only: no B0/B1 counterterm exists yet
    print("DRY: " + ("all controls PASS" if not FAIL else f"FAILED {FAIL}")); sys.exit(1 if FAIL else 0)

if mode == "READ":
    B = convA_controls(); dk = {G: B["dk"][G]["value"] for G in ("B0", "B1")}
    Gr = {(W, G): json.load(open(os.path.join(OUT, f"G_W{W}_{G}.json"))) for W in (2, 4) for G in ("B0", "B1")}
    for (W, G), r in Gr.items(): check(f"GEOM file W{W} {G}: its own checks passed and CUSPIS flags unset", r["failed"] == 0 and r["cuspis_081e"] is None)
    dY = {G: pair({W: Gr[(W, G)]["X_cA"] for W in (2, 4)}, Ny=GEOS[G]["Ny"]) for G in ("B0", "B1")}
    selftests(dk, dY); r = reading(dk, dY)
    for G in ("B0", "B1"):
        print(f"{G}: dk {dk[G]:+.9f}  dY_A {dY[G]:+.9f}  dk_corr {r['dk_corr'][G]:+.9f}  R_D {dk[G]/KFREE:.6f}  R_D,corr {r['dk_corr'][G]/KFREE:.6f}", flush=True)
    print(f"raw Delta_B {r['Delta_B']:+.6f}; PRIMARY Delta_corr = [dk_corr(B1) - dk_corr(B0)]/dk(B1) = {r['Delta_corr']:+.6f}; rho = Delta_corr/Delta_B = {r['rho']:+.4f}"
          f"{' (OVERSHOOT: sign reversed)' if r['overshoot'] else ''}", flush=True)
    print(f"secondary (self-normalised) [dk_corr(B1) - dk_corr(B0)]/dk_corr(B1) = {r['Delta_self']:+.6f}{'  ILL-CONDITIONED (|dk_corr(B1)| < 0.25 |dk(B1)|), descriptive only' if r['ill_conditioned'] else ''}", flush=True)
    print(f"READING: {r['band']}" + ("" if not FAIL else "  -- BUT CONTROLS FAILED: reading void"), flush=True)
    out = dict(registration="notes/EXP-100d_registration.md", dk=dk, dY_A=dY, **{k: v for k, v in r.items()}, tau=TAU, half=HALF,
               R_D={G: dk[G] / KFREE for G in dk}, R_D_corr={G: r["dk_corr"][G] / KFREE for G in dk}, failed=FAIL)
    json.dump(out, open(os.path.join(D, "exp100d.json"), "w"), indent=1, default=float); sys.exit(1 if FAIL else 0)
