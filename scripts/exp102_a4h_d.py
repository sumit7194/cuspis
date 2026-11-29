"""EXP-102 A4h(d) (registration a042c7c): the matrix-level sum rule at B0W4, E_k = C[dB_k] + 2 Qdot_k, per y-sector k.
C[dB] on the G1 run-4 line (cline_nodes(12, SEG_EXT), 120 nodes; S.inner npt 40 for s < 1.5, inner_path h 0.125 for s <= 12, h 0.5 beyond; run-4 pole set),
Qdot_k = C[(1/Ny) Sum_p Delta_p(1/2+is) o Delta_{k-p}(1/2-is)] (Woodbury Delta, sector conv as TB_node) on the SAME 120 nodes, and on cpts 24 (240 nodes).
Controls: 2 Sum_k Tr(Ainv_k Qdot_k) on the 48-node line == stored rhs (normalisation); Sum_k Tr(Ainv_k C[dB_k]) == the G1 run-4 C[Tr M] (<= 1e-8).
Plant: sector of largest |Tr(Ainv_k C[dB_k])|, dB x (1 + 1e-6): E changes there only.   [model: Opus 5.5]"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sigma3d as S3, exp102_core as X
if os.environ.get("CUSPIS_081E") or os.environ.get("CUSPIS_087"): print("REFUSE: CUSPIS flags set"); sys.exit(2)
_a = sys.argv; sys.argv = [sys.argv[0]]; exec(open(os.path.join(HERE, "exp102_a43.py")).read().split("S = S3.Strip3D")[0]); sys.argv = _a
D = os.path.join(HERE, "exp081d_results", "exp102"); RHS = json.load(open(os.path.join(HERE, "exp081d_results", "exp102a", "Q_B0W4.json")))["rhs"]; C1R4 = 14.548157508504
S = S3.Strip3D(20, 8, 16, [8, 9, 10, 11], 3, s_cut=np.inf)
for sl in S.sl:
    sl.s = relaxed_s(sl); sl.Rp = [sl.residue_K(1j * x, rad=1e-3, M=64) for x in sl.s]; sl.Rm = [sl.residue_K(-1j * x, rad=1e-3, M=64) for x in sl.s]
Ny = S.Ny; B1 = S.B1(); A = np.array([np.linalg.inv(B1[k]) for k in range(Ny)])
def Qnode(s):
    Dp = np.array([sl.G(0.5 + 1j * s) - sl.G0 for sl in S.sl]); Dm = np.array([sl.G(0.5 - 1j * s) - sl.G0 for sl in S.sl]); Q = np.zeros_like(Dp); S.conv_into(Q, Dp, Dm, 1.0 / Ny); return Q
def Qline(nodes): return sum(w * Qnode(s) for s, w in nodes)
tr = lambda Mk: np.array([complex(np.trace(A[k] @ Mk[k])) for k in range(Ny)])
t = time.time(); Q48 = Qline(X.cline_nodes(12, (0.0, 0.5, 1.5, 3.0, 6.0))); r48 = 2 * tr(Q48).sum().real; e = abs(r48 - RHS) / abs(RHS)
print(f"control (normalisation): 2 Sum_k Tr(Ainv Qdot) on the 48-node line {r48!r} vs stored rhs {RHS!r}: rel {e:.1e} -> {'PASS' if e <= 1e-10 else 'FAIL'} ({time.time() - t:.0f} s)", flush=True)
N120 = X.cline_nodes(12, X.SEG_EXT); Q120 = Qline(N120); Q240 = Qline(X.cline_nodes(24, X.SEG_EXT))
print(f"Qdot: 2 Tr on 120 nodes {2 * tr(Q120).sum().real!r}, on 240 nodes {2 * tr(Q240).sum().real!r}; matrix drift max|Q120 - Q240|/max|Q240| {np.abs(Q120 - Q240).max() / np.abs(Q240).max():.1e}", flush=True)
CdB = np.zeros_like(Q120); T0 = time.time()
for i, (s, w) in enumerate(N120):
    b = 0.5 + 1j * s; Bb = S.inner(1.0, b) if s < 1.5 else X.inner_path(S, 1.0, b, 0.125 if s <= 12 else 0.5, 10); CdB += w * (Bb - B1); del Bb
    if i % 10 == 9: print(f"[{time.time() - T0:5.0f} s] {i + 1}/120 nodes (s {s:.3f})", flush=True)
tdB = tr(CdB); c = tdB.sum().real; ec = abs(c - C1R4) / C1R4
print(f"control: Sum_k Tr(Ainv C[dB]) {c!r} vs G1 run-4 C[Tr M] {C1R4!r}: rel {ec:.1e} -> {'PASS' if ec <= 1e-8 else 'FAIL'}", flush=True)
res = {}
for nm, Qd in (("Q120", Q120), ("Q240", Q240)):
    E = CdB + 2 * Qd; tE = tr(E); res[nm] = []
    print(f"--- E = C[dB] + 2 Qdot ({nm}); total Tr(Ainv E) = {tE.sum().real:+.6e} (gap C[TrM] + 2Tr(Ainv Qdot))", flush=True)
    for k in range(Ny):
        nE, nQ = np.abs(E[k]).max(), np.abs(2 * Qd[k]).max(); i, j = np.unravel_index(np.argmax(np.abs(E[k])), E[k].shape)
        res[nm].append(dict(k=k, rel=nE / nQ, trE=tE[k].real, trE_im=tE[k].imag, argmax=[int(i), int(j)], ImE=float(np.abs(E[k].imag).max() / nQ)))
        print(f"  sector {k:2d}: max|E|/max|2Qdot| {nE / nQ:.2e}  Tr(Ainv E) {tE[k].real:+.3e}  (argmax site pair {i},{j}: x {i // 8},{j // 8} t {i % 8},{j % 8})", flush=True)
kp = int(np.argmax(np.abs(tdB.real))); Ep = CdB.copy(); Ep[kp] *= (1 + 1e-6); Ep += 2 * Q120; E0 = CdB + 2 * Q120
ch = [np.abs(Ep[k] - E0[k]).max() for k in range(Ny)]; pred = 1e-6 * np.abs(CdB[kp]).max(); ok = all(ch[k] == 0 for k in range(Ny) if k != kp) and abs(ch[kp] - pred) <= 0.1 * pred
print(f"plant: sector {kp} dB x (1 + 1e-6): change there {ch[kp]:.3e} (pred {pred:.3e}), elsewhere max {max(ch[k] for k in range(Ny) if k != kp):.1e} -> {'PASS' if ok else 'FAIL'}", flush=True)
np.save(os.path.join(D, "A4h_d_CdB.npy"), CdB); np.save(os.path.join(D, "A4h_d_Q120.npy"), Q120)
json.dump(dict(ctrl_rhs=e, ctrl_C=ec, C=c, sectors=res, plant=dict(k=kp, ok=bool(ok))), open(os.path.join(D, "A4h_d.json"), "w"), indent=1, default=float)
