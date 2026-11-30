#!/usr/bin/env python3
"""PRE-ratio refusal (Bridge mechanism, 2026-11-30; after the KW4 k2w plant, whose own PRE printed a ratio of 0.043 to its firing threshold
and ran anyway). A runner calls require(name, predicted_ratio, threshold) for every gate / plant BEFORE evaluating it. If the predicted ratio
is below the threshold (or not finite) the runner REFUSES: it logs one line to tools/pregate.log and exits with code 4 before computing the gate.
    from pregate import require;  require("k2w plant", pred_ratio, 1e2)
Self-test: python3 tools/pregate.py --selftest            [model: Opus 5.5]"""
import os, sys, math, time
LOG = os.environ.get("PREGATE_LOG") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "pregate.log")


def require(name, predicted_ratio, threshold, exit_code=4):
    ok = isinstance(predicted_ratio, (int, float)) and math.isfinite(predicted_ratio) and predicted_ratio >= threshold
    line = f"{time.strftime('%F %T')} {'OK' if ok else 'REFUSED'} {name}: predicted ratio {predicted_ratio!r} vs threshold {threshold!r} ({os.path.basename(sys.argv[0])})"
    with open(LOG, "a") as f: f.write(line + "\n")
    print(f"pregate: {line}", flush=True)
    if not ok: sys.exit(exit_code)
    return True


def selftest():
    import subprocess, tempfile
    d = tempfile.mkdtemp(); env = dict(os.environ, PREGATE_LOG=os.path.join(d, "t.log")); here = os.path.abspath(__file__)
    def run(r, t):
        rr = "float('nan')" if isinstance(r, float) and math.isnan(r) else repr(r)
        code = f"import sys; sys.path.insert(0, {os.path.dirname(here)!r}); from pregate import require; require('test', {rr}, {t!r}); print('GATE RAN')"
        p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env); return p.returncode, "GATE RAN" in p.stdout
    cases = [("KW4 k2w plant case: ratio 0.043 vs 1e2 -> REFUSE, gate not run", run(0.043, 1e2) == (4, False)),
             ("ratio 9.04 vs 10 (k1'' x100 plant) -> REFUSE", run(9.04, 10.0) == (4, False)),
             ("NaN ratio -> REFUSE", run(float("nan"), 1e2) == (4, False)),
             ("ratio 1e3 vs 1e2 -> runs", run(1e3, 1e2) == (0, True)),
             ("ratio exactly at threshold -> runs", run(1e2, 1e2) == (0, True))]
    for n, c in cases: print(f"  {'PASS' if c else 'FAIL'}  {n}")
    ok = all(c for _, c in cases); print("selftest", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)


if __name__ == "__main__":
    selftest() if sys.argv[1:] == ["--selftest"] else print(__doc__)
