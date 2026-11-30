#!/usr/bin/env python3
"""Configuration echo + assert (Bridge mechanism, 2026-11-30, after a silent null: probe D was launched with '128', parsed 64, and reported
an L64 measurement under an L128 name). Every runner, BEFORE any compute:
    from runcfg import check
    check(requested=dict(L=raw_argv[0], ...), parsed=dict(L=L_, ...), label=output_path_or_tag)
prints the configuration it ACTUALLY parsed, and refuses (exit 5, one line to tools/runcfg.log) if any requested key differs from the parsed value
(compared as strings after int / float normalisation), or if the label names an L / W that the parsed values contradict (e.g. 'L128' in the
output name while L = 64). requested must come from the ORIGINAL argv, captured before the runner rewrites sys.argv.
Self-test: python3 tools/runcfg.py --selftest            [model: Opus 5.5]"""
import os, re, sys, time
LOG = os.environ.get("RUNCFG_LOG") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "runcfg.log")


def _norm(v):
    try: return repr(float(v)) if not float(v).is_integer() else str(int(float(v)))
    except (TypeError, ValueError): return str(v)


def check(requested, parsed, label=None, exit_code=5):
    bad = [f"{k}: requested {requested[k]!r} != parsed {parsed.get(k)!r}" for k in requested if _norm(requested[k]) != _norm(parsed.get(k))]
    if label:
        for key, pat in (("L", r"(?<![A-Za-z])L(\d+)"), ("W", r"(?<![A-Za-z])W(\d+)")):
            m = re.search(pat, os.path.basename(str(label)))
            if m and key in parsed and int(m.group(1)) != int(parsed[key]): bad.append(f"label {os.path.basename(str(label))!r} names {key}{m.group(1)} but parsed {key} = {parsed[key]}")
    cfg = " ".join(f"{k}={parsed[k]!r}" for k in parsed)
    line = f"{time.strftime('%F %T')} {'OK' if not bad else 'REFUSED'} {os.path.basename(sys.argv[0])}: parsed {cfg}" + ("" if not bad else " | " + "; ".join(bad))
    with open(LOG, "a") as f: f.write(line + "\n")
    print(f"CONFIG (as parsed): {cfg}" + ("" if not bad else f"\nruncfg: REFUSED before compute: {'; '.join(bad)}"), flush=True)
    if bad: sys.exit(exit_code)
    return True


def selftest():
    import subprocess, tempfile
    d = tempfile.mkdtemp(); env = dict(os.environ, RUNCFG_LOG=os.path.join(d, "t.log")); here = os.path.dirname(os.path.abspath(__file__))
    def run(req, par, label=None):
        code = f"import sys; sys.path.insert(0, {here!r}); from runcfg import check; check({req!r}, {par!r}, {label!r}); print('COMPUTE RAN')"
        p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env); return p.returncode, "COMPUTE RAN" in p.stdout
    cases = [("today's case: '128' requested, 64 parsed -> REFUSE before compute", run(dict(L="128"), dict(L=64)) == (5, False)),
             ("label names L128 but parsed L 64 -> REFUSE", run({}, dict(L=64, W=4), "G4K_probeD_L128.out") == (5, False)),
             ("label names W4 but parsed W 2 -> REFUSE", run(dict(L="64"), dict(L=64, W=2), "g4k_row/L64_W4") == (5, False)),
             ("matching L, W, s-grid -> runs", run(dict(L="64", W="4", s="0.25"), dict(L=64, W=4, s=0.25), "G4K_probeD_L64.out") == (0, True)),
             ("float / int normalisation: '24' vs 24.0 -> runs", run(dict(cpts="24"), dict(cpts=24.0)) == (0, True))]
    for n, c in cases: print(f"  {'PASS' if c else 'FAIL'}  {n}")
    ok = all(c for _, c in cases); print("selftest", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)


if __name__ == "__main__":
    selftest() if sys.argv[1:] == ["--selftest"] else print(__doc__)
