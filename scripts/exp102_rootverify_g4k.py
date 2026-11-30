"""EXP-102 G4-K: A6.1(ii) 50-digit |K| pole test for the L 48 W 4 sector-0 candidate (G4K_rootscan.out), with A6's controls. Functions verbatim from
exp102_rootverify.py.   [model: Opus 5.5]"""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
src = open(os.path.join(HERE, "exp102_rootverify.py")).read(); exec(src[:src.index("rows = []")])
T = X.PTorus(12, 12, 4, dense=True); pk, rr = test(T.sl[0].M, 0.552701); print(f"CONTROL genuine T12W4 sector 0 s 0.5527: |K| {pk:.2e}, ratio {rr:.2f}", flush=True)
pk, rr = test(T.sl[0].M, 1.7); print(f"CONTROL no-root T12W4 sector 0 s 1.7: |K| {pk:.2e}, ratio {rr:.2f}", flush=True)
T = X.PTorus(48, 48, 4); pk, rr = test(T.sl[0].M, 1.70371); print(f"PTorus L 48 W 4 sector 0 s 1.7037 (paired): |K| {pk:.2e}, ratio {rr:.2f} -> {'GENUINE POLE: L48 W4 EXCLUDED' if rr > 5 else 'no pole'}", flush=True)
