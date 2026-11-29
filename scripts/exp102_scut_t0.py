"""EXP-102 A7 6(b): production t0 s_cut 3 -> inf difference for every production geometry with poles above s = 3, and its dk impact.
dt0 = the terms of sigma3d.Strip3D.inner_beta0(1, dn=True) from pole LOCATIONS with |Im a0| > 3 only. Locations above 3 never merge with locations
<= 3 (different |Im a0|), so this is EXACTLY t0(s_cut inf) - t0(s_cut 3) for the production pole lists. The loop is copied from inner_beta0's dn branch
(rad 1e-5, M 32; the EXP-087 cluster path is off, as in production). Woodbury G (no exp081c install): differs from the installed G at about 1e-12, irrelevant here.
Controls: B0W4 (Lx 20 Lt 8 Ny 16 x0 8) must give the stored diag difference -1.11907e-5 (to <= 1e-9 abs); W4 P6 box4 terms in (3, 3.5] must give the
stored t0(sc 3.5) - t0(sc 3.0).   [model: Opus 5.5]"""
import sys, os, json, re, glob, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import sigma3d as S3
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
D_ = os.path.join(HERE, "exp081d_results"); cen = json.load(open(os.path.join(D_, "exp102", "A7_scut_census.json")))
def dt0(S, lo=3.0, hi=np.inf, rad=1e-5, M=32):
    Ny = S.Ny; B1 = S.B1(); th = 2 * np.pi * np.arange(M) / M; tot = 0.0
    def ker(al, up): e = np.exp(-2j * np.pi * al) if up else np.exp(2j * np.pi * al); return 2j * np.pi * al * e / (e - 1) ** 2
    for k in range(Ny):
        acc = np.zeros((S.N, S.N), dtype=complex)
        for p in range(Ny):
            q = (k - p) % Ny; sa, sb = S.sl[p], S.sl[q]; sel = lambda sj: lo < sj <= hi
            locs = [(a0, "a") for sj in sa.s if sel(sj) for a0 in (1j * sj, -1j * sj)] + [(a0, "b") for sj in sb.s if sel(sj) for a0 in (-1j * sj, 1j * sj)]
            merged = []
            for a0, tag in locs:
                hit = [m for m in merged if abs(m[0] - a0) < 1e-2 * rad]
                if hit: hit[0][1].add(tag)
                else: merged.append([a0, {tag}])
            for a0, tags in merged:
                up = a0.imag > 0
                if len(tags) == 2:
                    t_ = 0
                    for t in th: dz = rad * np.exp(1j * t); al = a0 + dz; t_ = t_ + 2 * sa.G(al) * sb.G(-al) * ker(al, up) * dz
                    acc += (2j * np.pi) * t_ / M
                elif "a" in tags:
                    j = int(np.argmin([abs(abs(a0.imag) - sj) for sj in sa.s])); acc += (2j * np.pi) * 2 * sa.Rfull(sa.Rp[j] if up else sa.Rm[j]) * sb.G(-a0) * ker(a0, up)
                else:
                    j = int(np.argmin([abs(abs(a0.imag) - sj) for sj in sb.s])); R = sb.Rfull(sb.Rp[j] if (-a0).imag > 0 else sb.Rm[j]); acc += (2j * np.pi) * 2 * sa.G(a0) * (-R) * ker(a0, up)
        tot += complex(np.trace(np.linalg.solve(B1[k], acc / Ny))).real
    return tot
mk = lambda g: S3.Strip3D(g["Lx"], g["Lt"], g["Ny"], list(range(g["x0"], g["x0"] + g["W"])), g["tc"], s_cut=np.inf)
find = lambda Lx, Lt, Ny, x0, W: [g for g in cen if (g["Lx"], g["Lt"], g["Ny"], g["x0"], g["W"]) == (Lx, Lt, Ny, x0, W)][0]
mode = sys.argv[1]
if mode == "CTRL":
    t = time.time(); v = dt0(mk(find(20, 8, 16, 8, 4))); ref = -53.327055976288804 - (-53.32704478554899)
    print(f"control 1 B0W4: dt0 {v:+.6e} vs stored diag {ref:+.6e}: |diff| {abs(v - ref):.1e} -> {'PASS' if abs(v - ref) <= 1e-9 else 'FAIL'} ({time.time() - t:.0f} s)", flush=True)
    t = time.time(); v2 = dt0(mk(find(16, 12, 24, 6, 4)), lo=3.0, hi=3.5)
    a = json.load(open(glob.glob(os.path.join(HERE, "exp081b_results", "sigma_W4_P6_box4_c2_cp12_sc3.5_dd0_ckpt.json"))[0]))["t0"]
    b = [json.load(open(f))["t0"] for f in glob.glob(os.path.join(HERE, "exp081*_results", "**", "sigma_W4_P6_box4_c2_cp12_sc3.0_dd0_ckpt.json"), recursive=True)][0]
    print(f"control 2 W4 P6 box4, poles in (3, 3.5]: dt0 {v2:+.6e} vs stored t0(3.5) - t0(3.0) {a - b:+.6e}: |diff| {abs(v2 - (a - b)):.1e} -> {'PASS' if abs(v2 - (a - b)) <= 1e-9 else 'FAIL'} ({time.time() - t:.0f} s)", flush=True)
if mode == "ALL":
    out = []
    for g in [g for g in cen if g["n_hi"] > 0]:
        t = time.time(); v = dt0(mk(g)); g2 = dict(g, dt0=v, dS=0.5 * v, sec=time.time() - t); out.append(g2)
        print(f"W {g['W']:2d} Lx {g['Lx']} Lt {g['Lt']} Ny {g['Ny']}: n_hi {g['n_hi']}, dt0 {v:+.4e}, dS = dt0/2 {0.5 * v:+.4e}, dS/Ny {0.5 * v / g['Ny']:+.3e} ({g2['sec']:.0f} s)", flush=True)
        json.dump(out, open(os.path.join(D_, "exp102", "A7_scut_t0.json"), "w"), indent=1, default=str)
import exp081c_numerics as C
def mk_inst(g): S = mk(g); C.install(S, refine="auto", lowrank=True, rank_drop=0); return S
if mode == "CTRL2":
    t = time.time(); S = mk_inst(find(20, 8, 16, 8, 4)); v = dt0(S); ref = -53.327055976288804 - (-53.32704478554899)
    print(f"control 1' B0W4, exp081c-installed S: dt0 {v:+.6e} vs stored diag {ref:+.6e}: |diff| {abs(v - ref):.1e} -> {'PASS' if abs(v - ref) <= 1e-9 else 'FAIL'} ({time.time() - t:.0f} s)", flush=True)
    print(f"   installed vs plain pole lists equal: {all(list(S.sl[p].s) == list(mk(find(20, 8, 16, 8, 4)).sl[p].s) for p in range(9))}", flush=True)
if mode == "ALL2":          # plain and exp081c-installed, every geometry with poles above 3; production directory of each tag recorded
    out = []; dirs = {}
    for f in glob.glob(os.path.join(HERE, "exp081*_results", "**", "sigma_W*_ckpt.json"), recursive=True): dirs.setdefault(re.sub(r"_ckpt\.json$", "", os.path.basename(f)), set()).add(os.path.relpath(f, HERE).split(os.sep)[0])
    for g in sorted([g for g in cen if g["n_hi"] > 0], key=lambda g: g["Lx"] * g["Lt"] * g["Ny"]):
        t = time.time(); vp = dt0(mk(g)); tp = time.time() - t; t = time.time(); vi = dt0(mk_inst(g)); ti = time.time() - t
        g2 = dict(g, dt0_plain=vp, dt0_inst=vi, sec_plain=tp, sec_inst=ti, dirs={t_[0]: sorted(dirs.get(t_[0], [])) for t_ in g["tags"]}); out.append(g2)
        print(f"W {g['W']:2d} Lx {g['Lx']} Lt {g['Lt']} Ny {g['Ny']} x0 {g['x0']}: n_hi {g['n_hi']}: dt0 plain {vp:+.5e}, installed {vi:+.5e} ({tp:.0f} / {ti:.0f} s); production dirs {sorted({d for t_ in g['tags'] for d in dirs.get(t_[0], [])})}", flush=True)
        json.dump(out, open(os.path.join(D_, "exp102", "A7_scut_t0.json"), "w"), indent=1, default=str)
