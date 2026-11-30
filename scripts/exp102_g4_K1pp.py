"""EXP-102 G4-K.2c: k1'' (FFT float64 vs the ORIGINAL dense route in arb) and the HP sign test. Registration: notes G4-K.2c + its amendment.
  PRE3 : the k1'' plant's predicted ratio (FFT only; no reference)
  K1PP : known-answer (n 12, s 1), gate (n 12 / 16, s 0.25), plant, and the descriptive residue-input floor
  SIGN : known-answer (n 12, s 1) and the sign reading at s 7 / 8, 300 and 600 bits (residues 'f64' primary, 'hp' alongside)   [model: Opus 5.5]"""
import sys, os, json, time, numpy as np, flint
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); _mode = sys.argv[1]; sys.argv = [sys.argv[0], "NONE"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp102_g4_K1.py")).read())
import exp102_hp as H
from flint import acb, acb_mat, arb
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exp081d_results", "exp102"); P2 = json.load(open(os.path.join(R, "G4_K1_precheck2.json")))
def col(v): return acb_mat([[acb(z.real, z.imag)] for z in v.reshape(-1)])
def tonp(M): return np.array([complex(float(e.real.mid()), float(e.imag.mid())) for e in M.entries()])
def hpX(hp, D, k, v): return tonp(hp.B1m(k).solve(D[k] * col(v)))
def plantK(K):
    c = max(K.npieces.values()) + 4 * np.log2(K.L * K.L); K.Lam[1] = K.Lam[1] + 1000 * c * U_ * K.LamAbs[1]
fails = []
if _mode == "PRE3":
    n = 12; K = KT(n, 2); K.set_beta(0.5 + 0.25j); v = vrand(n, 0.25, 1, 0); a = K.Xv(1, v); plantK(K); b = K.Xv(1, v)
    r = np.linalg.norm(b - a) / P2["k1"]["12"][3]; json.dump(dict(ratio=r), open(os.path.join(R, "G4_K1pp_pre3.json"), "w"))
    print(f"PRE3 k1'' plant: Lam_1 += 1000 c u Lam_abs_1 at n 12 s 0.25 k 1 v0: |Delta Xv| {np.linalg.norm(b - a):.2e} / bound {P2['k1']['12'][3]:.2e} -> predicted ratio {r:.2f}", flush=True)
if _mode == "K1PP":
    pr = json.load(open(os.path.join(R, "G4_K1pp_pre3.json")))["ratio"]
    for n, s_ in ((12, 1.0), (12, 0.25), (16, 0.25)):
        t = time.time(); hp = H.HP(n, 2, 300, residues="f64"); D = hp.dB(0.5 + 1j * s_); K = KT(n, 2); K.set_beta(0.5 + 1j * s_); worst = 0.0
        for k in hp.C:
            for i in range(3):
                v = vrand(n, s_, k, i); h = hpX(hp, D, k, v); f = K.Xv(k, v).reshape(-1); g = np.linalg.norm(f - h)
                worst = max(worst, g / np.linalg.norm(h) if s_ == 1.0 else g / P2["k1"][str(n)][k * 3 + i])
        if s_ == 1.0: chk(f"k1'' known-answer n {n} s 1: FFT == HP original route, 1e-12 rel", worst <= 1e-12, f"max rel {worst:.1e} ({time.time() - t:.0f} s)", fails)
        else: chk(f"k1'' n {n} s 0.25: |FFT - HP original| <= c u |y_abs| + 10 u |Xv| (derived, abs)", worst <= 1.0, f"max gap / bound {worst:.2e} ({time.time() - t:.0f} s)", fails)
        if n == 12 and s_ == 0.25:
            v = vrand(n, 0.25, 1, 0); h = hpX(hp, D, 1, v); plantK(K); r = np.linalg.norm(K.Xv(1, v).reshape(-1) - h) / P2["k1"]["12"][3]
            chk(f"k1'' plant Lam_1 += 1000 c u Lam_abs_1 must fire >= 10 and >= 0.5 x predicted {pr:.1f}", r >= 10 and r >= 0.5 * pr, f"ratio {r:.2f}", fails)
            for s2 in (0.25, 1.0):                                                          # descriptive: residue-input floor
                hq = H.HP(n, 2, 300, residues="hp"); Dq = hq.dB(0.5 + 1j * s2); hf = H.HP(n, 2, 300, residues="f64"); Df = hf.dB(0.5 + 1j * s2)
                e = [np.linalg.norm(tonp(Dq[k] * col(vrand(n, s2, k, 0))) - tonp(Df[k] * col(vrand(n, s2, k, 0)))) / np.linalg.norm(tonp(Df[k] * col(vrand(n, s2, k, 0)))) for k in hp.C]
                print(f"   descriptive n 12 s {s2}: residue-input floor |dB(hp res) v - dB(f64 res) v| / |dB v| max {max(e):.1e}", flush=True)
    print("FAILED: " + str(fails) if fails else "ALL k1'' CHECKS PASS", flush=True)
if _mode == "SIGN":
    n = 12; mult = {c: sum(1 for k in range(n) if cls(k, n) == c) for c in sorted({cls(k, n) for k in range(n)})}
    hp = H.HP(n, 2, 300, residues="f64"); D = hp.dB(0.5 + 1j); Fh = 0.0
    for k in hp.C:
        B1 = hp.B1m(k); d = (B1 + D[k]).det() / B1.det(); tr = B1.solve(D[k]).trace()
        Fh += mult[k] * (float(abs(d).log().mid()) - float(tr.real.mid()))
    ref = dense_ref(n, 2, (1.0,)); Fd = sum(r[1] for r in ref[1.0]); e = abs(Fh - Fd) / abs(Fd)
    chk("SIGN known-answer n 12 s 1: HP F == float64 dense F, 1e-10 rel", e <= 1e-10, f"rel {e:.1e} (F {Fd:+.10e})", fails)
    flagged = {7.0: [0, 1, 11], 8.0: [0]}; res = {}
    for s_ in (7.0, 8.0):
        for prec in (300, 600):
            for rs in ("f64", "hp"):
                if rs == "hp" and prec == 600: continue
                t = time.time(); hp = H.HP(n, 2, prec, residues=rs); D = hp.dB(0.5 + 1j * s_); row = {}
                for k in hp.C:
                    B1 = hp.B1m(k); d = (B1 + D[k]).det() / B1.det(); re = d.real
                    row[k] = ("+" if re > 0 else "-" if re < 0 else "0?", float(re.mid()), float(re.rad()), float(abs(d).mid()))
                res[(s_, prec, rs)] = row
                print(f"SIGN n 12 s {s_} prec {prec} residues {rs}: " + "; ".join(f"k{k} {row[k][0]} (Re {row[k][1]:+.3e} +- {row[k][2]:.1e}, |d| {row[k][3]:.2e})" for k in hp.C) + f" ({time.time() - t:.0f} s)", flush=True)
    verdict = {}
    for s_, ks in flagged.items():
        for k in ks:
            c = cls(k, n); a, b, q = res[(s_, 300, "f64")][c][0], res[(s_, 600, "f64")][c][0], res[(s_, 300, "hp")][c][0]
            v = "INDETERMINATE" if ("0?" in (a, b) or a != b) else ("INDETERMINATE (input-dependent)" if q != a else ("ARTIFACT" if a == "+" else "REAL"))
            verdict[(s_, k)] = v; print(f"   flagged s {s_} k {k} (class {c}): 300 {a}, 600 {b}, hp-res {q} -> {v}", flush=True)
    vs = set(verdict.values())
    print("SIGN READING: " + ("ARTIFACT" if vs == {"ARTIFACT"} else "REAL" if "REAL" in vs and not any(x.startswith("INDET") for x in vs) else "MIXED / INDETERMINATE: " + str(verdict)), flush=True)
    print("FAILED: " + str(fails) if fails else "known-answer PASS", flush=True)
