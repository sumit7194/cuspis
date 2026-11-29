"""EXP-102 A7 6(b) table: dk impact of the production t0 s_cut 3 -> inf truncation (exp081c-installed dt0, A7_scut_t0.json), every same-box width pair.
dk(W1, W2) = (S(W2) - S(W1)) / (Ny (1/W1 - 1/W2)) (verified at B0 against EXP-100d); delta dk = (dS(W2) - dS(W1)) / (Ny (1/W1 - 1/W2)), dS = dt0/2.
S values from the stored S_all of each geometry's production tag (exp081d route), where present.   [model: Opus 5.5]"""
import os, json, glob, re, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "exp081d_results", "exp102")
cen = json.load(open(os.path.join(D, "A7_scut_census.json"))); dt = {(g["Lx"], g["Lt"], g["Ny"], g["x0"], g["W"]): g["dt0_inst"] for g in json.load(open(os.path.join(D, "A7_scut_t0.json")))}
files = {re.sub(r"_ckpt\.json$", "", os.path.basename(f)): f for f in glob.glob(os.path.join(HERE, "exp081*_results", "**", "sigma_W*_ckpt.json"), recursive=True)}
def S_all(g):
    for t, _, _ in g["tags"]:
        if re.search(r"(_dd0|_Ny16|_100B|_081e)$", t):
            d = json.load(open(files[t]));
            if "S_all" in d: return d["S_all"], t
    return None, None
fam = {}
for g in cen: fam.setdefault((g["Lx"], g["Lt"], g["Ny"]), []).append(g)
for g in cen:
    if any("_gL" in t for t, _, _ in g["tags"]): fam.setdefault(("walled gL", g["x0"], g["Lx"] - g["x0"] - g["W"], g["Lt"], g["Ny"]), []).append(g)
rows = []
print(f"{'box (Lx Lt Ny)':16s} {'pair':8s} {'dt0(W1)':>11s} {'dt0(W2)':>11s} {'delta dk':>11s} {'dk (stored)':>13s} {'rel':>9s}  tags")
for k, gs in sorted(fam.items(), key=lambda kv: str(kv[0])):
    for a, b in itertools.combinations(sorted(gs, key=lambda g: g["W"]), 2):
        d1 = dt.get((a["Lx"], a["Lt"], a["Ny"], a["x0"], a["W"]), 0.0); d2 = dt.get((b["Lx"], b["Lt"], b["Ny"], b["x0"], b["W"]), 0.0)
        den = a["Ny"] * (1 / a["W"] - 1 / b["W"]); ddk = (0.5 * d2 - 0.5 * d1) / den
        s1, t1 = S_all(a); s2, t2 = S_all(b); dk = (s2 - s1) / den if s1 is not None and s2 is not None else None
        r = dict(box=k, W1=a["W"], W2=b["W"], dt0_1=d1, dt0_2=d2, ddk=ddk, dk=dk, rel=(ddk / dk if dk else None), tags=[t1, t2]); rows.append(r)
        print(f"{str(k):16s} ({a['W']:2d},{b['W']:2d}) {d1:+11.3e} {d2:+11.3e} {ddk:+11.3e} {('%+13.9f' % dk) if dk is not None else '         n/a':>13s} {('%+9.1e' % r['rel']) if dk else '      n/a':>9s}  {t1 or '-'} | {t2 or '-'}")
json.dump(rows, open(os.path.join(D, "A7_scut_table.json"), "w"), indent=1, default=str)
