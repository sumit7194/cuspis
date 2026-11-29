"""EXP-102 A7 6(b) census: per production geometry (rootscan grouping), the production pole lists (sigma3d.Slice._poles, as used by production) with s > 3,
and the stored t0 + its wall time.   [model: Opus 5.5]"""
import sys, os, json, re, glob, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import sigma3d as S3
scan = json.load(open(os.path.join(HERE, "exp081d_results", "exp102", "A6_rootscan.json")))
tags = sorted({re.sub(r"_ckpt\.json$", "", os.path.basename(f)): f for f in glob.glob(os.path.join(HERE, "exp081*_results", "**", "sigma_W*_ckpt.json"), recursive=True)}.items())
geo = {}
for t, f in tags:
    m = re.match(r"sigma_W(\d+)_P(\d+)_box(\d+)_c(\d+)", t); W, P, Wb, c = map(int, m.groups()); o = re.search(r"_gL(\d+)_gR(\d+)_hT(\d+)_Ny(\d+)", t)
    key = (o and (int(o[1]) + W + int(o[2]), 2 * int(o[3]), int(o[4]), int(o[1]), W, int(o[3]) - 1)) or (2 * P + Wb, 2 * P, 2 * c * P, P + (Wb - W) // 2, W, P - 1)
    geo.setdefault(key, []).append((t, f))
out = []
for (Lx, Lt, Ny, x0, W, tc), tl in sorted(geo.items(), key=lambda kv: (kv[0][4], kv[0][0])):
    S = S3.Strip3D(Lx, Lt, Ny, list(range(x0, x0 + W)), tc, s_cut=np.inf); hi = [(p, [round(x, 3) for x in S.sl[p].s if x > 3]) for p in range(Ny // 2 + 1)]
    nhi = sum(len(h) for _, h in hi); ntot = sum(len(S.sl[p].s) for p in range(Ny // 2 + 1)); smax = max([x for p in range(Ny) for x in S.sl[p].s] + [0])
    t0s = []
    for t, f in tl:
        d = json.load(open(f)); t0s.append((t, d.get("t0"), (d.get("stats|t0") or {}).get("sec")))
    out.append(dict(Lx=Lx, Lt=Lt, Ny=Ny, x0=x0, W=W, tc=tc, n_hi=nhi, n_tot=ntot, smax=smax, tags=t0s))
    print(f"W {W:2d} Lx {Lx} Lt {Lt} Ny {Ny} x0 {x0} tc {tc}: unique-sector poles {ntot}, above s = 3: {nhi} (s_max {smax:.3f}); tags " +
          "; ".join(f"{t.replace('sigma_', '')[:48]} t0 {('%.6f' % v) if v is not None else 'n/a'} ({('%.0f s' % sec) if sec else '-'})" for t, v, sec in t0s), flush=True)
json.dump(out, open(os.path.join(HERE, "exp081d_results", "exp102", "A7_scut_census.json"), "w"), indent=1)
