# EXP-100 purity check REGISTRATION: d_A(x) = d_Abar(x) at every site, and d = 0 for the full-slice cut [model: Opus 5.5]

*2026-11-29. Bridge approval: run straight after EXP-100 (d) if under an hour, with the pass threshold registered first. Registered BEFORE any purity value is computed. No d_Abar or d_full has been computed at any geometry.*

## 0. Claim being tested (outside read, round 2: both readers; mechanism from the Opus reader; UNVERIFIED until this check)
- The Dirichlet-ended Euclidean slab prepares a PURE state on the cut slice, so S(A) = S(A-bar) exactly.
- Mechanism, on the lattice: relabel the replica sheet of every site with t > tcut by one step. This is a graph isomorphism of the n-sheeted lattice, mapping the gluing on A's t-links to the gluing on A-bar's (with the opposite orientation). Per twist sector, G_alpha^A(x,x) = G_{-alpha}^{A-bar}(x,x), up to a phase gauge transformation of the upper half, which leaves coincident values unchanged.
- So the identity holds term by term, starting with the coincident twist derivative d(x) = d_n G_n(x,x)|_1. That is the input to sigma-dot, T_sad and both counterterms.
- The full-slice cut (A u A-bar) twists every link between the halves, which is a pure gauge transformation, so d = 0 at every site (Neon's S(full) = 0, at the level of d).

## 1. What is computed (`scripts/exp100_purity.py`)
- d(x) from `exp081c_numerics.coincident_dn_c`, through the production install path (`C.install`, refine "auto") with FULL residues (lowrank = False), for three cuts on the same slab:
  - A = the strip [gL, gL + W);
  - A-bar = all other x (the two gaps);
  - FULL = all x.
- **PRIMARY at s_cut = inf (all poles).** The identity is exact only when no poles are dropped: A and A-bar have different pole sets, so the production s_cut = 3.0 drops different contributions.
- **SECONDARY at s_cut = 3.0:** descriptive only, reported with its size.
- Geometries, all cheap:
  - A2: convention A W2P4;
  - B0W2 and B0W4: EXP-100 B0, gL = gR = 8, hT = 4, Ny = 16.
- Runner `scripts/run_100p.sh`: 1 thread, nice 10, pgate, freepct_guard (pause-only), no-kill watchdog, no caps. Sequential. Expected well under 1 h.

## 2. Controls (each able to fail)
- **KA (production path):** at B0W2 and B0W4, the strip cut with s_cut = 3.0 and low-rank residues gives saddle_term_c == the EXP-100 route's stored tsad, bitwise. This ties the build to production.
- **Must-fail plant:** A-bar with one gap site removed (x = gL - 1, next to the strip's left edge) must differ from d_A by more than 1e-6 relative. If it does not, the comparator cannot see a wrong cut, and the reading is void.
- The script refuses to run with CUSPIS_081E or CUSPIS_087 set.

## 3. Reading (fixed now), per geometry, on PRIMARY (s_cut = inf)
- The metrics, both relative to max_x |d_A|:
  - e_bar = max_x |d_A(x) - d_Abar(x)|;
  - e_full = max_x |d_full(x)|.
- **PASS:** e_bar <= 1e-9 and e_full <= 1e-9.
  - Basis: the repo's algebraic identity KAs pass at 1e-12 relative. d sums contour residues over many poles per slice, and the residues are found by refinement with their own tolerances. 1e-9 allows three orders of magnitude for that, while staying about 1e5 below the plant's expected O(1) signal.
- **FAIL:** e_bar > 1e-6 or e_full > 1e-6. The twist, pole or residue machinery violates purity. STOP everything that uses d (sigma-dot, T_sad, the counterterms) until it is explained.
- **INCONCLUSIVE (numerics):** anything in between. Investigate the numerics (the refinement tolerance, the contour radius) before any reading. Never relax the band.
- **Overall:** PASS only if all three geometries pass.

## 4. What it cannot settle
- It tests d (the coincident twist derivative) only: not the g(s) nodes, not t0, and not the full S^(0)(A) = S^(0)(A-bar). The full entropy identity needs routes for the complement cut, which is route-hours and its own registration.
- It is a correctness check of the machinery on the walled slab. It says nothing about whether that slab is the right physics (the non-saddle background).
- At production s_cut = 3.0 the identity is not expected to be exact. The SECONDARY number is descriptive.
