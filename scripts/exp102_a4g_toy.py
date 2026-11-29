"""EXP-102 A4g toy (derivation check, no lattice object): does the C-line n = 1 derivative need a boundary-pole term?
f_c(beta) = 1/(e^{2 pi i beta} - c) has poles at e^{2 pi i beta} = c. Exact: Sum_{q=0}^{n-1} 1/(w^q - c) = n c^{n-1}/(1 - c^n), w = e^{2 pi i/n}, so
S(n) = Sum_{q=1}^{n-1} f(q/n) = n c^{n-1}/(1 - c^n) - 1/(1 - c), continued in n through c^n = e^{n log c} (exponential type |arg c| < pi: Carlson-admissible).
 (A) boundary poles: c = e^{-2 pi sigma} (poles at beta = i sigma + Z, ON Re beta = 0 and 1), sigma = 0.3 ... 7 (large sigma = large residue relative to f on the line).
 (B) must-fail: c = e^{-2 pi sigma + 2 pi i theta} (poles at Re beta = theta, INSIDE the strip). The C-line should MISS these.
C-line: dS/dn(1) =? Int_R ds (pi/2)/cosh^2(pi s) f(1/2 + i s).  Also the 4-term midpoint Abel-Plana at n = 2..5 against the exact integer sums.   [model: Opus 5.5]"""
import mpmath as mp
mp.mp.dps = 40
def f(b, c): return 1 / (mp.exp(2j * mp.pi * b) - c)
def S(n, c): return n * c ** (n - 1) / (1 - c ** n) - 1 / (1 - c)
def dS1(c): return mp.diff(lambda n: S(n, c), 1)
def Cline(c): return mp.quad(lambda s: mp.pi / 2 / mp.cosh(mp.pi * s) ** 2 * f(0.5 + 1j * s, c), [-mp.inf, -2, 0, 2, mp.inf])
def AP4(n, c):          # midpoint Abel-Plana, eps = 1/(2n)
    e = mp.mpf(1) / (2 * n)
    I = n * mp.quad(lambda x: f(x, c), [e, 1 - e])
    T = mp.quad(lambda t: -1j * n * (f(e + 1j * t, c) - f(e - 1j * t, c) - f(1 - e + 1j * t, c) + f(1 - e - 1j * t, c)) / (mp.exp(2 * mp.pi * n * t) + 1), [0, 1, mp.inf])
    return I + T
def honest(n, c): return mp.fsum(f(mp.mpf(q) / n, c) for q in range(1, n))
print("(A) boundary poles at beta = i sigma (+Z):")
for sg in (0.3, 1.0, 3.0, 5.0, 7.0):
    c = mp.exp(-2 * mp.pi * sg); a, b = dS1(c), Cline(c); res = 1 / (2j * mp.pi * c)
    apm = max(abs(AP4(n, c) - honest(n, c)) for n in (2, 3, 4, 5))
    print(f"  sigma {sg:4.1f}: dS/dn(1) {mp.nstr(a, 15):>28s}  C-line {mp.nstr(b, 15):>28s}  |diff| {mp.nstr(abs(a - b), 3):>8s}  |Res_beta| {mp.nstr(abs(res), 3):>9s}  max|AP4-honest| n=2..5 {mp.nstr(apm, 3)}")
print("(B) must-fail: poles inside the strip at Re beta = theta:")
for sg, th in ((1.0, 0.3), (3.0, 0.3), (1.0, 0.1)):
    c = mp.exp(-2 * mp.pi * sg + 2j * mp.pi * th); a, b = dS1(c), Cline(c)
    print(f"  sigma {sg:4.1f} theta {th}: dS/dn(1) {mp.nstr(a, 12):>34s}  C-line {mp.nstr(b, 12):>34s}  |diff| {mp.nstr(abs(a - b), 3)}  |dS/dn| {mp.nstr(abs(a), 3)}")
# (B) did NOT fire (recorded verbatim in A4g_toy.out run 1): the n = 1 derivative is LOCAL to Re beta = 1/2. AP_n[f] is non-analytic in n only where
# a pole crosses the region edge Re beta = 1/(2n), i.e. at n = 1/(2 theta) > 1, so near n = 1 it is the admissible continuation. (B) was a check that could not fail.
# (C) the control that CAN fire: the same integer values, continued with a NON-admissible factor e^{2 pi i k n} (type 2 pi k >= pi). The C-line must miss it.
print("(C) must-fail: non-admissible continuation S_k(n) = S(n) with c^n -> c^n e^{2 pi i k n} (equal at every integer n):")
def Sk(n, c, k): ck = lambda m: c ** m * mp.exp(2j * mp.pi * k * m); return n * ck(n - 1) / (1 - ck(n)) - 1 / (1 - c)
for sg, k in ((1.0, 1), (3.0, 1), (1.0, 2)):
    c = mp.exp(-2 * mp.pi * sg); a = mp.diff(lambda n: Sk(n, c, k), 1); b = Cline(c)
    ints = max(abs(Sk(n, c, k) - S(n, c)) for n in (2, 3, 4, 5))
    print(f"  sigma {sg:4.1f} k {k}: dS_k/dn(1) {mp.nstr(a, 12):>34s}  C-line {mp.nstr(b, 12):>30s}  |diff| {mp.nstr(abs(a - b), 3)}  (integers agree to {mp.nstr(ints, 3)})")
print("(D) comparator plant: C-line x (1 + 1e-10) at sigma 7 must show |diff| ~ 4e-9:")
c = mp.exp(-2 * mp.pi * 7); print(f"  |diff| {mp.nstr(abs(dS1(c) - Cline(c) * (1 + mp.mpf('1e-10'))), 3)}")
