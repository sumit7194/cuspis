"""EXP-102 Bridge 4: memory-lean kernels_3d for G3 at n = 512. Same maths as exp102_core.kernels_3d, but the y-sector convolutions run in blocks of
x-rows, B is overwritten in place by its FFT inverse, and B itself is not returned. Peak about 3 arrays of (Ny, L, L) float64.
  CTRL n    : blocked == naive (g, Binv, Sig) to <= 1e-14 rel, at n = 128 and 256; peak RSS measured for each
  G3 n      : A_trace pair dk_A at n (W 2 / 4) on the ladder cpts 12 / 24 / 48, with the blocked kernels; peak RSS            [model: Opus 5.5]"""
import sys, os, json, time, resource, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import exp102_core as X
def rss_gib(): return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 30          # macOS: bytes
def kernels_blocked(L, Ny, m2IR=0.0, zexcl=True, bx=16):
    g = np.empty((Ny, L, L))
    for p in range(Ny): g[p] = X.kernel(L, m2IR + 2 - 2 * np.cos(2 * np.pi * p / Ny), zexcl and p == 0)
    B = np.empty_like(g)
    for x0 in range(0, L, bx):
        gf = np.fft.fft(g[:, x0:x0 + bx, :], axis=0); B[:, x0:x0 + bx, :] = np.real(np.fft.ifft(gf * gf, axis=0)) * 2.0 / Ny
    for p in range(Ny): B[p] = np.real(np.fft.ifft2(1.0 / np.fft.fft2(B[p])))            # in place: B -> Binv
    Sig = np.empty_like(g)
    for x0 in range(0, L, bx):
        bf = np.fft.fft(B[:, x0:x0 + bx, :], axis=0); bf *= np.fft.fft(g[:, x0:x0 + bx, :], axis=0); Sig[:, x0:x0 + bx, :] = np.real(np.fft.ifft(bf, axis=0)) * 4.0 / Ny
    return g, None, B, Sig
mode, n = sys.argv[1], int(sys.argv[2]); out = {}
if mode == "CTRL":
    t = time.time(); kb = kernels_blocked(n, n); tb = time.time() - t; rb = rss_gib()
    t = time.time(); kn = X.kernels_3d(n, n); tn = time.time() - t; rn = rss_gib()
    e = {nm: float(np.abs(a - b).max() / np.abs(b).max()) for nm, a, b in (("g", kb[0], kn[0]), ("Binv", kb[2], kn[2]), ("Sig", kb[3], kn[3]))}
    ok = all(v <= 1e-14 for v in e.values())
    print(f"n {n}: blocked == naive: {e} -> {'PASS' if ok else 'FAIL'} (<= 1e-14); blocked {tb:.0f} s, peak RSS after blocked {rb:.2f} GiB; naive {tn:.0f} s, peak after naive {rn:.2f} GiB", flush=True)
    json.dump(dict(n=n, err=e, ok=ok, rss_blocked=rb, rss_after_naive=rn, sec_blocked=tb, sec_naive=tn), open(os.path.join(HERE, "exp081d_results", "exp102", f"A7_kern_ctrl_{n}.json"), "w"), indent=1)
if mode == "G3":
    t = time.time(); kern = kernels_blocked(n, n); print(f"n {n}: blocked kernels {time.time() - t:.0f} s, peak RSS {rss_gib():.2f} GiB", flush=True); res = {}
    for c in (12, 24, 48):
        row = {W: X.A_trace_adapt(X.PTorus(n, n, W), kern, cpts=c)[0] for W in (2, 4)}; res[c] = dict(A2=row[2], A4=row[4], dk_A=-(row[2] - row[4]) / n / 0.25)
        print(f"G3 n {n} cpts {c}: A(2) {row[2]:+.12e} A(4) {row[4]:+.12e} dk_A {res[c]['dk_A']:+.12e}  (peak RSS {rss_gib():.2f} GiB, {time.time() - t:.0f} s)", flush=True)
    json.dump(dict(n=n, res=res, rss=rss_gib()), open(os.path.join(HERE, "exp081d_results", "exp102", f"A7_G3_n{n}.json"), "w"), indent=1)
