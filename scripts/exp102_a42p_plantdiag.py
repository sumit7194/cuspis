"""EXP-102 A4.2' plant DIAGNOSTIC (descriptive; why the B0W4 plant was weak): the plant K(a + 1/2) placed by impact, at the sector
with the smallest pole s and n = 2, vs the registered placement (sector 2, n = 3), at B0W2, B0W4, T12W2. [model: Opus 5.5]"""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv = [sys.argv[0]]; src = open(os.path.join(HERE, "exp102_a42p.py")).read(); exec(src.split("taus = np.linspace")[0])
for nm, sls in geoms():
    j = int(np.argmin([min(sl.s) for sl in sls])); sl = sls[j]; scale = max(np.abs(sl.K(0.5 + 1j * t)).max() for t in np.linspace(0, 6, 25))
    for n, jj in ((2, j), (3, 2)):
        s2 = sls[jj]; sc2 = max(np.abs(s2.K(0.5 + 1j * t)).max() for t in np.linspace(0, 6, 25)); fp = lambda a, s2=s2: s2.K(a + 0.5)
        tol = max(10 * np.abs(AP4(s2.K, n, 36, 64) - AP4(s2.K, n, 72, 128)).max() / sc2, 1e-12)
        r = np.abs(AP4(fp, n) - sum(fp(q / n) for q in range(1, n))).max() / sc2 / tol
        print(f"{nm}: plant at sector {jj} (min s {min(s2.s):.3f}), n = {n}: |AP - honest| / tol = {r:.1e}", flush=True)
