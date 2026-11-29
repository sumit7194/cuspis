"""EXP-102 A6.3: root scan (A6.1 rule: paired + HP test) of the candidate G2 dense tori n = 16, 20 at W 2 / 4, before any value.  [model: Opus 5.5]"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
exec(open(os.path.join(HERE, "exp102_rootverify.py")).read().split("rows = []")[0])
out = {}
for n in (16, 20):
    for W in (2, 4):
        T = X.PTorus(n, n, W, dense=True); hits = []
        for p in range(n // 2 + 1):
            neg, _, _ = classify(pencil(T.sl[p].M, W))
            for s in neg:
                paired = any(abs(s + t) < 1e-4 for t in neg); pk, rr = test(T.sl[p].M, abs(s)); hits.append((p, s, paired, pk, rr))
        gen = [(p, s) for p, s, pa, pk, rr in hits if pa and rr > 5]; out[f"T{n}W{W}"] = dict(candidates=hits, genuine=gen)
        print(f"T{n}W{W}: candidates {[(p, round(s, 4), pa, round(rr, 2)) for p, s, pa, pk, rr in hits] or 'none'} -> genuine on-line poles: {gen or 'none'}", flush=True)
json.dump(out, open(os.path.join(HERE, "exp081d_results", "exp102", "A6_rootscan_g2.json"), "w"), indent=1)
