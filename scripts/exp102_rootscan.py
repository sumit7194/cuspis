"""EXP-102 A6 standing rule: root scan before any C-line object. For every geometry, every unique y-sector: all finite roots z of det(I + M C(z)) = 0
(the sigma3d pencil). A NEGATIVE-real root is a pole of K ON the C-line Re a = 1/2 (at s = -ln|z|/(2 pi)); |z| = 1 roots are poles on the real a axis.
Production family (exp081b/c/d): Lx = 2P + Wbox, Lt = 2P, Ny = 2cP, cut x0 = P + (Wbox - W)//2 .. + W, tcut = P - 1 (Dirichlet), or the gL/gR/hT/Ny override.
G4 family: periodic zero-mode-excluded PTorus(L, L, W). Must-fire control: T12W4 (the known sector-0 root at s 0.5527); clean control: T12W2.   [model: Opus 5.5]"""
import sys, os, re, glob, json, numpy as np, scipy.linalg as sla
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import exp102_core as X
def pencil(M, W):
    n2 = 2 * W; C1 = np.zeros((n2, n2)); C0 = np.zeros((n2, n2)); Cm = np.zeros((n2, n2))
    for j in range(W): C1[2 * j + 1, 2 * j] = -1; C0[2 * j + 1, 2 * j] = 1; Cm[2 * j, 2 * j + 1] = -1; C0[2 * j, 2 * j + 1] = 1
    A2, A1, A0 = M @ C1, np.eye(n2) + M @ C0, M @ Cm; Z = np.zeros((n2, n2)); I = np.eye(n2)
    ev = sla.eig(np.block([[Z, I], [-A0, -A1]]), np.block([[I, Z], [Z, A2]]), right=False); return ev[np.isfinite(ev) & (np.abs(ev) > 0)]
def classify(ev):
    neg = sorted({round(float(-np.log(abs(z.real)) / (2 * np.pi)), 6) for z in ev if abs(z.imag) < 1e-8 * abs(z) and z.real < 0})
    unit = [z for z in ev if abs(abs(z) - 1) < 1e-8]; cplx = [z for z in ev if abs(z.imag) >= 1e-8 * abs(z)]
    return neg, len(unit), len(cplx)
def dirichlet_M(Lx, Lt, m2, cutx, tcut):
    idx = lambda x, t: x * Lt + t; N = Lx * Lt; H = np.zeros((N, N))
    for x in range(Lx):
        for t in range(Lt):
            i = idx(x, t); H[i, i] = 4.0 + m2
            if x + 1 < Lx: j = idx(x + 1, t); H[i, j] = H[j, i] = -1.0
            if t + 1 < Lt: j = idx(x, t + 1); H[i, j] = H[j, i] = -1.0
    sites = [s for x in cutx for s in (idx(x, tcut), idx(x, tcut + 1))]; G0 = np.linalg.inv(H); return G0[np.ix_(sites, sites)]
def scan_prod(Lx, Lt, Ny, cutx, tcut):
    out = []
    for p in range(Ny // 2 + 1):
        neg, nu, nc = classify(pencil(dirichlet_M(Lx, Lt, 2 - 2 * np.cos(2 * np.pi * p / Ny), cutx, tcut), len(cutx))); out.append((p, neg, nu, nc))
    return out
def scan_torus(L, W, dense=False):
    T = X.PTorus(L, L, W, dense=dense); return [(p, *classify(pencil(T.sl[p].M, W))) for p in range(L // 2 + 1)]
res = {}; hits = []
def report(nm, rows):
    on = [(p, neg) for p, neg, nu, nc in rows if neg]; un = sum(nu for _, _, nu, _ in rows); cx = sum(nc for _, _, _, nc in rows)
    res[nm] = dict(online=on, unit_roots=un, complex_roots=cx)
    print(f"{nm:62s} on-line roots: {on if on else 'none'};  |z| = 1 roots: {un};  complex roots: {cx}", flush=True)
    return bool(on)
print("== controls", flush=True)
f1 = report("CONTROL must-fire T12W4 (dense periodic)", scan_torus(12, 4, dense=True)); f2 = report("CONTROL clean T12W2 (dense periodic)", scan_torus(12, 2, dense=True))
print(f"controls: must-fire {'FIRES' if f1 else 'DOES NOT FIRE'}; clean {'clean' if not f2 else 'NOT clean'}", flush=True)
print("== production geometries (every sigma_* checkpoint tag)", flush=True)
tags = sorted({re.sub(r"_ckpt\.json$", "", os.path.basename(f)) for f in glob.glob(os.path.join(HERE, "exp081*_results", "**", "sigma_W*_ckpt.json"), recursive=True)})
geoms = {}
for t in tags:
    m = re.match(r"sigma_W(\d+)_P(\d+)_box(\d+)_c(\d+)", t); W, P, Wb, c = map(int, m.groups()); o = re.search(r"_gL(\d+)_gR(\d+)_hT(\d+)_Ny(\d+)", t)
    if o: gL, gR, hT, Ny = map(int, o.groups()); key = (gL + W + gR, 2 * hT, Ny, tuple(range(gL, gL + W)), hT - 1)
    else: key = (2 * P + Wb, 2 * P, 2 * c * P, tuple(range(P + (Wb - W) // 2, P + (Wb - W) // 2 + W)), P - 1)
    geoms.setdefault(key, []).append(t)
for key, ts in geoms.items():
    Lx, Lt, Ny, cutx, tc = key; nm = f"Lx {Lx} Lt {Lt} Ny {Ny} W {len(cutx)} cut x {cutx[0]}-{cutx[-1]} t {tc} ({len(ts)} tags)"
    if report(nm, scan_prod(Lx, Lt, Ny, list(cutx), tc)): hits.append((nm, ts))
print("== G4 geometries (periodic PTorus, zero mode excluded)", flush=True)
for L in (32, 64, 128):
    for W in (2, 4): report(f"PTorus L {L} W {W}", scan_torus(L, W))
print("PRODUCTION GEOMETRIES WITH AN ON-LINE ROOT:", hits if hits else "none", flush=True)
json.dump(dict(res=res, prod_hits=hits, controls=dict(must_fire=f1, clean=not f2)), open(os.path.join(HERE, "exp081d_results", "exp102", "A6_rootscan.json"), "w"), indent=1, default=str)
