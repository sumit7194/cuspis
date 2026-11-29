"""EXP-102 A4h(a) (registration A4h, 9f03051): float64 cancellation in the B0W4 [6, 9] panel of C[Tr M].
EXACT low-rank reformulation of exp102_core.inner_path's Tr M (h 0.125, cpts 10, run-4 relaxed pole set):
  G_p(a) = G0_p - U_p K_p(a) U_p^T (U_p = A_p, 160 x 8); tau_k(X, Y) = Tr(Ainv_k (X o Y)); Tr M = (1/Ny) [Sum_pts coef val(a1, a2) + tails], the G0 o G0 part
  cancelling B1 analytically. val = -Sum_p sum(K_p(a1) o Lam_p) - Sum_q sum(K_q(a2) o Lam_q) + Sum_pq vec(K_p(a1))^T Tt_pq vec(K_q(a2)),
  Lam_p = Sum_q U_p^T (Ainv_{p+q}^T o G0_q) U_p,  Tt_pq[(ab),(cd)] = Sum_ij U_p[i,a] U_q[i,c] Ainv_{p+q}[j,i] U_p[j,b] U_q[j,d].
  tail (sector p, pole j): 4 f_j [tsum(RK+, beta - i s_j) - tsum(RK-, beta + i s_j)], tsum(RK, b) = -sum(RK o Lam_p) + Sum_q vec(RK)^T Tt_pq vec(K_q(b)).
  Sectors p and Ny - p are identical slices, so everything is summed onto the 9 classes.
Modes:  CTRL  float64 low-rank == run-4 per-node Tr M (<= 1e-8 rel) at the 12 [6, 9] nodes; cancellation ratios; the plant's (impact) choice and prediction
        PROBE one node in HP (python-flint acb) at 200 and 256 bits (HP noise; wall time)
        PANEL the 12 nodes in HP at 200 bits, unplanted and planted; the reading.        [model: Opus 5.5]"""
import sys, os, json, glob, time, numpy as np
from numpy.polynomial.legendre import leggauss
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
mode = sys.argv[1]; _a = sys.argv; sys.argv = [sys.argv[0]]
exec(open(os.path.join(HERE, "exp102_a43.py")).read().split("S = S3.Strip3D")[0]); sys.argv = _a          # relaxed_s
D = os.path.join(HERE, "exp081d_results", "exp102"); TARGET = 14.54823745457646; H, CP = 0.125, 10
S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=np.inf)
for sl in S.sl:
    sl.s = relaxed_s(sl); sl.Rp = [sl.residue_K(1j * x, rad=1e-3, M=64) for x in sl.s]; sl.Rm = [sl.residue_K(-1j * x, rad=1e-3, M=64) for x in sl.s]
Ny = S.Ny; B1 = S.B1(); assert np.max(np.abs(B1.imag)) < 1e-12 * np.max(np.abs(B1))
Ainv = np.array([np.linalg.inv(B1[k].real) for k in range(Ny)]); cls = [min(p, Ny - p) for p in range(Ny)]; C9 = sorted(set(cls))
U = {c: S.sl[c].A for c in C9}; G0 = {c: S.sl[c].G0 for c in C9}; Mc = {c: S.sl[c].M for c in C9}
recs = sorted([r for f in glob.glob(os.path.join(D, "g1r4", "n_*.json")) for r in json.load(open(f))], key=lambda r: r["s"])
P69 = [r for r in recs if 6.0 <= r["s"] < 9.0]; assert len(P69) == 12
CTOT4 = sum(r["w"] * r["trM"] for r in recs)

def precompute(dot, perm):
    """Lam[c] and Tt[(c, d)] summed over the sector classes; dot(Uv, Ainv^T-weighted) supplied per arithmetic."""
    Lam = {c: 0 for c in C9}; Tt = {}
    for p in range(Ny):
        for q in range(Ny):
            k = (p + q) % Ny; cp, cq = cls[p], cls[q]
            Lam[cp] = Lam[cp] + dot("lam", cp, cq, k)
            Tt[(cp, cq)] = Tt.get((cp, cq), 0) + perm(dot("T", cp, cq, k))
    return Lam, Tt
def f64_dot(kind, cp, cq, k):
    if kind == "lam": return U[cp].T @ (Ainv[k].T * G0[cq]) @ U[cp]
    V = (U[cp][:, :, None] * U[cq][:, None, :]).reshape(-1, 64); return V.T @ Ainv[k].T @ V
def f64_perm(T): return T.reshape(8, 8, 8, 8).transpose(0, 2, 1, 3).reshape(64, 64)       # T[(a,c),(b,d)] -> Tt[(a,b),(c,d)]
def path_points(beta):
    x, w = leggauss(CP); u = 0.5 * (x + 1); wu = 0.5 * w; yb = beta.imag; pts = []
    legs1 = [(0.0, 0.25), (0.25, 0.25 + 1j * yb), (0.25 + 1j * yb, beta)]; legs2 = [(beta, 0.75 + 1j * yb), (0.75 + 1j * yb, 0.75), (0.75, 1.0)]
    for legs, piece in ((legs1, 1), (legs2, 2)):
        for p, q in legs:
            m = max(1, int(np.ceil(abs(q - p) / H)))
            for kk in range(m):
                lo = p + (q - p) * kk / m; hi = p + (q - p) * (kk + 1) / m
                for ui, wi in zip(u, wu):
                    a1 = lo + ui * (hi - lo); pts.append((a1, beta - a1 if piece == 1 else 1 + beta - a1, 2 * wi * (hi - lo)))
    return pts
def poles_f64(): return {c: (S.sl[c].s, S.sl[c].Rp, S.sl[c].Rm) for c in C9}

def trM_f64(beta, Lam, Tt, PL, terms=None):
    """float64 low-rank Tr M; terms (list) collects each point's and each tail term's |contribution|."""
    K = lambda c, a: S.sl[c].K(a); tot = 0j
    for a1, a2, cf in path_points(beta):
        K1 = {c: K(c, a1) for c in C9}; K2 = {c: K(c, a2) for c in C9}
        v = -sum(np.sum(K1[c] * Lam[c]) + np.sum(K2[c] * Lam[c]) for c in C9)
        v += sum(K1[c].reshape(64) @ Tt[(c, d)] @ K2[d].reshape(64) for c in C9 for d in C9)
        tot += cf * v
        if terms is not None: terms.append(abs(cf * v) / Ny)
    tails = {}
    for c in C9:
        s, Rp, Rm = PL[c]
        for j, sj in enumerate(s):
            f = 2j * np.pi / np.expm1(2 * np.pi * sj); Km = {d: K(d, beta - 1j * sj) for d in C9}; Kp = {d: K(d, beta + 1j * sj) for d in C9}
            ts = lambda RK, Kd: -np.sum(RK * Lam[c]) + sum(RK.reshape(64) @ Tt[(c, d)] @ Kd[d].reshape(64) for d in C9)
            tp, tm = 4 * f * ts(Rp[j], Km), -4 * f * ts(Rm[j], Kp); tails[(c, j, "+")] = tp / Ny; tails[(c, j, "-")] = tm / Ny; tot += tp + tm
            if terms is not None: terms += [abs(tp) / Ny, abs(tm) / Ny]
    return tot / Ny, tails

if mode == "CTRL":
    t0 = time.time(); Lam, Tt = precompute(f64_dot, f64_perm); print(f"precompute (float64) {time.time() - t0:.1f} s", flush=True)
    PL = poles_f64(); out = []; FAIL = []; tailw = {}
    for r in P69:
        terms = []; t = time.time(); v, tails = trM_f64(0.5 + 1j * r["s"], Lam, Tt, PL, terms); e = abs(v.real - r["trM"]) / abs(r["trM"])
        for k_, x in tails.items(): tailw[k_] = tailw.get(k_, 0) + r["w"] * x.real
        mx, sm = max(terms) / abs(v), sum(terms) / abs(v)
        out.append(dict(s=r["s"], w=r["w"], lowrank=v.real, run4=r["trM"], rel=e, max_ratio=mx, sum_ratio=sm, eps_bound_abs_weighted=r["w"] * sum(terms) * 2.2e-16))
        print(f"s {r['s']:.4f}: low-rank {v.real:+.12e}  run 4 {r['trM']:+.12e}  rel {e:.1e} | cancellation max|term|/|TrM| {mx:.1e}, Sum|term|/|TrM| {sm:.1e}"
              f" -> eps x Sum|term| x w = {out[-1]['eps_bound_abs_weighted']:.1e} abs ({time.time() - t:.0f} s)", flush=True)
        if e > 1e-8: FAIL.append(r["s"])
    best = max(tailw, key=lambda k_: abs(tailw[k_])); pred = 1e-6 * tailw[best]
    print(f"A4h(a) control 1: float64 low-rank == run-4 per-node Tr M <= 1e-8 rel at all 12 nodes: {'PASS' if not FAIL else 'FAIL ' + str(FAIL)}", flush=True)
    print(f"plant (by impact): class {best[0]}, pole {best[1]} (s {S.sl[best[0]].s[best[1]]:.4f}), RK{best[2]} x (1 + 1e-6): panel tail contribution {tailw[best]:+.6e}; predicted panel shift {pred:+.3e}", flush=True)
    print(f"sum over nodes of eps x Sum|term| x w (a worst-case-ish float64 bound on the panel): {sum(o['eps_bound_abs_weighted'] for o in out):.1e} abs, vs the gap 8.0e-5", flush=True)
    json.dump(dict(nodes=out, failed=FAIL, plant=dict(cls=best[0], j=best[1], sign=best[2], contrib=tailw[best], pred=pred)), open(os.path.join(D, "A4h_a_ctrl.json"), "w"), indent=1)
    sys.exit(1 if FAIL else 0)

# ------------------------------------------------------------------ high precision (python-flint acb / arb)
from flint import arb, acb, arb_mat, acb_mat, ctx
import mpmath as mp
def hp_setup(prec):
    ctx.prec = prec; mp.mp.prec = prec + 20
    A_ = {k: arb_mat([[arb(float(x)) for x in row] for row in Ainv[k].T]) for k in range(Ny)}         # Ainv^T, exact float data
    U_ = {c: arb_mat([[arb(float(x)) for x in row] for row in U[c]]) for c in C9}
    G_ = {c: G0[c] for c in C9}
    V_ = {(c, d): arb_mat([[arb(float(U[c][i, a])) * arb(float(U[d][i, b])) for a in range(8) for b in range(8)] for i in range(U[c].shape[0])]) for c in C9 for d in C9}
    def dot(kind, cp, cq, k):
        if kind == "lam":
            Wm = arb_mat([[A_[k][i, j] * arb(float(G_[cq][i, j])) for j in range(Ainv.shape[1])] for i in range(Ainv.shape[1])])
            return U_[cp].transpose() * Wm * U_[cp]
        V = V_[(cp, cq)]; return V.transpose() * A_[k] * V
    def perm(T): return arb_mat([[T[(ab // 8) * 8 + cd // 8, (ab % 8) * 8 + cd % 8] for cd in range(64)] for ab in range(64)])
    Lam, Tt = {c: 0 for c in C9}, {}
    for p in range(Ny):                                                    # as precompute(), with class sums in arb
        for q in range(Ny):
            k = (p + q) % Ny; cp, cq = cls[p], cls[q]; L = dot("lam", cp, cq, k); T = perm(dot("T", cp, cq, k))
            Lam[cp] = L if isinstance(Lam[cp], int) else Lam[cp] + L
            Tt[(cp, cq)] = T if (cp, cq) not in Tt else Tt[(cp, cq)] + T
    Lam = {c: acb_mat(Lam[c]) for c in C9}; Tt = {cd: acb_mat(Tt[cd]) for cd in Tt}
    Mh = {c: [[arb(float(Mc[c][i, j])) for j in range(8)] for i in range(8)] for c in C9}
    def Kh(c, a):                                                          # K = (C^-1 + M)^-1, all in HP
        z = (2 * (a if isinstance(a, acb) else acb(complex(a)))).exp_pi_i(); rows = [[acb(Mh[c][i][j]) for j in range(8)] for i in range(8)]
        for j in range(4): rows[2 * j][2 * j + 1] += 1 / (-(z - 1)); rows[2 * j + 1][2 * j] += 1 / (-(1 / z - 1))
        return acb_mat(rows).inv()
    def det_z(c, z):
        Mm = mp.matrix([[mp.mpf(float(Mc[c][i, j])) for j in range(8)] for i in range(8)])
        for j in range(4): Mm[2 * j, 2 * j + 1] += 1 / (-(z - 1)); Mm[2 * j + 1, 2 * j] += 1 / (-(1 / z - 1))
        return mp.det(Mm)
    PL = {}
    for c in C9:                                                           # HP pole locations (findroot on det) and HP residues (contour r 1e-4, M 64)
        sh, Rp, Rm = [], [], []
        for sj in S.sl[c].s:
            z = mp.findroot(lambda zz: det_z(c, zz), mp.mpf(float(np.exp(-2 * np.pi * sj)))); s_hp = -mp.log(z) / (2 * mp.pi)
            s_a = acb(arb(mp.nstr(s_hp, int(prec * 0.3) + 5))); sh.append(s_a)
            def res(a0):
                r = arb("1e-4"); tot = acb_mat(8, 8)
                for t in range(64):
                    e = (acb(2 * t) / 64).exp_pi_i() * r; tot += Kh(c, a0 + e) * e
                return tot * (acb(1) / 64)
            Rp.append(res(acb(0, 1) * s_a)); Rm.append(res(-acb(0, 1) * s_a))
        PL[c] = (sh, Rp, Rm)
    return Lam, Tt, Kh, PL
def vec(Km): return acb_mat(64, 1, [Km[i, j] for i in range(8) for j in range(8)])
def ssum(A, B): return sum((A[i, j] * B[i, j] for i in range(8) for j in range(8)), acb(0))
def trM_hp(s, Lam, Tt, Kh, PL, plant=None):
    beta = acb(0.5, s); tot = acb(0)
    for a1, a2, cf in path_points(0.5 + 1j * s):
        K1 = {c: Kh(c, a1) for c in C9}; K2 = {c: Kh(c, a2) for c in C9}; v2 = {d: vec(K2[d]) for d in C9}
        v = acb(0)
        for c in C9: v -= ssum(K1[c], Lam[c]) + ssum(K2[c], Lam[c])
        for c in C9:
            v1t = vec(K1[c]).transpose()
            for d in C9: v += (v1t * (Tt[(c, d)] * v2[d]))[0, 0]
        tot += acb(complex(cf)) * v
    for c in C9:
        sh, Rp, Rm = PL[c]
        for j, sj in enumerate(sh):
            f = acb(0, 2) * acb.pi() / ((2 * acb.pi() * sj).exp() - 1); Km = {d: vec(Kh(d, beta - acb(0, 1) * sj)) for d in C9}; Kp = {d: vec(Kh(d, beta + acb(0, 1) * sj)) for d in C9}
            RP = Rp[j] * (acb(1) + acb(arb("1e-6"))) if plant == (c, j, "+") else Rp[j]; RM = Rm[j] * (acb(1) + acb(arb("1e-6"))) if plant == (c, j, "-") else Rm[j]
            def ts(RK, Kd):
                o = -ssum(RK, Lam[c]); vr = vec(RK).transpose()
                for d in C9: o += (vr * (Tt[(c, d)] * Kd[d]))[0, 0]
                return o
            tot += 4 * f * ts(RP, Km) - 4 * f * ts(RM, Kp)
    return tot / Ny
if mode == "PROBE":
    r = P69[6]; res = {}
    for prec in (200, 256):
        t = time.time(); Lam, Tt, Kh, PL = hp_setup(prec); ts_ = time.time() - t; t = time.time(); v = trM_hp(r["s"], Lam, Tt, Kh, PL); tn = time.time() - t
        res[prec] = v; print(f"HP {prec} bits: setup {ts_:.0f} s, node s {r['s']:.4f} {tn:.0f} s; Re Tr M = {v.real.mid().str(25)} (radius {float(v.real.rad()):.1e})", flush=True)
    d = abs(float((res[200].real - res[256].real).mid())) / abs(float(res[256].real.mid()))
    print(f"A4h(a) control 2 (HP noise): |HP200 - HP256|/|TrM| = {d:.1e}; HP vs run 4 (float64): {abs(float(res[256].real.mid()) - r['trM']) / abs(r['trM']):.1e} rel", flush=True)
    json.dump(dict(s=r["s"], hp200=float(res[200].real.mid()), hp256=float(res[256].real.mid()), rad256=float(res[256].real.rad()), run4=r["trM"], noise=d), open(os.path.join(D, "A4h_a_probe.json"), "w"), indent=1)
if mode == "PANEL":
    pl = json.load(open(os.path.join(D, "A4h_a_ctrl.json")))["plant"]; plant = (pl["cls"], pl["j"], pl["sign"])
    t = time.time(); Lam, Tt, Kh, PL = hp_setup(200); print(f"HP setup {time.time() - t:.0f} s", flush=True); rows = []; un = arb(0); pt = arb(0)
    for r in P69:
        t = time.time(); v = trM_hp(r["s"], Lam, Tt, Kh, PL); vp = trM_hp(r["s"], Lam, Tt, Kh, PL, plant)
        un += arb(r["w"]) * v.real; pt += arb(r["w"]) * vp.real; rows.append(dict(s=r["s"], hp=float(v.real.mid()), rad=float(v.real.rad()), run4=r["trM"], hp_planted=float(vp.real.mid())))
        print(f"s {r['s']:.4f}: HP {v.real.mid().str(20)} (rad {float(v.real.rad()):.1e})  run 4 {r['trM']:+.12e}  rel {abs(float(v.real.mid()) - r['trM']) / abs(r['trM']):.1e} ({time.time() - t:.0f} s)", flush=True)
    p64 = sum(r["w"] * r["trM"] for r in P69); phs = float(un.mid()); tot = CTOT4 - p64 + phs; e = abs(tot - TARGET) / TARGET; sh = float((pt - un).mid())
    print(f"[6,9] panel: float64 (run 4) {p64!r}  HP {phs!r} (rad {float(un.rad()):.1e})  HP - float64 {phs - p64:+.3e}", flush=True)
    print(f"A4h(a) reading: C[Tr M] with the HP panel = {tot!r} vs target {TARGET!r}: e = {e:.3e} -> {'gap closed (<= 1e-8)' if e <= 1e-8 else 'gap stays'}", flush=True)
    ok = abs(sh - pl["pred"]) <= 0.1 * abs(pl["pred"])
    print(f"A4h(a) plant: HP planted - unplanted {sh:+.3e} vs predicted {pl['pred']:+.3e}: {'PASS' if ok else 'FAIL'} (within 10%; noise criterion from PROBE)", flush=True)
    json.dump(dict(nodes=rows, panel_f64=p64, panel_hp=phs, panel_rad=float(un.rad()), CTrM_hp=tot, e=e, plant_shift=sh, plant_pred=pl["pred"], plant_ok=ok), open(os.path.join(D, "A4h_a_panel.json"), "w"), indent=1)
if mode == "B1HP":          # diagnostic of the A4h(b1) fire: Tr M(1/2 +- 7i) in float64 low-rank and in HP (200 bits)
    Lf, Tf = precompute(f64_dot, f64_perm); PLf = poles_f64(); bc = json.load(open(os.path.join(D, "A4h_bc.json")))["res"]["B0W4"]["b_s7.0"]
    t = time.time(); Lam, Tt, Kh, PL = hp_setup(200); print(f"HP setup {time.time() - t:.0f} s", flush=True); o = {}
    for sg, key in ((1, "TrMp"), (-1, "TrMm")):
        vf = trM_f64(0.5 + 1j * 7.0 * sg, Lf, Tf, PLf)[0]; t = time.time(); vh = trM_hp(7.0 * sg, Lam, Tt, Kh, PL); h = float(vh.real.mid())
        o[sg] = dict(f64_lowrank=vf.real, inner_path=bc[key][0], hp=h, hp_rad=float(vh.real.rad()))
        print(f"s {7.0 * sg:+.1f}: HP {vh.real.mid().str(20)} (rad {float(vh.real.rad()):.1e}, {time.time() - t:.0f} s) | float64 low-rank {vf.real:+.12e} (rel {abs(vf.real - h) / abs(h):.1e}) | inner_path {bc[key][0]:+.12e} (rel {abs(bc[key][0] - h) / abs(h):.1e})", flush=True)
    print(f"HP reflection |TrM(1/2-7i) - TrM(1/2+7i)|/|TrM| = {abs(o[-1]['hp'] - o[1]['hp']) / abs(o[1]['hp']):.1e} (float64 inner_path: 6.1e-9)", flush=True)
    json.dump(o, open(os.path.join(D, "A4h_b1hp.json"), "w"), indent=1)
if mode == "B1SYM":         # diagnostic of the B1HP result: input asymmetry (float64 G0, M, Ainv not exactly symmetric) vs construction
    for c in C9: print(f"class {c}: |G0 - G0^T| {np.abs(G0[c] - G0[c].T).max():.1e}  |M - M^T| {np.abs(Mc[c] - Mc[c].T).max():.1e} (max|M| {np.abs(Mc[c]).max():.1e})", flush=True)
    print(f"max_k |Ainv - Ainv^T| / max|Ainv| {max(np.abs(Ainv[k] - Ainv[k].T).max() / np.abs(Ainv[k]).max() for k in range(Ny)):.1e}", flush=True)
    sites = [x for lu in S.sl[0].links for x in lu]
    for c in C9: g = 0.5 * (G0[c] + G0[c].T); G0[c] = g; U[c] = g[:, sites]; Mc[c] = g[np.ix_(sites, sites)]
    for k in range(Ny): Ainv[k] = 0.5 * (Ainv[k] + Ainv[k].T)
    for c in C9: S.sl[c].M = Mc[c]
    t = time.time(); Lam, Tt, Kh, PL = hp_setup(200); print(f"HP setup (symmetrised inputs) {time.time() - t:.0f} s", flush=True); o = {}
    for sg in (1, -1): o[sg] = trM_hp(7.0 * sg, Lam, Tt, Kh, PL); print(f"s {7.0 * sg:+.1f}: HP (sym inputs) {o[sg].real.mid().str(20)} (rad {float(o[sg].real.rad()):.1e})", flush=True)
    d = abs(float((o[-1].real - o[1].real).mid())) / abs(float(o[1].real.mid()))
    print(f"HP reflection with symmetrised inputs: {d:.1e} (HP with raw float64 inputs: 9.7e-9)", flush=True)
    json.dump(dict(sym_reflection=d, p=float(o[1].real.mid()), m=float(o[-1].real.mid())), open(os.path.join(D, "A4h_b1sym.json"), "w"), indent=1)
