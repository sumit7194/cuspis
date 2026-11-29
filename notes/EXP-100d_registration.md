# EXP-100 step (d) REGISTRATION: Delta_B on the prescription-A-corrected dk at B0 and B1 [model: Opus 5.5]

*2026-11-29. Bridge GO for step (d) after the outside read. Registered BEFORE any B0/B1 counterterm value is computed.*
*Known before this text:*
- *all EXP-100 part B values (dk(B0) = 0.053077658, dk(B1) = 0.083760845, raw Delta_B = +0.366319);*
- *all stored convention-A counterterm values (EXP-085c: at k = 1, Y = 1.9817 and R_corr^A = 0.2735 against R = 2.2552, so A removes 88% of R there);*
- *the DRY and KA outputs below (convention-A data only).*

## 0. Question
EXP-100 part B found that raw dk(2, 4) at k = 1 moves by Delta_B = +0.366 when every IR length doubles (T(1) -> T(2)).
- T54's mechanism (report.md, 2026-11-23): the missing O(N^0) counterterm -1/2 delta(1/g_c) Sum sigma-dot multiplies a box integral, Sum sigma-dot ~ W/L_IR.
- So the box integral is the obvious candidate for that shift.
- Question: does subtracting the prescription-A counterterm remove the IR shift?

## 1. Definitions (units: dk, i.e. S per Ny per unit 1/W; R_D-style values are over kappa_free = 0.0396481)
- **Per geometry:** X_cA(W; G) = 1/2 Sum_3D c_A(z) sigma-dot(z), in S units. The formula is exactly exp085c's GEOM record (c_A as in exp085c_run.py; sigma-dot = 2 B1_0^-1 d).
- **Counterterm in dk units:** dY(G) = -(X_cA(2; G) - X_cA(4; G)) / Ny / (1/2 - 1/4). This is the same pair slope as dk.
  - At convention A, dY/kappa_A(1) equals the stored exp085c Y(1) (KAN-Y, below).
- **Corrected:** dk_corr(G) = dk(G) - dY(G), so R_corr^A = R - Y_A in dk units.
  - At convention A, dk_corr/kappa_A(1) equals the stored R_corr^A(1) = 0.2735 (KAN-corr).
- **Why the primary reading does not use the self-normalised Delta_B.** At convention A the correction leaves only 12% of raw dk. Dividing a difference by a small corrected value inflates it arbitrarily. So:
  - **PRIMARY:** Delta_corr = [dk_corr(B1) - dk_corr(B0)] / dk(B1). This is the corrected change on the SAME denominator as raw Delta_B, and directly comparable with it.
  - rho = Delta_corr / Delta_B is the fraction of the raw IR shift that survives the subtraction.
  - **SECONDARY, descriptive:** the self-normalised [dk_corr(B1) - dk_corr(B0)] / dk_corr(B1). It is flagged ILL-CONDITIONED when |dk_corr(B1)| < 0.25 |dk(B1)|.

## 2. Geometries and code
- B0 = T(1): gL = gR = 8, hT = 4, Ny = 16. B1 = T(2): gL = gR = 16, hT = 8, Ny = 32. Both have P = 4 (k = 1) and widths 2 and 4.
- `scripts/exp100_d.py` is a geometry-argument copy of exp085c_run.py:
  - build() takes (W, gL, gR, hT, Ny), with the same calls in the same order (install refine "auto", low-rank).
  - pieces() is VERBATIM.
  - The record keys and formulas are identical.
- It refuses to run if CUSPIS_081E or CUSPIS_087 is set; the routes ran with both unset.
- Runner `scripts/run_100d.sh`: 1 thread, nice 10, pgate, freepct_guard (pause-only), no-kill watchdog, no caps.
  - It runs KA, then GEOM for (2, B0), (4, B0), (2, B1), (4, B1), then READ.
  - It STOPS on any failed control.
- Expected about 30-60 min, peak under 2 GB (B1 W4 install). Under 12 h, so no gate (Bridge).

## 3. Reading (fixed now)
- **Threshold tau = 0.01.** Basis: the same 1% floor as EXP-100 part C (the normaliser's own IR criterion), applied on the same denominator, dk(B1), as raw Delta_B. It means the residual shift is within 1% of raw dk(B1).
- **Bands on PRIMARY Delta_corr:**
  - **EXPLAINS:** |Delta_corr| <= 0.01. The IR bias is the counterterm's box integral. A better counterterm is the cheap fix; no rebuild is indicated by this step.
  - **PARTLY EXPLAINS:** |Delta_corr| > 0.01 and |rho| <= 0.5. The subtraction removes at least half of the raw shift, but not all of it.
  - **ELSEWHERE:** |rho| > 0.5. Most of the shift is not the counterterm's box integral. The most likely suspect is the non-saddle box background (outside read, point 3), which points toward the wall-free rebuild.
  - **OVERSHOOT flag:** rho < 0, reported in any band (the counterterm's box integral moves more than raw dk, the opposite way).
- **Theoretical best case:** Delta_corr = 0, all of the shift removed. Worst case for the hypothesis: |rho| >= 1.
- **My guess, recorded and not used:** PARTLY EXPLAINS. T54 ties the counterterm to Sum sigma-dot, which grows with the box, but A is a finite-P prescription (c_A/c = 0.567 at P = 4).

## 4. Controls (each able to fail), in run order
1. **KA (convention A, through this copy's build):** at W2P4 and W4P4, X_cA, X_Lam, Tsad, Sigma3D and the 96-entry c_A list must equal the stored exp085c G_W*P4.json, bitwise.
   - Run before this registration was committed: PASS, all 10 rows bitwise.
2. **Per GEOM (B0, B1; W = 2, 4):**
   - T_sad two ways (term1 path vs saddle_term_c) to 1e-10 rel;
   - **saddle_term_c == the EXP-100 route's stored tsad, bitwise** (B0 whole checkpoint, B1 merged _100B);
   - identity KA 1/2 T_sad = 1/2 Sum c_A sigma-dot - 2 Ny Sum Lambda d to 1e-12 rel, with its planted break (sigma-dot[18] x (1 + 1e-6)) required to FAIL.
3. **READ (also run in DRY on convention-A data only; PASS before this registration):**
   - KAN-Y and KAN-corr at convention A, to 1e-12 rel;
   - zero control: dY x 0 reproduces raw Delta_B bitwise;
   - plant: c_A x 1.02 at B1 moves Delta_corr to its analytic prediction to 1e-12, and does move it;
   - band self-tests on synthetic inputs, one per band.
- Any control FAIL voids the reading. Stop and investigate; never relax a tolerance.

## 5. What (d) cannot settle (stated before any value)
- It is k = 1 (W = 2, 4, lattice scale). Nothing here transfers to k >= 2 or to the continuum without an argument.
- A small Delta_corr does not show convergence: it is one IR step, with no tail.
- Prescription A itself is still open: the A-vs-bulk derivation is brief a457622, and 085c's 1/a^2 row on Y fails. EXPLAINS means "A's box integral accounts for the shift", not "A is the right counterterm".
- It does not test the non-saddle background directly. ELSEWHERE only makes it the leading suspect.

## 6. After the reading
- Report to the Bridge with the reading, the cannot-settle list and a field-expert checklist.
- Then purity (c), only on the Bridge's go: S^(0)(strip) = S^(0)(two gaps) at B0, needing a cutx-argument code change. It is queued before any multi-day rebuild.
- Nothing else starts.

## 7. Amendment 1 (2026-11-29 12:00 IST, after run 1 STOPPED at GEOM W2 B1; no counterterm value read)
- **What fired, and why.** Run 1 (run_100d.txt) STOPPED at GEOM W2 B1 because the identity-KA planted break did NOT fire: gap 4.3e-14, against the 1e-12 |lhs| tolerance.
  - Every real check passed at B1 W2: T_sad two ways, the identity at 1.1e-13, and saddle_term_c == the route's stored tsad, bitwise.
  - Cause: the plant sigma-dot[18] x (1 + 1e-6) is a FIXED site index inherited verbatim from exp085c.
    - At convention A and B0 (Lt = 8), site 18 is x = 2, t = 2, near the strip.
    - At B1 (Lt = 16) it is x = 1, t = 2: at the x-wall, 15 sites from the strip, where sigma-dot is tiny. So a 1e-6 relative change cannot reach the tolerance.
  - At B0 it fired only barely (W2: 6.1e-11 against a tolerance of 4.9e-11).
  - So the check was wrong, not the routine. That is the "a plant that cannot fire" failure.
- **Change (control only; reading, bands and threshold unchanged):**
  - The plant is placed at z* = argmax_z |c_A(z) sigma-dot(z)|, with eps chosen so the predicted gap is 1e-9 |lhs| (1e3 x the tolerance).
  - It must FIRE (gap > 1e-12 |lhs|), match its prediction within 10%, and have eps <= 1e-3.
- **Run 2:** all four GEOMs and KA are re-run under the amended plant (runner run_100d2.sh, new log tags).
  - The run-1 records are KEPT as G_W*_B*_run1.json.
  - Run 2 must reproduce their X_cA, X_Lam, Tsad, Sigma3D and c_A bitwise (a determinism check, added).
  - The failed run-1 W2 B1 record is the control for the fix: same inputs, only the plant changed.
