"""EXP-102 G4-K: measured peak RSS and setup times of ONE L128 row process WITHOUT the Krylov sweep (for the Air proposal): KT(128, W) +
A8 LR(128, W) + set_beta (path) at s 3 + one TrM_conv and TB_node at s 3, and ONE sector's F (m 32) for the per-sector time. W from argv.   [model: Opus 5.5]"""
import sys, os, time, resource, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); _a = sys.argv[1:]; sys.argv = [sys.argv[0], "NONE"]
exec(open(os.path.join(HERE, "exp102_g4_K1.py")).read())
src = open(os.path.join(HERE, "exp102_g4k_sumrule.py")).read(); exec(src[src.index("def TrM_node"):src.index("def chk(")])
src = open(os.path.join(HERE, "exp102_g4k_sr_diag.py")).read(); exec(src[src.index("def TrM_conv"):src.index("L = 64; kern")])
exec(open(os.path.join(HERE, "exp102_g2w.py")).read().split("mode = sys.argv[1]")[0])
sys.path.insert(0, os.path.join(HERE, "..", "tools")); from runcfg import check
W = int(_a[0]); check(requested=dict(W=_a[0]), parsed=dict(L=128, W=W)); r = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 30
t = time.time(); K = KT(128, W); t1 = time.time(); lr = LR(128, W, K.kern, K.T); t2 = time.time(); K.set_beta(0.5 + 3j, path=True); t3 = time.time()
tr = TrM_conv(lr, K.T, 3.0); tb = lr.TB_node(3.0); t4 = time.time(); f, lam, mv = K.F(1, 32, v0=vrand(128, 3.0, 1, 0).reshape(-1)); t5 = time.time()
print(f"L128 W{W}: KT {t1 - t:.0f} s, LR {t2 - t1:.0f} s, set_beta(path, s 3) {t3 - t2:.0f} s, TrM+TB {t4 - t3:.0f} s, one sector F (m 32) {t5 - t4:.0f} s ({mv} matvecs); PEAK RSS {r():.2f} GiB", flush=True)
