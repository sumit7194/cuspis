# EXP-101 REGISTRATION (DRAFT, NOT RUN): wall-free pilots P1 (free side) and P2 (σ side, window convergence) [model: Opus 5.5]

*2026-11-29 13:25 IST. Bridge: "draft the P1/P2 registrations now, committed but not run". Nothing starts until Sumit's go via the Bridge, after Neon's outside view on the value question. If Neon's answer changes the design, this text is amended BEFORE anything runs. No P1 or P2 value exists. Known before this text: all EXP-100 results (report.md; notes/WRITEUP_EXP100_walled_box.md).*

## 0. Purpose
- EXP-100 showed that in a Dirichlet box, raw δκ at k = 1 is 97–103% the coupling-counterterm piece. The physical residual is a small, still-moving difference the box cannot determine.
- A wall-free (infinite-volume) construction is the candidate fix. It takes 3–5 days of code plus days of compute (inferred), so these two pilots are its go/no-go:
  - **P1** tests the infinite-volume propagator and twist machinery against a known answer (the free side).
  - **P2** tests the one thing that can kill the σ side: whether window-truncated σ-side traces converge as the window grows. It also tests the argued (unverified) prediction that the summed saddle response Σσ̇ → 0 in infinite volume, which would make the coupling counterterm drop out.

## 1. Geometry and notation
- 3D cubic lattice, massless scalar. INFINITE in x and in Euclidean time t (no walls), INFINITE in y, handled by y-momentum quadrature: q ∈ (−π, π), Gauss nodes clustered at q = 0 exactly as in `sigma3d.FreeStripK` (k = πu³).
- Strip: W sites in x. The cut is the t-links (x, 0) → (x, 1) for x in the strip.
- G0_q(Δx, Δt) is the infinite 2D lattice Green's function of mass² m_q² = 2 − 2 cos q, from the 1D integral
  G0_q(Δx, Δt) = ∫_{−π}^{π} dk/2π e^{ikΔx} e^{−μ|Δt|}/(2 sinh μ), with cosh μ = 1 + (m_q² + 2 − 2 cos k)/2.
- Twist: the exact rank-2W Woodbury update. G(α) = G0 − A K(α) Aᵀ, with A = G0 P, M = Pᵀ G0 P (2W × 2W), poles from det(I + M C(z)) = 0, residues by small contours: the sigma3d / exp081c construction with the box G0 replaced.
- Widths: P1 at (2, 4) for k = 1 and (4, 8) for k = 2. P2 at W = 2 only (k = 1).

## 2. P1: free strip coefficient in infinite volume (known answer)
- **Computed:** S_free(W) per unit y-length from the 2W × 2W twisted block per q node, as in `FreeStripK`, but with M from the infinite G0. Then κ_lat(W₁, W₂; ∞) = −(S(W₁) − S(W₂))/(1/W₁ − 1/W₂), and the ratio κ_lat/κ_free.
- **Known answer (the EXP-100 part-A chain, exp100_free.json):**
  - κ_lat(2, 4; T(m))/κ_free for m = 1…16 is 0.5756, 0.7958, 0.8987, 0.9379, 0.9521. It is monotone increasing.
  - The successive increments shrink by ratios 0.467, 0.381, 0.362, all below 1/2. So the tail converges faster than a p = 1 geometric series.
  - The limit therefore lies between the last chain value and the p = 1 tail.
  - At k = 2: 0.9950 is the last value, and the increment ratios are 0.443, 0.368, 0.354.
- **Bands (fixed now; basis above):**
  - k = 1: PASS if κ_lat(2, 4; ∞)/κ_free ∈ [0.9521, 0.9663].
  - k = 2: PASS if κ_lat(4, 8; ∞)/κ_free ∈ [0.9950, 1.0090].
  - FAIL outside either band. Then the infinite-volume machinery, or the chain-tail inference, is wrong: STOP before P2 and investigate.
  - Descriptive: where the value falls in the band, which picks the tail exponent (p = 1.5 gives 0.9598 / 1.0026; p = 2 gives 0.9568 / 0.9996).
- **Controls (each able to fail):**
  - **KA-box:** the same P1 code with G0 replaced by the Dirichlet-box G0 at T(1) (gL = gR = 8, hT = 4, y-quadrature as FreeStripK) must reproduce `sigma3d.FreeStripK` at that geometry to 1e-12 rel. That ties the formula path to existing code.
  - **Lattice identity:** (−Δ + m_q²) G0_q = δ, checked at every site within distance W + 1 of the cut, at 3 q nodes, to 1e-12.
  - **Must-fail plant:** M × (1 + 1e-3) at one q node must move κ by more than 10 × the quadrature drift.
  - **Nuisance sweep (reported, must be small):** the q nodes ∈ {32, 48, 64} and the k-integral tolerance. The drift in κ_lat/κ_free must be < 1e-4. Otherwise INCONCLUSIVE (numerics).
- **Cost (inferred):** about 0.5 day of code. Minutes of compute: the 1D integrals for about 2W × (W + 2) distinct Δ per q node, times 48 nodes, times the C-line nodes.

## 3. P2: σ-side window convergence at k = 1, W = 2 (the kill pilot)
- **Computed, for windows Ω_R** (all sites within Chebyshev distance R of the cut links; N_Ω = (W + 2R)(2R + 2) sites), R ∈ {4, 6, 8, 12, 16}:
  - d(X) on Ω_R: the coincident twist derivative, exact (Woodbury; no truncation in d itself).
  - B1 restricted to Ω_R: B1_k(X, Y) = 2∫dq/2π G0_q(X − Y) G0_{k−q}(X − Y), exact infinite-volume entries, at the k nodes needed. This truncates the σ field to Ω_R.
  - σ̇_R = 2 (B1_{k=0}|_Ω)⁻¹ d, and Σσ̇_R = Σ_{X ∈ Ω_R} σ̇_R(X) per unit y-length.
  - T_sad,R = ∫dk/2π Tr[(B1_k|_Ω)⁻¹ dB_k^sad], with dB^sad = −4 G0 ∘ (G0 D G0) and D = diag(σ̇_R), all on Ω_R. This is the production formula, with sums over y-sectors replaced by quadrature.
- **Pass criteria (fixed now):**
  - **(C1) T_sad converges in R:** |T(16) − T(8)|/|T(16)| ≤ 0.01, AND the increments shrink: |T(16) − T(12)| < |T(12) − T(8)| < |T(8) − T(6)|.
  - **(C2) Σσ̇ → 0, as numbers:**
    - |Σσ̇_16| ≤ 0.10 × |Σσ̇_4|;
    - |Σσ̇_R| is strictly decreasing over R = 4, 6, 8, 12, 16;
    - |Σσ̇_16| ≤ 0.05 × 2.189 = 0.109. The 2.189 is the measured per-y-layer Σσ̇ in the Dirichlet box B1 at W = 2 (EXP-100 (d), descriptive table): the box value it is meant to replace.
  - **PASS** = C1 and C2. The rebuild's σ side is viable at k = 1; it goes to the value gate for the full rebuild.
  - **FAIL (kill)** = |T(16) − T(8)|/|T(16)| > 0.05, or increments that do not shrink, or Σσ̇ not decreasing. The windowed σ side does not converge at affordable R. PARK with the write-up.
  - **INCONCLUSIVE** = anything else, e.g. C1 at 1–5%, or C2 failing only its 10% clause. One extension, R = 24, if its measured cost (from R = 16) is under 6 h. Otherwise PARK.
- **Controls (each able to fail):**
  - **KA-box:** the P2 code run with the Dirichlet-box G0 of B0 (W = 2), the window equal to the whole box, and periodic y with Ny = 16 sectors (not quadrature) must reproduce the stored EXP-100 B0 W2 tsad = 48.521284909968855 and Sigma3D to 1e-10 rel. That is the same formula path as production, in the box limit.
  - **Lattice identity** for G0 as in P1, and for B1: the entries of B1_0 at Δ = 0 and Δ = 1 against an independent momentum-space evaluation of the bubble, to 1e-8.
  - **Must-fail plant:** dropping the largest-residue pole from d must move T_sad,8 by more than 100 × the nuisance drift.
  - **Nuisance sweep:** q and k nodes ∈ {32, 48}. The drift in T_sad,16 must be < 0.1%. Otherwise INCONCLUSIVE (numerics).
- **Not in P2 (stated):** t0 and the g(s) nodes. They need the continued inner sum in infinite volume, which is more code. T_sad carries the same windowed B1⁻¹ structure, so it is the cheapest representative. A PASS here is necessary for the rebuild, not sufficient.
- **Cost (inferred):**
  - Code: 1–2 days.
  - Compute per R: N_Ω = 34 × 34 ≈ 1156 at R = 16. Comparable to the B1 box (N = 576) by N² × sectors, so hours at R = 16 and minutes at R ≤ 8.
  - Memory at R = 16 with 48 k nodes: (48, 1156, 1156) complex ≈ 1.0 GB per array, a few arrays. Under the envelope. Measured basis: the B1 GEOM at N = 576, Ny = 32 took 275 s and about 1.2 GB.

## 4. Run discipline
- 1 BLAS thread, nice 10, pgate, freepct_guard (pause-only), no-kill watchdog, no caps.
- Order: P1 controls → P1 → (STOP on P1 FAIL) → P2 controls → P2 by increasing R.
- Every R is checkpointed to `scripts/exp081d_results/exp101/` (P2_R{R}.json) as its state.

## 5. Kill criteria (state + date)
- Dates count from the day of Sumit's go (day 0, 12:00 IST).
- **Day 2, 12:00:** if P1's KA-box or P2's KA-box has not passed → STOP, report the state (the code and the failing control). No further work without the Bridge.
- **P1 FAIL** at any time → STOP before P2; report.
- **P2 FAIL** → PARK the δκ programme with the write-up (EXP-100); report.
- **Day 4, 12:00:** if P2 has not reached a reading → stop at the last completed R checkpoint (pause, never kill), report the state with the measured per-R times, and go back to the Bridge.

## 6. What P1/P2 cannot settle
- k = 1 only (W = 2, 4 for P1 at k = 1; W = 2 for P2). Nothing about the continuum.
- P2 tests T_sad and Σσ̇, not t0 or g(s), and not δκ itself. A PASS is necessary, not sufficient, for the rebuild.
- P1's band rests on the part-A chain tail (graded partially verified there), so a P1 PASS also checks that inference.
- Neither tests whether the walls' large-N saddle matters for the walled-box numbers; it removes the walls instead.
