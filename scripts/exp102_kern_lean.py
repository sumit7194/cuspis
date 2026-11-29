"""EXP-102 Bridge 4 (lean): kernels for A_trace with ONE (Ny, L, L) float64 array stored. g is recomputed per x-block (X.kernel, identical calls);
B is built blockwise, inverted in place per sector (B -> Binv), then Sig overwrites Binv block by block (Sig[:, xb] needs only Binv[:, xb] and g[:, xb]).
Returned as (G, None, None, Sig) with G a lazy per-sector kernel provider, which A_trace_adapt indexes as g[p].
  CTRL n : lean == exp102_kern_blocked (current blocked) BITWISE for Sig and g, at n = 128 and 256; peak RSS
  G3 n   : the A5 / A6.5 ladder at n (cpts 12 / 24 / 48, W 2 / 4), peak RSS                                                [model: Opus 5.5]"""
import sys, os, json, time, resource, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import exp102_core as X
def rss_gib(): return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 30
class LazyG:
    def __init__(s, L, Ny, m2IR=0.0, zexcl=True): s.L, s.Ny, s.m2IR, s.zexcl = L, Ny, m2IR, zexcl
    def __getitem__(s, p): return X.kernel(s.L, s.m2IR + 2 - 2 * np.cos(2 * np.pi * p / s.Ny), s.zexcl and p == 0)
    def rows(s, x0, x1):
        out = np.empty((s.Ny, x1 - x0, s.L))
        for p in range(s.Ny): out[p] = s[p][x0:x1]
        return out
def kernels_lean(L, Ny, m2IR=0.0, zexcl=True, bx=16):
    G = LazyG(L, Ny, m2IR, zexcl); A = np.empty((Ny, L, L))
    for x0 in range(0, L, bx):
        gf = np.fft.fft(G.rows(x0, x0 + bx), axis=0); A[:, x0:x0 + bx, :] = np.real(np.fft.ifft(gf * gf, axis=0)) * 2.0 / Ny
    for p in range(Ny): A[p] = np.real(np.fft.ifft2(1.0 / np.fft.fft2(A[p])))
    for x0 in range(0, L, bx):
        bf = np.fft.fft(A[:, x0:x0 + bx, :], axis=0); bf *= np.fft.fft(G.rows(x0, x0 + bx), axis=0); A[:, x0:x0 + bx, :] = np.real(np.fft.ifft(bf, axis=0)) * 4.0 / Ny
    return G, None, None, A
mode, n = sys.argv[1], int(sys.argv[2])
if mode == "CTRL":
    exec(open(os.path.join(HERE, "exp102_kern_blocked.py")).read().split("mode, n = sys.argv")[0])          # kernels_blocked (current)
    t = time.time(); kl = kernels_lean(n, n); tl = time.time() - t; rl = rss_gib()
    kb = kernels_blocked(n, n); okS = np.array_equal(kl[3], kb[3]); okg = all(np.array_equal(kl[0][p], kb[0][p]) for p in range(n))
    print(f"n {n}: lean == current blocked: Sig bitwise {okS}, g bitwise {okg} -> {'PASS' if okS and okg else 'FAIL'}; lean {tl:.0f} s, peak RSS after lean {rl:.2f} GiB", flush=True)
    json.dump(dict(n=n, sig_bitwise=bool(okS), g_bitwise=bool(okg), rss_lean=rl, sec=tl), open(os.path.join(HERE, "exp081d_results", "exp102", f"A7_kern_lean_ctrl_{n}.json"), "w"), indent=1)
if mode == "G3":          # tori first (their unused per-slice .g stripped: never read; grep), then the lean kernels, so the two never coexist
    t = time.time(); Ts = {W: X.PTorus(n, n, W) for W in (2, 4)}
    for T in Ts.values():
        for sl in set(T.sl): sl.__dict__.pop("g", None)
    kern = kernels_lean(n, n); print(f"n {n}: tori + lean kernels {time.time() - t:.0f} s, peak RSS {rss_gib():.2f} GiB", flush=True); res = {}
    ref = json.load(open(os.path.join(HERE, "exp081d_results", "exp102", "G3_A5.json")))["res"].get(str(n))
    for c in (12, 24, 48):
        row = {W: X.A_trace_adapt(Ts[W], kern, cpts=c)[0] for W in (2, 4)}; res[c] = dict(A2=row[2], A4=row[4], dk_A=-(row[2] - row[4]) / n / 0.25)
        cmp = f"; vs A5 naive {res[c]['dk_A'] - ref[str(c)]['dk_A']:+.1e}" if ref else ""
        print(f"G3 n {n} cpts {c}: A(2) {row[2]:+.12e} A(4) {row[4]:+.12e} dk_A {res[c]['dk_A']:+.12e}{cmp}  (peak RSS {rss_gib():.2f} GiB, {time.time() - t:.0f} s)", flush=True)
        json.dump(dict(n=n, res=res, rss=rss_gib()), open(os.path.join(HERE, "exp081d_results", "exp102", f"A7_G3_n{n}.json"), "w"), indent=1)
