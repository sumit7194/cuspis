# EXP-102 gate (a) REGISTRATION: does t0 - T0' equal 2 Tr(B1^-1 Qdot)? (the rewrite's one checkable statement, in the existing box geometries) [model: Opus 5.5]

*2026-11-29. Bridge GO. Registered BEFORE any Qdot value is computed. Known before this text:*
- *t0 (the stored route values) and T0' (EXP-100L2, fdd822b): t0 - T0' = -2.701 (A2), -2.712 (B0W2), -10.605 (B0W4);*
- *Neon's and Fable's answers (UNVERIFIED).*

## 0. Statement tested
- Write G^(a) = G1 + Delta^(a), with Delta^(0) = 0. Then
  B_n^(0) = (2/n) Sum_k G^(k/n) o G^(-k/n) = 2 G1 o G1 + 4 G1 o dG_n + 2 Q_n,
  with dG_n = (1/n) Sum_k Delta^(k/n) (same sheet) and Q_n = (1/n) Sum_k Delta^(k/n) o Delta^(-k/n), Q_1 = 0.
- d_n at n = 1 gives d_n dG_n = D (EXP-100L2) and d_n Q_n = C[Delta^(a) o Delta^(-a)]. The second follows from the outer-continuation rule d_n[(1/n) Sum_{k=0}^{n-1} f(k/n)]_1 = -f(0) + C[f], with f(0) = 0. So:
  **t0 = T0' + 2 Tr(B1^-1 Qdot),** with Qdot = Int_0^inf ds pi/cosh^2(pi s) Delta^(1/2 + is) o Delta^(1/2 - is) (o is the 3D Hadamard product, done as a y-sector convolution).
- With the repo's identity KA (Neon's Y identity), this single statement is equivalent to Neon's rewrite: Term A + Term B = 1/2 (t0 + T_sad) - Y_A. It is also Fable's sum rule (the inter-sheet part of t0), seen from the other side.
- **Code fact (verified by reading; Fable's Gate-1 question):** sigma3d.Strip3D.inner(n, beta) builds the FULL continued sector sum. It is the straight-line Int_0^1 da 2 G^(a) o G^(beta - a) (split at beta, periodic in a), plus the pole tails 4 f (Rp o G^(beta - i s) - Rm o G^(beta + i s)), with f = 2 pi i/(e^{2 pi n s} - 1), over every in-cut pole of every sector. It is NOT 2 G1 o G^(beta).

## 1. Method (`scripts/exp102a_gate.py`)
- Geometries: A2 (convention A W2P4), B0W2, B0W4. These are the EXP-100L2 geometries, with the same production install (refine "auto", low-rank) and stored t0.
- Delta_p^(a) = G_p(a) - G0_p from the installed slices, at a = 1/2 +- i s, on the production C-line nodes: panels 0-0.5-1.5-3-6, cpts = 12, so 48 nodes, no impact cut (the identity uses the full line).
- Qdot is assembled in real dy space: f(dy) = (1/Ny) Sum_p f_p e^{i p dy}, as in EXP-100L2.
- Tr(B1^-1 X) = Ny Sum_{x, x', dy} A(x, x', dy) X(x, x', dy), the EXP-100L2 normalisation.
- T0' is recomputed exactly as in exp100_line2.py, so both sides come from one code path.
- The metric is e = |t0 - T0' - 2 Tr(B1^-1 Qdot)| / |t0 - T0'|.

## 2. Reading (fixed now), per geometry
- **PASS:** e <= 1e-9 (the basis of the earlier identity checks).
- **INCONCLUSIVE (numerics):** 1e-9 < e <= 1e-6. Investigate (for example the s_cut = 3 pole truncation in t0 and D against the exact line in Qdot) before any reading.
- **FAIL:** e > 1e-6. The rewrite is WRONG as stated before any torus work. Report to the Bridge.
- **Overall:** PASS only if all three geometries pass.

## 3. Controls (each able to fail)
- **KA-T0':** the recomputed T0' == the stored EXP-100L2 T0' (exp100L2/L_*.json), bitwise, and t0 == the stored checkpoint t0.
- **KA-line:** at one node (s = 0.937), a direct dense evaluation of Delta^(1/2 + is) through the slice's G(a) and through Woodbury (G0 - A K A^T) must agree to 1e-12 rel.
- **Plant 1:** D x 1.01 on sector p = 0 moves T0', and hence e, by its linear prediction (1e-10 rel). The comparator sees a wrong T0'.
- **Plant 2:** Qdot x (1 + 1e-6) must make e jump by its prediction. The comparator can see a 1e-6 error in the new term.
- **Nuisance:** cpts 12 vs 16. If e drifts by more than 1e-10, report.

## 4. What it cannot settle
- PASS shows the rewrite is an exact identity of the code's ingredients in these geometries. It says nothing yet about the IR convergence of Term A and Term B (gates 3 and 4 on the y-infinite torus), and nothing about the continuum.
- On the antiperiodic torus, Sum_y B1^-1 G1 (Sigma~1(0)) is gauge-dependent: the sign on the wrap link. So Term A in Neon's subtracted form needs a gauge-trivial geometry: periodic with an IR mass m, or the infinite (x, t) lattice. This is stated for the EXP-102 amendment.
