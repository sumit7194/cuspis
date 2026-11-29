# EXP-100 Neon line-2 check REGISTRATION [model: Opus 5.5]

*2026-11-29. Bridge YES: "register it after purity; pass threshold fixed before any value". Order: (d) run 2, then purity, then this. Registered BEFORE any D(X,Y) or T0' value is computed.*

## 0. Claim (Neon, outside read round 2; UNVERIFIED)
- Line 1: 1/2 T_sad - Y_A = -2 Sum_{X,Y in 3D} B1^-1(X,Y) G1(X,Y) d(X).
  - Verified to be the repo's identity KA (X_Lam = -2 Ny Sum_x Lambda(x) d(x)): verified by algebra, and it holds in every GEOM (gap <= 1.1e-13 rel).
- Line 2: 1/2 (t0 + T_sad) - Y_A = 2 Sum_{X,Y} B1^-1(X,Y) G1(X,Y) [D(X,Y) - d(X)], with D(X,Y) = d_n G_n(X,Y)|_1 on the same sheet.
  - Read this way, the A-corrected sum is a point-split difference in which the coincident singularity cancels.
- Given line 1, line 2 is equivalent to
  **t0 = T0' := 4 Sum_{X,Y in 3D} B1^-1(X,Y) G1(X,Y) D(X,Y) = 4 Ny Sum_{x,x'} Sum_dy A(x,x',dy) G(x,x',dy) D(x,x',dy).**

## 1. Definitions and code (`scripts/exp100_line2.py`)
- D_p is the full-matrix version of `coincident_dn_c`: the same in-cut poles, the same s_cut = 3.0, the same kernel `_kdn`, and full residue matrices `Rfull(R)` in place of their diagonals.
- Real-space dy arrays come from the inverse DFT of the y-sectors.
- t0 is the route's STORED t0 (`inner_beta0`, dn), the beta = 0 sector of the continued inner sum (2/n) Sum_k G^(k/n) o G^(-k/n).
- Install: the production path (refine "auto", low-rank, as the routes).
- Geometries: A2 (convention A W2P4), B0W2, B0W4. Each takes seconds.
- Runner `scripts/run_100L2.sh`: 1 thread, nice 10, pgate, pause-only guard, no caps. Sequential.

## 2. Controls (each able to fail)
- **KA-d:** diag D(dy = 0) == coincident_dn_c d, to 1e-12 rel. This checks the diagonal of D only. The off-diagonal shares its construction (the same Rfull matrices) but has no independent check here: partially verified.
- **KA-Lambda:** real-space Sum_{x', dy} A o G == pieces' Lambda, to 1e-12 rel. This checks the DFT convention and normalisation.
- **Plant:** D_{p=0} x 1.01 moves T0' to its linear prediction (1e-10 rel) and moves it at all.
- Dropped before registration: a real-space line-1 "positive control". Argued: it cannot fail independently of KA-Lambda, so it would be decoration.

## 3. Reading (fixed now), per geometry
- The metric is rel = |T0' - t0| / |t0|.
- **PASS (line 2 holds):** rel <= 1e-9 (the same numerical basis as the purity check).
- **FAIL (line 2 does not hold as stated):** rel > 1e-6. Then A's "point-split" reading is not an identity of what the code computes, and A must be justified some other way.
- **INCONCLUSIVE (numerics):** anything in between. Investigate before any reading.
- **Overall:** PASS only if all three geometries pass. T0'/t0 is reported in every case.

## 4. My prediction, recorded and not used: FAIL
- t0 is d_n of the continued sum over sheet separations, (2/n) Sum_k G^(k/n) o G^(-k/n).
- Its pole residues multiply the propagator at the conjugate twist, G^(-alpha_p), not G1. So t0 = T0' + (a residue x (G^(-alpha_p) - G1) term), which has no reason to vanish.

## 5. What it cannot settle
- PASS or FAIL concerns an algebraic identity of the code's ingredients at k = 1. It says nothing about the continuum, convergence, or the IR question.
- A FAIL does not show that A is wrong as a counterterm, only that this justification of it does not hold.
