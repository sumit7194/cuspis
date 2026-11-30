"""EXP-102 G4-K root scans (A6.1 standing rule, before any G4-K production value): periodic PTorus(L, L, W) at L 48 / 64 / 96 / 128, W 2 / 4,
every unique sector, all finite roots of det(I + M C(z)). L 64 / 128 repeat A6.2 (A6_rootscan.out); L 48 / 96 are new (gate-meaning option iii).
Controls as A6: must-fire T12W4, clean T12W2.   [model: Opus 5.5]"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = [sys.argv[0]]
import exp102_core as X, scipy.linalg as sla
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp102_rootscan.py")).read(); exec(src[:src.index("res = {}; hits = []")])   # pencil / classify / scan_torus, verbatim
for nm, L, W, d in (("CONTROL must-fire T12W4", 12, 4, True), ("CONTROL clean T12W2", 12, 2, True)) + tuple((f"PTorus L {L} W {W}", L, W, False) for L in (48, 64, 96, 128) for W in (2, 4)):
    rows = scan_torus(L, W, dense=d); on = [(p, neg) for p, neg, nu, nc in rows if neg]
    print(f"{nm:28s} on-line roots: {on if on else 'none'};  |z| = 1 roots: {sum(r[2] for r in rows)};  complex roots: {sum(r[3] for r in rows)}", flush=True)
