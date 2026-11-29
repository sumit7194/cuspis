"""EXP-102 A5 G2/G3 FAIL diagnostic (descriptive; "why did it fire"): poles of K(a) on or near the C-line Re a = 1/2 on small periodic tori.
Pencil det(I + M C(z)) = 0 (as sigma3d.Slice._poles) with ALL finite roots kept; a root z = -r (r > 0) is a pole at a = 1/2 + i s, s = -ln(r)/(2 pi)
(r < 1) or 1/2 - i s (r > 1). Also max|K(1/2 + is)| on a fine s grid.   [model: Opus 5.5]"""
import sys, os, numpy as np, scipy.linalg as sla
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import exp102_core as X
def roots(sl):
    W = sl.W; n2 = 2 * W; C1 = np.zeros((n2, n2)); C0 = np.zeros((n2, n2)); Cm = np.zeros((n2, n2))
    for j in range(W): C1[2 * j + 1, 2 * j] = -1; C0[2 * j + 1, 2 * j] = 1; Cm[2 * j, 2 * j + 1] = -1; C0[2 * j, 2 * j + 1] = 1
    A2, A1, A0 = sl.M @ C1, np.eye(n2) + sl.M @ C0, sl.M @ Cm; Z = np.zeros((n2, n2)); I = np.eye(n2)
    ev = sla.eig(np.block([[Z, I], [-A0, -A1]]), np.block([[I, Z], [Z, A2]]), right=False); return ev[np.isfinite(ev)]
for nm, T in (("T12W2", X.PTorus(12, 12, 2, dense=True)), ("T12W4", X.PTorus(12, 12, 4, dense=True)), ("T32W4", X.PTorus(32, 32, 4)), ("T64W4", X.PTorus(64, 64, 4))):
    worst = []
    for p, sl in enumerate(T.sl[: T.Ny // 2 + 1]):
        ev = roots(sl); neg = [z for z in ev if abs(z.imag) < 1e-8 * abs(z) and z.real < 0]
        cl = min([abs(np.log(abs(z))) for z in ev] + [9e9])            # |z| = 1 roots: poles on the REAL a axis
        ss = np.linspace(0, 6, 3001); kmax = max(np.abs(sl.K(0.5 + 1j * s)).max() for s in ss)
        worst.append((p, sorted(-np.log(abs(z.real)) / (2 * np.pi) for z in neg), cl, kmax))
    print(f"== {nm}:", flush=True)
    for p, sneg, cl, kmax in worst:
        print(f"   sector {p:2d}: negative-real roots -> poles ON Re a = 1/2 at s = {[round(x, 4) for x in sneg]};  min |ln|z|| over all roots {cl:.2e};  max|K(1/2+is)|, s in [0,6]: {kmax:.2e}", flush=True)
