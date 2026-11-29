"""EXP-102 Bridge 3: A6.1 root scan (paired + HP test) of dense-torus candidates for G2 W4: n = 24, 40, 48, 64 (W 2 and 4). M from the FFT kernel
(identical cut block to the dense pseudo-inverse, up to rounding; checked at n = 24 against dense).   [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
exec(open(os.path.join(HERE, "exp102_rootverify.py")).read().split("rows = []")[0])
Td = X.PTorus(24, 24, 4, dense=True); Tf = X.PTorus(24, 24, 4); print(f"M dense vs FFT at n 24 W4: max diff {max(np.abs(Td.sl[p].M - Tf.sl[p].M).max() for p in range(13)):.1e}", flush=True); del Td
out = {}
for n in (24, 40, 48, 64):
    for W in (2, 4):
        T = X.PTorus(n, n, W); hits = []
        for p in range(n // 2 + 1):
            neg, _, _ = classify(pencil(T.sl[p].M, W))
            for s in neg:
                pa = any(abs(s + t) < 1e-4 for t in neg); pk, rr = test(T.sl[p].M, abs(s)); hits.append((p, s, pa, rr))
        gen = sorted({(p, round(abs(s), 4)) for p, s, pa, rr in hits if pa and rr > 5}); out[f"T{n}W{W}"] = dict(candidates=hits, genuine=gen)
        print(f"T{n}W{W}: candidates {len(hits)}; genuine on-line poles: {gen or 'none'}", flush=True)
json.dump(out, open(os.path.join(HERE, "exp081d_results", "exp102", "A7_rootscan_dense.json"), "w"), indent=1)
