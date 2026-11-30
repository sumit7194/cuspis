"""EXP-102 G4-K.8 probe (D) (registration in notes): L64 W4 tail at production size. Sectors 0 / 1 / 16, s 0.25 / 2 / 3 / 6, F(m) for m 32 / 64 / 128 on the
converged path with seeded v0; d1, d2, r = d2/d1, T32 ~ d1 / (1 - r); and the registered A / B / C decision.   [model: Opus 5.5]"""
import sys, os, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); _arg = sys.argv[1:]; sys.argv = [sys.argv[0], "NONE"] + _arg
exec(open(os.path.join(HERE, "exp102_g4_K1.py")).read())
L_ = int(_arg[0]) if _arg and _arg[0].isdigit() else 64
sys.path.insert(0, os.path.join(HERE, "..", "tools")); from runcfg import check                                    # config echo + assert (Bridge mechanism)
check(requested=dict(L=_arg[0]) if _arg else {}, parsed=dict(L=L_, W=4, m="32/64/128", sectors=f"0/1/{L_ // 4}", s="0.25/2/3/6"), label=os.environ.get("RUN_LABEL", ""))
K = KT(L_, 4); worst = dict(r=0.0, T32=0.0, mstar=0)
for s_ in (0.25, 2.0, 3.0, 6.0):
    t = time.time(); K.set_beta(0.5 + 1j * s_, path=True); row = []
    for k in (0, 1, L_ // 4):
        v0 = vrand(L_, s_, k, 0).reshape(-1); F = {m: K.F(k, m, v0=v0)[0] for m in (32, 64, 128)}
        d1 = abs(F[64] - F[32]) / abs(F[128]); d2 = abs(F[128] - F[64]) / abs(F[128]); r = d2 / d1 if d1 > 0 else 0.0; T32 = d1 / (1 - r) if r < 1 else float("inf")
        T = T32; mstar = 32
        while T > 1e-8 and mstar < 4096 and r < 1: T *= r; mstar *= 2
        worst = dict(r=max(worst["r"], r), T32=max(worst["T32"], T32), mstar=max(worst["mstar"], mstar if r < 1 else 10 ** 9))
        row.append(f"k{k}: F {F[128]:+.6e} d1 {d1:.1e} d2 {d2:.1e} r {r:.2f} T32 {T32:.1e} m* {mstar}")
    print(f"L{L_} W4 s {s_}: " + " | ".join(row) + f" ({time.time() - t:.0f} s)", flush=True)
choice = "A (m* = %d)" % worst["mstar"] if (worst["mstar"] <= 128 and worst["r"] < 0.4) else "B (deflated stochastic closure)"
print(f"DECISION (G4-K.8 rule): worst r {worst['r']:.2f}, worst T32 {worst['T32']:.1e}, worst m* {worst['mstar']} -> {choice}", flush=True)
