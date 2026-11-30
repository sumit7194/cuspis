#!/usr/bin/env python3
"""Registration lint (Bridge mechanism, 2026-11-30; for a slip seen five times in one day: c2, c1, k1, k3 failed on tolerances
that were not derived, and the k5 plant had no impact prediction).

Run from the git commit-msg hook: reg_lint.py <commit-msg-file>. For every staged notes/*registration*.md it finds the
REGISTRATION sections that are NEW in this commit (heading absent at HEAD). A heading counts as a registration if it matches
REG and is not a Record. In such a section:
  - every line carrying a numeric tolerance (TOL) needs 'derived from:' on that line or one of the next 3 lines;
  - every line mentioning a plant needs 'predicted impact/ratio:' on that line or one of the next 3 lines.
Otherwise the commit is refused and every hit is printed. Override, deliberately and with a reason: '[reglint-ok: <reason>]'
in the commit message.  Self-test: reg_lint.py --selftest            [model: Opus 5.5]"""
import re, subprocess, sys

HEAD_RE = re.compile(r"^#{1,4}\s+(.*)$")
REG = re.compile(r"(regist|before (running|any|code|the run)|written before|amendment)", re.I)
RECORD = re.compile(r"^(record|bridge rulings?)\b", re.I)
TOL = re.compile(r"((<=|≤|>=|≥|\bto\b|\btol(erance)?\b|\bwithin\b)\s*~?\s*\d+(\.\d+)?e-\d+)|(\d+(\.\d+)?e-\d+\s*(rel|abs|relative|absolute)\b)", re.I)
PLANT = re.compile(r"\bplant(s|ed)?\b", re.I)
DER = re.compile(r"derived from:", re.I)
PRED = re.compile(r"predicted impact/ratio:", re.I)
OVERRIDE = re.compile(r"\[reglint-ok:\s*[^\]]{4,}\]", re.I)


def sections(text):
    out, cur, buf = {}, None, []
    for ln in text.splitlines():
        m = HEAD_RE.match(ln)
        if m:
            if cur is not None: out[cur] = buf
            cur, buf = m.group(1).strip(), []
        elif cur is not None:
            buf.append(ln)
    if cur is not None: out[cur] = buf
    return out


def is_reg(heading): return bool(REG.search(heading)) and not RECORD.match(heading)


def lint(new_text, old_text, origin):
    old = sections(old_text) if old_text else {}; hits = []
    for h, lines in sections(new_text).items():
        if h in old or not is_reg(h): continue
        for i, ln in enumerate(lines):
            ctx = " ".join(lines[i: i + 4])
            if TOL.search(ln) and not DER.search(ctx): hits.append(f"{origin} [{h[:60]}]: tolerance without 'derived from:': {ln.strip()[:120]}")
            if PLANT.search(ln) and not PRED.search(ctx): hits.append(f"{origin} [{h[:60]}]: plant without 'predicted impact/ratio:': {ln.strip()[:120]}")
    return hits


def git(*a):
    r = subprocess.run(["git", *a], capture_output=True, text=True); return r.stdout if r.returncode == 0 else None


def main(msgfile):
    msg = open(msgfile).read()
    files = [f for f in (git("diff", "--cached", "--name-only") or "").split() if re.search(r"notes/.*registration.*\.md$", f)]
    hits = []
    for f in files:
        new = git("show", f":{f}") or ""; old = git("show", f"HEAD:{f}")
        hits += lint(new, old, f)
    if hits and not OVERRIDE.search(msg):
        print("reg_lint: REFUSED (registration lines need 'derived from:' / 'predicted impact/ratio:'):"); [print("  " + h) for h in hits]
        print("  override deliberately with '[reglint-ok: <reason>]' in the commit message"); sys.exit(1)
    if hits: print(f"reg_lint: override present, {len(hits)} hit(s) allowed")
    sys.exit(0)


def selftest():
    old = "## A. Old registration (registered before running)\n- k1 to 1e-12 rel\n"
    bad = old + "\n## B. New amendment (registered before running)\n- k9: X == Y to 1e-12 rel\n- plant: K x (1 + 1e-6) must fire\n"
    good = old + ("\n## B. New amendment (registered before running)\n- k9: X == Y to 1e-12 rel\n  - derived from: 10 u x term count\n"
                  "- plant: K x (1 + 1e-6) must fire\n  - predicted impact/ratio: 1e4 from the term's share\n")
    rec = old + "\n### Record: B result (registered tolerances)\n- k9 FAILED 3e-12 against 1e-12 rel\n"
    edit_old = "## A. Old registration (registered before running)\n- k1 to 1e-12 rel\n- k2 to 1e-10 rel\n"
    cases = [("missing both lines -> 2 hits", len(lint(bad, old, "t")) == 2), ("with both lines -> 0 hits", len(lint(good, old, "t")) == 0),
             ("Record sections are not linted", len(lint(rec, old, "t")) == 0), ("edits to OLD sections are not linted", len(lint(edit_old, old, "t")) == 0),
             ("new file, no HEAD: linted", len(lint(bad, None, "t")) == 3)]
    ok = all(c for _, c in cases)
    for n, c in cases: print(f"  {'PASS' if c else 'FAIL'}  {n}")
    print("selftest", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)


if __name__ == "__main__":
    selftest() if sys.argv[1:] == ["--selftest"] else main(sys.argv[1])
