"""EXP-102 G4-K K1 POST-RESULT diagnostic 2 (after G4_K1_ctrl2.out; descriptive): where does the k1' s 0.25 gap (4.8-5.9 x the derived
bound) come from? Split X v = B1^-1 (dB v): (a) dB_FFT v vs dB_dense v; (b) FFT B1^-1 vs dense inv(B1) applied to the SAME vector;
and the condition number of B1_k, which the registered bound left out.   [model: Opus 5.5]"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = [sys.argv[0], "NONE"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp102_g4_K1.py")).read())
for n in (12, 16):
    Td = X.PTorus(n, n, 2, dense=True); B1d = Td.B1(); Bb = Td.inner(1.0, 0.5 + 0.25j); K = KT(n, 2); K.set_beta(0.5 + 0.25j); rows = []
    for k in range(n):
        Ad = np.linalg.inv(B1d[k]); kap = np.linalg.cond(B1d[k]); worst = None
        for i in range(3):
            v = vrand(n, 0.25, k, i); dd = (Bb[k] - B1d[k]) @ v.reshape(-1); df = K.dB(k, v).reshape(-1)
            Xd = Ad @ dd; Xf = IF2(F2(df.reshape(n, n)) * K.Bih[k]).reshape(-1); Xmix = IF2(F2(dd.reshape(n, n)) * K.Bih[k]).reshape(-1)
            a = np.linalg.norm(Ad @ (df - dd)); b = np.linalg.norm(Xmix - Xd); tot = np.linalg.norm(Xf - Xd); b0 = k1bound(K, k, v, np.linalg.norm(Xf))[0]
            if worst is None or tot / b0 > worst[0]: worst = (tot / b0, a, b, tot, b0, np.linalg.norm(df - dd), np.linalg.norm(dd))
        rows.append((k, kap) + worst)
    rows.sort(key=lambda r: -r[2])
    for k, kap, r, a, b, tot, b0, ddb, ndd in rows[:4]:
        print(f"n {n} k {k:2d}: cond(B1) {kap:.1e}; gap/bound {r:.2f}; |gap| {tot:.1e} = via dB {a:.1e} (|dB_fft - dB_dense| {ddb:.1e} of |dB v| {ndd:.1e}) + via B1^-1 {b:.1e}; bound {b0:.1e}", flush=True)
# D2b (added after the split printed): dense REFORMULATED dB (same Lam / Tq pieces as FFT, dense matrices, NO G0 o G0 background)
# vs (i) the FFT matvec and (ii) the original dense inner - B1. If (ii) ~ the gap and (i) ~ u, the gap is the original dense route.
for n in (12, 16):
    Td = X.PTorus(n, n, 2, dense=True); B1d = Td.B1(); Bb = Td.inner(1.0, 0.5 + 0.25j); K = KT(n, 2); K.set_beta(0.5 + 0.25j)
    Ad_ = {c: Td.sl[c].A for c in K.C}; G0 = [Td.sl[p].G0 for p in range(n)]; out = []
    for k in (3, 8, 11 % n):
        D = np.zeros((Td.N, Td.N), dtype=complex)
        for r in range(n):
            c = cls(r, n); d = cls((k - r) % n, n); A = Ad_[c]; D += G0[(k - r) % n] * (A @ K.Lam[c] @ A.T)
            V = (A[:, :, None] * Ad_[d][:, None, :]).reshape(Td.N, -1); D += V @ K.Tq[(c, d)] @ V.T
        D /= n; v = vrand(n, 0.25, k, 0).reshape(-1)
        a = np.linalg.norm(D @ v - K.dB(k, v.reshape(n, n)).reshape(-1)); b = np.linalg.norm(D @ v - (Bb[k] - B1d[k]) @ v)
        out.append(f"k {k}: |reform - FFT| {a:.1e}, |reform - orig dense| {b:.1e}, |dB v| {np.linalg.norm(D @ v):.1e}")
    print(f"D2b n {n} s 0.25: " + "; ".join(out), flush=True)
