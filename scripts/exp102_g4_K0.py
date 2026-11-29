"""EXP-102 G4-K.1 / K.1a K0 spectrum census (registration notes/EXP-102_registration.md G4-K.1, G4-K.1a): eigenvalues of X_k = B1_k^-1 dB_k
on the clean dense W2 tori; closure count m_k(eps) and its growth in n.  RUN n1 n2 ... : sizes in order; FIT : read the json, apply the growth rule.
[model: Opus 5.5]"""
import sys, os, json, time, resource, warnings, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import exp102_core as X
warnings.simplefilter("ignore"); rss = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 30
OUT = os.environ.get("K0_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp081d_results", "exp102", "G4_K0.json")
S_LIST = (0.25, 1.0, 2.0, 3.0); EPS = (1e-6, 1e-8, 1e-10); W = 2
def census(lam, Fabs):
    o = np.argsort(-np.abs(lam)); l = lam[o]; t = np.log(np.abs(1 + l)) - l.real; c = t + 0.5 * (l * l).real
    Ttail = np.abs(np.concatenate([np.cumsum(t[::-1])[::-1], [0.0]])); Etail = np.abs(np.concatenate([np.cumsum(c[::-1])[::-1], [0.0]]))   # index m = sum over j >= m (0-based) = "j > m" 1-based
    run = np.maximum.accumulate(Etail[::-1])[::-1]                        # max over m' >= m
    m_eps = {e: int(np.argmax(run <= e * Fabs)) for e in EPS}
    big = np.abs(l) >= 0.1; ms = int(np.nonzero(big)[0][-1] + 1) if big.any() else 0
    c3 = None if Ttail[ms] <= 1e-13 * Fabs else bool(Etail[ms] <= Ttail[ms] / 10)
    return m_eps, ms, c3, float(Etail[ms]), float(Ttail[ms])
mode = sys.argv[1]
if mode == "RUN":
    res = json.load(open(OUT)) if os.path.exists(OUT) else {}; fails = []
    for n in map(int, sys.argv[2:]):
        t0 = time.time(); Td = X.PTorus(n, n, W, dense=True); B1d = Td.B1(); Ad = [np.linalg.inv(B1d[k]) for k in range(n)]; N = Td.N; rows = []
        for s in S_LIST:
            Bb = Td.inner(1.0, 0.5 + 1j * s); per = []
            for k in range(n):
                Xk = Ad[k] @ (Bb[k] - B1d[k]); lam = np.linalg.eigvals(Xk); sg, ld = np.linalg.slogdet(np.eye(N) + Xk)
                trX = np.trace(Xk); trX2 = np.sum(Xk * Xk.T)
                per.append(dict(lam=lam, ld=float(ld), trX=complex(trX), trX2=complex(trX2), neg=bool(complex(sg).real < 0)))
                del Xk
            del Bb
            F = sum(float(np.sum(np.log(np.abs(1 + p["lam"])) - p["lam"].real)) for p in per); Fabs = abs(F); sec = []
            for k, p in enumerate(per):
                lam = p["lam"]; e1 = abs(float(np.sum(np.log(np.abs(1 + lam)))) - p["ld"]) / max(1.0, abs(p["ld"]))
                e2a = abs(complex(np.sum(lam)) - p["trX"]) / max(1.0, abs(p["trX"])); e2b = abs(complex(np.sum(lam * lam)) - p["trX2"]) / max(1.0, abs(p["trX2"]))
                m_eps, ms, c3, Ems, Tms = census(lam, Fabs)
                for nm, ok in (("c1", e1 <= 1e-10), ("c2a", e2a <= 1e-10), ("c2b", e2b <= 1e-10), ("c3", c3 is not False)):
                    if not ok: fails.append(f"n {n} s {s} k {k} {nm}: e1 {e1:.1e} e2a {e2a:.1e} e2b {e2b:.1e} E {Ems:.1e} T {Tms:.1e}")
                sec.append(dict(k=k, m={str(e): m_eps[e] for e in EPS}, mstar=ms, c3=c3, e1=e1, e2a=e2a, e2b=e2b, neg=p["neg"], maxabs=float(np.max(np.abs(lam))), min1p=float(np.min(np.abs(1 + lam)))))
            mx = {e: max(x["m"][str(e)] for x in sec) for e in EPS}; sm = {e: sum(x["m"][str(e)] for x in sec) for e in EPS}
            print(f"n {n:2d} N {N:4d} s {s:4.2f}: F {F:+.6e}; max_k m(1e-6/1e-8/1e-10) {mx[1e-6]}/{mx[1e-8]}/{mx[1e-10]} (m/N {mx[1e-10] / N:.3f}); sum_k m(1e-10) {sm[1e-10]}; "
                  f"max|lam| {max(x['maxabs'] for x in sec):.2e}; neg {sum(x['neg'] for x in sec)}; max e1 {max(x['e1'] for x in sec):.1e} (min|1+lam| {min(x['min1p'] for x in sec):.1e}) e2 {max(max(x['e2a'], x['e2b']) for x in sec):.1e}; "
                  f"c3 {sum(x['c3'] is True for x in sec)} pass / {sum(x['c3'] is False for x in sec)} fail / {sum(x['c3'] is None for x in sec)} n.a. ({time.time() - t0:.0f} s, RSS {rss():.2f} GiB)", flush=True)
            rows.append(dict(s=s, F=F, N=N, maxm={str(e): mx[e] for e in EPS}, summ={str(e): sm[e] for e in EPS}, sectors=sec))
        res[str(n)] = rows; json.dump(res, open(OUT, "w"), indent=1); del Td, B1d, Ad
    print("CONTROL FAILS:" if fails else "controls (c1)-(c3): all PASS", flush=True); [print("  ", f) for f in fails[:40]]
if mode in ("RUN", "FIT"):
    res = json.load(open(OUT)); ns = sorted(int(n) for n in res if int(n) <= 28); stop = False
    for i, s in enumerate(S_LIST):
        for e in EPS:
            y = np.log([res[str(n)][i]["maxm"][str(e)] for n in ns]); x = np.log(ns); A = np.vstack([np.ones_like(x), x]).T
            coef, *_ = np.linalg.lstsq(A, y, rcond=None); r = y - A @ coef; dof = max(1, len(ns) - 2); sig = np.sqrt(r @ r / dof)
            x0 = np.log(32); se = sig * np.sqrt(1 + 1 / len(ns) + (x0 - x.mean()) ** 2 / np.sum((x - x.mean()) ** 2)); p = coef[0] + coef[1] * x0
            band = (np.exp(p - 2 * se), np.exp(p + 2 * se)); tag = ""
            if e == 1e-10:
                stop |= coef[1] >= 1.8; tag = "  <- STOP RULE" + (" FIRES" if coef[1] >= 1.8 else " clear")
                if "32" in res: m32 = res["32"][i]["maxm"][str(e)]; tag += f"; n32 m {m32} {'INSIDE' if band[0] <= m32 <= band[1] else 'OUTSIDE (report before K1)'} band"
            print(f"FIT s {s:4.2f} eps {e:.0e}: n {ns} max_k m {[res[str(n)][i]['maxm'][str(e)] for n in ns]} slope {coef[1]:.2f}; n32 predicted {np.exp(p):.0f}, 2-sigma [{band[0]:.0f}, {band[1]:.0f}]{tag}", flush=True)
    print(f"GROWTH RULE (slope of max_k m(1e-10) >= 1.8 at any s -> STOP): {'STOP' if stop else 'PROCEED to K1 (needs the Bridge GO)'}", flush=True)
