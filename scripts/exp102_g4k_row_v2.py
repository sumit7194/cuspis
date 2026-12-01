"""EXP-102 G4-K production row v2 (G4-K.5d): a COPY of exp102_g4k_row.py at 9b2b728 + --reverse / --only S / --tag T (ORDER and OUTPUT LOCATION only;
no change to any node computation, path, tolerance or gate). A copy so that the running W2 row's script is never edited.
EXP-102 G4-K production row (registrations G4-K.2a-c, G4-K.3, G4-K.4; Bridge GO for the L64 row): full-torus R2 pieces per C-line node.
Per (L, W, node s): every sector class k (multiplicity m_k; k6 symmetry) -> F_k = Sum_{m 32 Ritz} [log|1+lam| - Re lam] (seeded ARPACK v0),
the per-Ritz-value float floor E_k (G4-K.3), exact TrM (A8 LR tau) and TB_node (A8). One JSON per node (resumable; a line extends by adding panels).
Self-check (G4-K.3): m 64 on sectors 0 / 1 / Ny/4 at the nodes nearest s 3 / 6 / 9 and the last node. PAUSE (never kill): on a self-check FAIL,
a non-finite F, or an ARPACK failure, write PAUSE_<L>_<W>.txt and exit 3 at the node boundary.
  RUN L W seg... : e.g. RUN 64 2 0 0.5 1.5 3 6 9        READ L W seg... : C-line sums, both R2 forms, E_float criterion   [model: Opus 5.5]"""
import sys, os, json, time, resource, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); _a = sys.argv[1:]; sys.argv = [sys.argv[0], "NONE"]
exec(open(os.path.join(HERE, "exp102_g4_K1.py")).read())
src = open(os.path.join(HERE, "exp102_g4k_sumrule.py")).read(); exec(src[src.index("def TrM_node"):src.index("def chk(")])        # TrM_node verbatim (SR)
src = open(os.path.join(HERE, "exp102_g4k_sr_diag.py")).read(); exec(src[src.index("def TrM_conv"):src.index("L = 64; kern")])    # TrM_conv (G4-K.6: converged inner_path)
exec(open(os.path.join(HERE, "exp102_g2w.py")).read().split("mode = sys.argv[1]")[0])                                     # A8 LR verbatim
u_ = np.finfo(float).eps / 2; rss = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 30
def Ek(lam, s):
    nx = float(np.max(np.abs(lam))); r = u_ * nx / np.abs(1 + lam)
    return float(np.sum(np.where(r <= 0.1, r, abs(np.log(u_ * nx)) + 20 * s)))
rev = "--reverse" in _a; _a = [x for x in _a if x != "--reverse"]                                     # G4-K.5d: walk the s-grid from the top
only = None; tag = None
if "--only" in _a: j = _a.index("--only"); only = float(_a[j + 1]); _a = _a[:j] + _a[j + 2:]                 # G4-K.5d: one node (reproducibility check)
if "--tag" in _a: j = _a.index("--tag"); tag = _a[j + 1]; _a = _a[:j] + _a[j + 2:]                          # G4-K.5d: output to g4k_row/L{L}_W{W}_{tag}
draw = None
if "--draw" in _a: j = _a.index("--draw"); draw = int(_a[j + 1]); _a = _a[:j] + _a[j + 2:]                  # G4-K.5e: RHO draw index
part = None
if "--part" in _a: j = _a.index("--part"); part = tuple(int(x) for x in _a[j + 1].split("/")); _a = _a[:j] + _a[j + 2:]       # --part i/n (G4-K.5c)
mode, L, W = _a[0], int(_a[1]), int(_a[2]); seg = tuple(float(x) for x in _a[3:]); cpts = 24
sys.path.insert(0, os.path.join(HERE, "..", "tools")); from runcfg import check                                    # config echo + assert (Bridge mechanism)
check(requested=dict(mode=_a[0], L=_a[1], W=_a[2], seg="/".join(_a[3:])), parsed=dict(mode=mode, L=L, W=W, seg="/".join(f"{x:g}" for x in seg), cpts=cpts, m=32, part="-" if part is None else f"{part[0]}/{part[1]}", reverse=rev, only=only, tag=tag, draw=draw), label=os.environ.get("RUN_LABEL", ""))
OUT = os.path.join(HERE, "exp081d_results", "exp102", "g4k_row", f"L{L}_W{W}" + (f"_{tag}" if tag else "")); os.makedirs(OUT, exist_ok=True)
nodes = X.cline_nodes(cpts, seg); Ny = L; C = sorted({cls(p, Ny) for p in range(Ny)}); mult = {c: sum(1 for p in range(Ny) if cls(p, Ny) == c) for c in C}
fn = lambda s: os.path.join(OUT, f"node_c{cpts}_s{s:.12f}.json")
if mode == "RUN":
    PROJ = {2: 1.24, 4: 4.07}[W]                                                         # min per node, packet projection (truncated line, cpts 24)
    chk_s = sorted({min(nodes, key=lambda nw: abs(nw[0] - t))[0] for t in (3.0, 6.0, 9.0) if t <= seg[-1]} | {nodes[-1][0]})
    K = KT(L, W); T = X.PTorus(L, L, W); lr = LR(L, W, K.kern, T); T0 = time.time(); done = 0
    mine = nodes if part is None else nodes[part[0]::part[1]]                               # interleaved subset: balances s across processes
    if only is not None: mine = [(s_, w_) for s_, w_ in nodes if abs(s_ - only) < 5e-5]; assert len(mine) == 1, f"--only {only}: {len(mine)} nodes match"
    if rev: mine = list(reversed(mine))
    for s, w in mine:
        if os.path.exists(os.path.join(OUT, "STOP_REQUESTED")): print("STOP_REQUESTED found: pausing at a node boundary (checkpointed)", flush=True); sys.exit(0)
        if os.path.exists(fn(s)): continue
        t = time.time(); K.set_beta(0.5 + 1j * s, path=True); rec = dict(s=s, w=w, L=L, W=W, cpts=cpts, sectors={}); pause = None
        try:
            for k in C:
                f, lam, nmv = K.F(k, 32, v0=vrand(L, s, k, 0).reshape(-1)); rec["sectors"][str(k)] = dict(F=f, E=Ek(lam, s), mv=nmv, lam_re=lam.real.tolist(), lam_im=lam.imag.tolist())
                if not np.isfinite(f): pause = f"non-finite F at s {s} k {k}"; break
            if pause is None and s in chk_s:
                for k in (0, 1, L // 4):
                    f64, l64, _ = K.F(cls(k, Ny), 64, v0=vrand(L, s, cls(k, Ny), 0).reshape(-1)); r32 = rec["sectors"][str(cls(k, Ny))]
                    tol = r32["E"] + Ek(l64, s); d = abs(f64 - r32["F"]); rec.setdefault("selfcheck", []).append(dict(k=k, d=d, tol=tol, ok=bool(d <= tol)))
                    if d > tol: pause = f"self-check FAIL at s {s} k {k}: |F64 - F32| {d:.2e} > {tol:.2e}"
        except Exception as ex: pause = f"ARPACK / numeric failure at s {s}: {ex!r}"
        if pause is not None:
            open(os.path.join(OUT, f"PAUSE_{L}_{W}.txt"), "w").write(pause + "\n"); print("PAUSE: " + pause, flush=True); sys.exit(3)
        rec["TrM"] = float(np.real(TrM_conv(lr, T, s))); rec["TB"] = float(lr.TB_node(s)); rec["sec"] = time.time() - t
        json.dump(rec, open(fn(s) + ".tmp", "w")); os.replace(fn(s) + ".tmp", fn(s)); done += 1
        Fs = sum(mult[int(k)] * v["F"] for k, v in rec["sectors"].items())
        print(f"[{(time.time() - T0) / 60:7.1f} min] L{L} W{W} s {s:8.4f}: F {Fs:+.6e}  TrM {rec['TrM']:+.6e}  TB {rec['TB']:+.6e}  mv max {max(v['mv'] for v in rec['sectors'].values())}  "
              f"node {rec['sec'] / 60:.2f} min (proj {PROJ:.2f}, x{rec['sec'] / 60 / PROJ:.2f}){'  selfcheck ' + str([round(c['d'] / c['tol'], 3) for c in rec['selfcheck']]) if 'selfcheck' in rec else ''}  RSS {rss():.2f} GiB", flush=True)
    print(f"ROW DONE L{L} W{W}: {done} nodes this run", flush=True)
if mode == "EINPUT":                                                                    # G4-K.7
    K = KT(L, W); T = K.T; kap = {}
    for s, w in nodes:
        b = 0.5 + 1j * s
        pn = path_nodes(b, 0.125 if s <= 12 else 0.5) if s >= 1.5 else [(ui * b, (1 - ui) * b, 0) for ui in 0.5 * (leggauss(40)[0] + 1)] + [(b + ui * (1 - b), 1 - ui * (1 - b), 0) for ui in 0.5 * (leggauss(40)[0] + 1)]
        mx = 0.0
        for a1, a2, _ in pn:
            for a in (a1, a2):
                z = np.exp(2j * np.pi * a)
                for c in C:
                    Ci = np.linalg.inv(T.sl[c].C(z)); mx = max(mx, np.linalg.cond(Ci + T.sl[c].M))
        kap[s] = mx
    pick = sorted(kap, key=lambda q: -kap[q])[:3]
    if W == 4: pick.append(min((s for s, _ in nodes), key=lambda q: abs(q - 9.0)))
    print(f"EINPUT L{L} W{W}: nodes by kappa {[(round(q, 4), f'{kap[q]:.1e}') for q in pick]}", flush=True)
    M0 = {c: T.sl[c].M.copy() for c in C}; out = []
    for i, s in enumerate(pick):
        K.set_beta(0.5 + 1j * s, path=True); F0 = sum(mult[c] * K.F(c, 32, v0=vrand(L, s, c, 0).reshape(-1))[0] for c in C)
        for d in range(3):
            r = np.random.default_rng([L, W, i, d])
            for c in C:
                xi = r.uniform(-1, 1, M0[c].shape); xi = 0.5 * (xi + xi.T); T.sl[c].M = M0[c] * (1 + 2 * u_ * xi)
            K.set_beta(0.5 + 1j * s, path=True); Fp = sum(mult[c] * K.F(c, 32, v0=vrand(L, s, c, 0).reshape(-1))[0] for c in C)
            for c in C: T.sl[c].M = M0[c].copy()
            out.append(dict(s=s, draw=d, kappa=kap[s], F0=F0, Fp=Fp, rel=abs(Fp - F0) / abs(F0)))
            print(f"   s {s:.4f} draw {d}: |dF| / |F| {abs(Fp - F0) / abs(F0):.2e} (kappa {kap[s]:.1e})", flush=True)
    json.dump(dict(pick=pick, kappa={str(k_): v for k_, v in kap.items()}, draws=out, rho=max(o["rel"] for o in out)), open(os.path.join(OUT, "EINPUT.json"), "w"), indent=1)
    print(f"EINPUT L{L} W{W}: rho {max(o['rel'] for o in out):.2e}", flush=True)
if mode == "EINPUT2":                                                                   # G4-K.7b (post-result, Bridge ruling a): impact-weighted, per panel
    recs = {r["s"]: r for r in (json.load(open(fn(s))) for s, _ in nodes if os.path.exists(fn(s)))}; assert len(recs) == len(nodes), "row incomplete"
    K = KT(L, W); T = K.T; Fn = {s: sum(mult[int(k)] * v["F"] for k, v in recs[s]["sectors"].items()) for s in recs}
    def kappa(s):
        b = 0.5 + 1j * s
        pn = path_nodes(b, 0.125 if s <= 12 else 0.5) if s >= 1.5 else [(ui * b, (1 - ui) * b, 0) for ui in 0.5 * (leggauss(40)[0] + 1)] + [(b + ui * (1 - b), 1 - ui * (1 - b), 0) for ui in 0.5 * (leggauss(40)[0] + 1)]
        return max(np.linalg.cond(np.linalg.inv(T.sl[c].C(np.exp(2j * np.pi * a))) + T.sl[c].M) for a1, a2, _ in pn for a in (a1, a2) for c in C)
    M0 = {c: T.sl[c].M.copy() for c in C}; panels = []
    for lo, hi in zip(seg[:-1], seg[1:]):
        pn_nodes = [(s, w) for s, w in nodes if lo <= s < hi or (hi == seg[-1] and s == hi)]
        imp = {s: w * abs(Fn[s]) * kappa(s) for s, w in pn_nodes}; s0 = max(imp, key=imp.get); rel = []
        K.set_beta(0.5 + 1j * s0, path=True); F0 = sum(mult[c] * K.F(c, 32, v0=vrand(L, s0, c, 0).reshape(-1))[0] for c in C)
        for d in range(3):
            r = np.random.default_rng([L, W, int(lo * 1000), d, 11])
            for c in C:
                xi = r.uniform(-1, 1, M0[c].shape); xi = 0.5 * (xi + xi.T); T.sl[c].M = M0[c] * (1 + 2 * u_ * xi)
            K.set_beta(0.5 + 1j * s0, path=True); Fp = sum(mult[c] * K.F(c, 32, v0=vrand(L, s0, c, 0).reshape(-1))[0] for c in C)
            for c in C: T.sl[c].M = M0[c].copy()
            rel.append(abs(Fp - F0) / abs(F0))
        hw = 0.5 * sum(w * abs(Fn[s]) for s, w in pn_nodes); panels.append(dict(lo=lo, hi=hi, s0=s0, impact=imp[s0], rho=max(rel), rels=rel, half_wF=hw, contrib=max(rel) * hw))
        print(f"   panel [{lo}, {hi}]: node s {s0:.4f} (max w|F| kappa {imp[s0]:.1e}); rho {max(rel):.2e} (draws {[f'{x:.1e}' for x in rel]}); 1/2 Sum w|F| {hw:.2e}; contribution {max(rel) * hw:.2e}", flush=True)
    Ein = sum(p_["contrib"] for p_ in panels); json.dump(dict(panels=panels, E_input=Ein), open(os.path.join(OUT, "EINPUT2.json"), "w"), indent=1)
    print(f"EINPUT2 L{L} W{W}: E_input = {Ein:.3e}", flush=True)
if mode == "RHO":                                                                       # G4-K.5e: input-rounding sensitivity at one node, one draw
    assert only is not None and draw is not None, "RHO needs --only S and --draw d"
    sel = [(s_, w_) for s_, w_ in nodes if abs(s_ - only) < 5e-5]; assert len(sel) == 1; s0 = sel[0][0]
    K = KT(L, W); T = K.T; r = np.random.default_rng([L, W, int(round(s0 * 1e6)), draw, 13]); t = time.time()
    for c in C:
        xi = r.uniform(-1, 1, T.sl[c].M.shape); xi = 0.5 * (xi + xi.T); T.sl[c].M = T.sl[c].M * (1 + 2 * u_ * xi)
    K.set_beta(0.5 + 1j * s0, path=True); Fp = sum(mult[c] * K.F(c, 32, v0=vrand(L, s0, c, 0).reshape(-1))[0] for c in C)
    json.dump(dict(s=s0, draw=draw, Fp=Fp, sec=time.time() - t), open(os.path.join(OUT, f"rho_s{s0:.12f}_d{draw}.json"), "w"), indent=1)
    print(f"RHO L{L} W{W} s {s0:.12f} draw {draw}: F_perturbed {Fp:+.15e} ({(time.time() - t) / 60:.1f} min, RSS {rss():.2f} GiB)", flush=True)
if mode == "READ":
    recs = [json.load(open(fn(s))) for s, _ in nodes if os.path.exists(fn(s))]; assert len(recs) == len(nodes), f"{len(recs)} of {len(nodes)} nodes present"
    F = lambda r: sum(mult[int(k)] * v["F"] for k, v in r["sectors"].items()); E = lambda r: sum(mult[int(k)] * v["E"] for k, v in r["sectors"].items())
    import exp102_sums as SUMS                                                        # the shared, unnormalised-by-construction sums (Bridge mechanism)
    R2a, R2b, CTB, CTrM, Ef, cancel = SUMS.R2_forms(recs, mult); srl, _ = SUMS.sum_rule_flag(R2a, R2b)
    print(f"   cancellation factor Sum w|F| / |Sum w F| = {cancel:.2f}", flush=True)
    print(f"   sum-rule consistency on this line |R2a - R2b| / |R2a| = {srl:.1e} -> {'OK' if srl <= 1e-8 else 'FLAG: normalisation or sum-rule problem (SRc tol 1e-8)'}", flush=True)
    ei2 = os.path.join(OUT, "EINPUT2.json"); ei = os.path.join(OUT, "EINPUT.json")
    Ein = json.load(open(ei2))["E_input"] if os.path.exists(ei2) else float("nan")                       # G4-K.7b rule (the registered G4-K.7 value is reported below)
    if os.path.exists(ei): print(f"   (registered G4-K.7 E_input, FAILED rule, for the record: {json.load(open(ei))['rho'] * 0.5 * sum(r['w'] * abs(F(r)) for r in recs):.2e})", flush=True)
    last = [r for r in recs if r["s"] >= seg[-2]]; lastp = 0.5 * abs(sum(r["w"] * F(r) for r in last))
    print(f"L{L} W{W} line {seg} cpts {cpts} (unnormalised; / Ny {R2a / Ny:+.12e}): R2 = 1/2 C[g - TrM] = {R2a:+.12e};  Term B + 1/2 C[g] = {R2b:+.12e} (diff {R2a - R2b:+.2e} = 1/2 C[TrM] + C[TB] on this line {0.5 * CTrM + CTB:+.2e})", flush=True)
    tot = Ef + Ein + lastp
    print(f"   E_float {Ef:.2e}; E_input {Ein:.2e}; last-panel |1/2 C| {lastp:.2e} (remainder proxy); criterion (G4-K.7) E_float + E_input + last <= 2e-6 |R2|: {tot / abs(R2a):.2e} -> {'PASS' if tot <= 2e-6 * abs(R2a) else 'FAIL (or E_input missing)'}", flush=True)
