"""EXP-102 G4-K K1 POST-RESULT diagnostics (written after G4_K1_ctrl.out; descriptive): why k1 (s 0.25), k3 (s 3) and k5 fired.
 D1 k1: dense self-consistency floor Ad@(Bb@v) - Ad@(B1@v) vs Ad@((Bb - B1)@v), against FFT - dense, absolute, at s 0.25 / 3 (n 12)
 D2 k5: size of the linear coefficient Lam_c against Sum 2ww |K| (A4.2: the n = 1 single-factor sum is an empty sum, i.e. 0), s 1, n 16
 D3 k3: n 16 s 3, per sector, the near -1 Ritz value at m 32 vs m 64 vs dense, and its log|1 + lambda| share of F32 - F64        [model: Opus 5.5]"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = [sys.argv[0], "NONE"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp102_g4_K1.py")).read())
rng = np.random.default_rng(7); n = 12; Td = X.PTorus(n, n, 2, dense=True); B1d = Td.B1(); K = KT(n, 2)
for s in (0.25, 3.0):
    Bb = Td.inner(1.0, 0.5 + 1j * s); K.set_beta(0.5 + 1j * s); k = 1; Ad = np.linalg.inv(B1d[k]); v = (rng.standard_normal((n, n)) + 0j).reshape(-1)
    d1 = Ad @ ((Bb[k] - B1d[k]) @ v); d2 = Ad @ (Bb[k] @ v) - Ad @ (B1d[k] @ v); f = K.Xv(k, v.reshape(n, n)).reshape(-1)
    print(f"D1 n 12 s {s} k 1: |Xv| {np.linalg.norm(d1):.2e}; dense self-diff {np.linalg.norm(d1 - d2):.2e}; FFT - dense {np.linalg.norm(f - d1):.2e}; FFT - dense(2) {np.linalg.norm(f - d2):.2e}; |B1 v| {np.linalg.norm(B1d[k] @ v):.2e}", flush=True)
K = KT(16, 2); K.set_beta(0.5 + 1j * 1.0)
x, w = leggauss(40)
for c in K.C[:4]:
    print(f"D2 n 16 s 1 class {c}: |Lam_c| {np.linalg.norm(K.Lam[c]):.2e}  vs  |K_c(1/2+i)| {np.linalg.norm(K.T.sl[c].K(0.5 + 1j)):.2e};  |Tq(c,c)| {np.linalg.norm(K.Tq[(c, c)]):.2e}", flush=True)
ref = dense_ref(16, 2, (3.0,)); K.set_beta(0.5 + 3j)
for k in (0, 1, 15):
    f32, l32, _ = K.F(k, 32); f64, l64, _ = K.F(k, 64); ld = ref[3.0][k][2]
    i32 = np.argmin(np.abs(1 + l32)); i64 = np.argmin(np.abs(1 + l64)); idn = np.argmin(np.abs(1 + ld))
    print(f"D3 n 16 s 3 k {k}: 1+lam0: m32 {1 + l32[i32]:.6e}, m64 {1 + l64[i64]:.6e}, dense eig {1 + ld[idn]:.6e}; dlog|1+lam0| (32-64) {np.log(abs(1 + l32[i32])) - np.log(abs(1 + l64[i64])):+.2e}; F32 - F64 {f32 - f64:+.2e}; F32 - dense slogdet {f32 - ref[3.0][k][1]:+.2e}", flush=True)
# D1b (added after D1-D3 printed): is the k1 gap at s 0.25 the noise of the analytically-empty linear term? FFT with Lam forced to 0 vs FFT vs dense.
n = 12; K = KT(n, 2)
for s in (0.25, 3.0):
    Bb = Td.inner(1.0, 0.5 + 1j * s); K.set_beta(0.5 + 1j * s); e = []
    for k in (0, 1, 5):
        Ad = np.linalg.inv(B1d[k]); v = (rng.standard_normal((n, n)) + 0j); d1 = Ad @ ((Bb[k] - B1d[k]) @ v.reshape(-1)); f = K.Xv(k, v).reshape(-1)
        L0 = dict(K.Lam); K.Lam = {c: 0 * L0[c] for c in L0}; f0 = K.Xv(k, v).reshape(-1); K.Lam = L0
        e.append(f"k{k}: FFT-dense {np.linalg.norm(f - d1):.1e}, FFT(Lam=0)-dense {np.linalg.norm(f0 - d1):.1e}, FFT-FFT(Lam=0) {np.linalg.norm(f - f0):.1e}")
    print(f"D1b n 12 s {s}: " + "; ".join(e), flush=True)
