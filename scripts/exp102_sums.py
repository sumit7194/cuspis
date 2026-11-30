"""EXP-102 shared C-line sums for G4-K readers (Bridge mechanism 2026-11-30, after the Ny-normalisation slip appeared twice: the registered SR, then READ).
Every reader imports these instead of retyping sums. Everything here is UNNORMALISED by construction: F_k (per sector), TrM = Sum_k Tr(B1_k^-1 dB_k)
and TB_node (A8) are all full sums over the Ny sectors, and the sum rule reads 1/2 C[TrM] + C[TB] = 0 (SRc). Divide by Ny ONLY via per_Ny().
Self-test: python3 exp102_sums.py --selftest            [model: Opus 5.5]"""
import sys


def Fsum(rec, mult):
    """Sum over sector classes with multiplicity of the node's F_k (unnormalised)."""
    return sum(mult[int(k)] * v["F"] for k, v in rec["sectors"].items())


def Esum(rec, mult):
    return sum(mult[int(k)] * v["E"] for k, v in rec["sectors"].items())


def R2_forms(recs, mult):
    """(R2a, R2b, CTB, CTrM, Ef, cancel) on the nodes given: R2a = 1/2 C[g - TrM], R2b = C[TB] + 1/2 C[g], g = F + TrM. All unnormalised."""
    hF = 0.5 * sum(r["w"] * Fsum(r, mult) for r in recs); CTB = sum(r["w"] * r["TB"] for r in recs); CTrM = sum(r["w"] * r["TrM"] for r in recs)
    R2a = hF; R2b = CTB + hF + 0.5 * CTrM; Ef = 0.5 * sum(r["w"] * Esum(r, mult) for r in recs)
    cancel = sum(r["w"] * abs(Fsum(r, mult)) for r in recs) / abs(sum(r["w"] * Fsum(r, mult) for r in recs))
    return R2a, R2b, CTB, CTrM, Ef, cancel


def sum_rule_flag(R2a, R2b, tol=1e-8):
    """|R2a - R2b| / |R2a| against the SRc tolerance; a normalisation slip shows up here as an O(1) value."""
    e = abs(R2a - R2b) / abs(R2a); return e, e <= tol


def per_Ny(x, Ny): return x / Ny


def selftest():
    mult = {0: 1, 1: 2}
    recs = [dict(w=0.5, TB=-1.0, TrM=2.0, sectors={"0": dict(F=1.0, E=0.0), "1": dict(F=0.5, E=0.0)}),
            dict(w=0.5, TB=-1.0, TrM=2.0, sectors={"0": dict(F=1.0, E=0.0), "1": dict(F=0.5, E=0.0)})]
    R2a, R2b, CTB, CTrM, Ef, c = R2_forms(recs, mult)                          # F = 2, TrM = 2, TB = -1 per node, so 1/2 C[TrM] + C[TB] = 1 - 1 = 0
    ok1 = abs(R2a - 1.0) < 1e-15 and abs(R2b - 1.0) < 1e-15 and sum_rule_flag(R2a, R2b)[1]
    ok2 = not sum_rule_flag(R2a, CTB + R2a + 0.5 * CTrM / 2)[1]                # the flag must fire on the slip
    for n, c_ in (("unnormalised forms agree on a sum-rule-consistent toy", ok1), ("the flag fires on a /Ny slip", ok2)): print(f"  {'PASS' if c_ else 'FAIL'}  {n}")
    print("selftest", "PASS" if ok1 and ok2 else "FAIL"); sys.exit(0 if ok1 and ok2 else 1)


if __name__ == "__main__" and sys.argv[1:] == ["--selftest"]: selftest()
