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

## A1. Amendment 1 (2026-11-29 13:50 IST; Bridge ruling after Neon's value read). P2 is REPLACED by P2-lite. No P2 or P2-lite value existed when this was written.
- **A1.0 Why.** Neon's read (UNVERIFIED; its own derivation):
  - At a single W, Sum sigma-dot does NOT vanish in infinite volume. It is 0 x infinity, with a W-independent per-layer plateau (Neon: -8/3 in continuum normalisation, graded GUESS).
  - Only the WIDTH-PAIR difference -> 0, and slowly.
  - So the registered C2 ("Sum sigma-dot -> 0 at W = 2") could falsely kill working code. C2 is WITHDRAWN.
  - The windowed P2 design (section 3) is replaced by the cheaper P2-lite. Section 3 is superseded; P1 (section 2) is unchanged.
- **A1.1 Geometry.**
  - A periodic-x, ANTIPERIODIC-t torus of L x L sites; y periodic with Ny sectors; massless; no circle mass (optional in Neon's read, not used).
  - Antiperiodic t keeps the massless p = 0 sector finite (no zero mode). Control K1b checks this.
  - The strip is W sites at x0 = L/2 - W/2; the cut is the t-links tcut = L/2 - 1 -> L/2.
  - The twist is the production rank-2W Woodbury (sigma3d.Slice._poles, residue_K, coincident_dn). The cut-site columns A = G0 P come from an FFT torus kernel.
  - **(iii) State note:** a torus in t prepares a MIXED state on the cut slice, not the pure Dirichlet-slab state (purity, EXP-100p, does not hold here). That is acceptable for these counterterm and saddle-response diagnostics. It is NOT acceptable for dk itself, so no dk is computed here.
- **A1.2 Reduction (argued by algebra; checked by K3).**
  - In a translation-invariant background, T(z) = -4 term1(z) is uniform. So T_sad = Ny T_c Sum sigma-dot, and with a uniform bulk c, (T_sad - 2 Y_bulk) = Ny (T_c - c) Sum sigma-dot.
  - Also Sum sigma-dot = 2 Sum_X d(X) / Bhat1_0(0).
  - So the counterterm-subtracted T_sad on the (2, 4) pair is a W-independent constant times P = Sum d(W = 2) - Sum d(W = 4).
  - The prefactor is not needed for the convergence test, so it is not computed. On an antiperiodic torus, Lambda = Sum_y B^-1 G is gauge-dependent, because G(x, y) is not sign-invariant. Only coincident and closed-loop objects are used: d, term1, B1 = 2G^2.
- **A1.3 Readings (fixed now).**
  - **(a) Single-W plateau, REPORTED, no pass/fail:** Sum sigma-dot per layer = 2 Sum_torus d_W / Bhat1_0(0), for W = 2 and 4, at L = 32 ... 512. Neon's -8/3 is a GUESS until its normalisation is checked; it is reported beside ours.
  - **(b) The KILL test (PRIMARY: L = 512, Ny = 64, s_cut = 3.0):**
    - P(R) = Sum_{X in Omega_R} [d_2(X) - d_4(X)], where Omega_R holds the sites within Chebyshev distance R of the cut links, for R = 4, 8, 16, 32, 64, 128.
    - The per-doubling change is delta(R) = |P(2R) - P(R)| / |P(2R)|.
    - **PROCEED** (to the rebuild's value gate): delta(16 -> 32) <= 0.05 AND delta(32 -> 64) <= delta(16 -> 32).
    - **PARK:** delta(16 -> 32) > 0.25.
    - **INCONCLUSIVE:** anything else. Goes to Sumit with the numbers.
    - Basis: the Bridge's ruling ("better than about 5% per doubling by R = 16-32; park if the tail still moves the residual by more than 20-30% there"), with 0.25 taken as the middle of 20-30%.
  - **Nuisance arms, which must not change the band:** L 256 vs 512 (Ny 64); Ny 32 vs 64 (L 512); s_cut inf vs 3.0 (L 256, Ny 64); L = 32-128 (descriptive L-scan); and P_full (the whole-torus pair sum) at every L.
    - If an arm moves delta(16 -> 32) across a band edge, the reading is INCONCLUSIVE (numerics or finite torus).
    - Stated in advance: windows with R >~ Ny/2 feel the compact y-circle. The Ny arm shows how much.
- **A1.4 Controls (each able to fail; RUN before this amendment was committed: all PASS, scripts/exp081d_results/exp101/controls_pre.out):**
  - **K1:** the FFT antiperiodic kernel == the dense inverse of the torus H0 (L = 12), every entry. 1.3e-15. **K1b:** the massless p = 0 sector, 2.2e-15.
  - **K2:** torus d through the FFT-column path == through the dense-G0 path (L 12, Ny 8, W 2 and 4). 1.3e-11 and 1.5e-11.
  - **K2c (the Bridge's "Woodbury d against the stored B0 d"):** the plain sigma3d d assembly == the production exp081c d at B0 W2 (Dirichlet). 7.2e-12. The B0 d is not stored, so it was recomputed through production (as in EXP-100p).
  - **K3:** the reduction on a dense small torus (L 12, Ny 8, W 2): T(z) uniform (spread 4.0e-15); the production saddle_term T_sad == Ny T_c Sum sigma-dot (45.093125844873750 vs ...796); Sum sigma-dot == 2 Sum d / Bhat1_0(0) (1.3e-16); the kernel Bhat1_0(0) == the dense B1 row sum (3e-15).
  - **K4 (plant):** dropping the largest-residue pole of sector 0 (W = 2) moves P(R = 4) at L 32 by 6.5e-2 relative (> 1e-3). It fires.
  - The Bridge's "FFT G0 against your box G0 in the box limit": a periodic FFT has no Dirichlet limit, so K1 (FFT vs dense on the same torus) plus K2c (the d assembly vs production in the box) replace it. Stated, not hidden.
- **A1.5 Cost (MEASURED, probe.out, wall times only):** d at L = 128, Ny 32: 0.3 s per W. At L = 256: 0.6 s (W 2) and 0.9 s (W 4). Bhat1_0: under 0.1 s. Inferred: L = 512, Ny = 64 is about 8 s per W. The whole RUN takes about a minute.
- **A1.6 What P2-lite cannot settle.**
  - It is the counterterm-subtracted T_sad pair only: not t0, not g(s), not dk. It is on a mixed-state torus, and at k = 1 only.
  - PROCEED is necessary, not sufficient, for the rebuild.
  - A PARK says the walled-box programme's counterterm residual does not converge even without walls, at k = 1.
- **A1.7 Kill criteria.**
  - P2-lite is under 1 h by the measured probe, so the day-2 / day-4 dates of section 5 apply only to P1 and any rebuild.
  - Any control FAIL in RUN: STOP and report.

## A2. Amendment 2 (2026-11-29 ~14:00 IST). POST-RESULT: a new test motivated by a diagnosis made after the P2-lite result. Bridge GO. No y-infinite value existed when this was written.
- **A2.0 Record.**
  - The registered P2-lite reading, PARK (delta(16 -> 32) = 0.505; report.md, 600ffd6), STAYS in the record unchanged.
  - This rerun exists because a post-result diagnostic (exp101_p2lite_diag.py) found the P2-lite signal dominated by the compact-y low-momentum sectors: the p = 0 share of P fell 0.78 -> 0.52 -> 0.29 with Ny, and delta(16 -> 32) fell 0.453 -> 0.377 -> 0.322.
- **A2.1 Change: y INFINITE.**
  - The periodic y-sector sum (1/Ny) Sum_p is replaced by clustered Gauss quadrature: Int dq/2pi, with q = pi u^c on u in (0, 1), even weights, and default c = 3 (as sigma3d.FreeStripK).
  - The (x, t) torus (periodic x, antiperiodic t), the Woodbury twist, the windows and the reduction A1.2 are unchanged. The small-|q| sectors are kept (2D with mass |q|; gapped by antiperiodic t on the torus).
- **A2.2 Order.**
  - **P1 runs FIRST**, on the shared quadrature code. P1 = section 2, with its registered bands unchanged:
    - k = 1: kappa_lat(2, 4; inf)/kappa_free in [0.9521, 0.9663];
    - k = 2: kappa_lat(4, 8; inf)/kappa_free in [0.9950, 1.0090].
  - P1 uses the infinite-(x, t) G0 from the section-1 integral (pure state: no torus), with M per q node fed into sigma3d.FreeStrip's gk / C_line.
  - **A P1 FAIL stops everything.**
- **A2.3 P2-yinf reading (the same rule as amendment 1, A1.3).**
  - PRIMARY: L = 512, nq = 64, c = 3, s_cut = 3.0. P(R) = Sum_Omega_R (d_2 - d_4) for R = 4 ... 128.
  - **PROCEED:** delta(16 -> 32) <= 0.05 AND delta(32 -> 64) <= delta(16 -> 32).
  - **PARK:** delta(16 -> 32) > 0.25. This is the Bridge's "delta(16 -> 32) <= 0.25 to proceed" read as the park line, consistent with "the same pass rule as amendment 1".
  - **INCONCLUSIVE:** in between. It goes to Sumit.
  - **FIRM STOP (fixed now):** if P2-yinf reads PARK, the delta-kappa programme PARKS with the write-up. No further rescue test on this line without Sumit.
- **A2.4 Controls (each able to fail).**
  - P1: KA-box (the FS path on FreeStripK's box blocks == FreeStripK.S_per_L, 1e-12); the lattice identity (-Delta + m2) G = delta at 3 masses and 3 sites (1e-12 abs); the plant (M x (1 + 1e-3) at one q node moves kappa by > 10 x the nq drift).
  - P2: the amendment-1 controls K1-K3 still apply to the shared torus code, and they passed (controls_pre.out). New:
    - **known answer:** at L = 64, the y-quadrature window sums (nq 64) == the periodic Ny = 512 window sums, for W = 2 and 4 at R = 4, 8, 16, to 1e-6 rel, with s_cut = inf on both sides. (Antiperiodic t gaps every q-sector, so the periodic sum converges exponentially once Ny >> L, but only for an integrand analytic in q. A pole crossing s_cut = 3 would break that.)
    - Bhat1_0(0), y-quadrature vs periodic Ny 512, to 1e-6;
    - **plant:** dropping a pole at the first q node moves P(R = 4) by > 1e-3 rel.
- **A2.5 Quadrature sweep (P2; must stay under tolerance).**
  - Arms: nq 64 vs 96 (c = 3), and c = 3 vs 2 (nq 64), at L = 256.
  - Every P(R) must agree to <= 1e-4 rel, and delta(16 -> 32) to <= 0.005 abs. Otherwise INCONCLUSIVE (numerics).
  - Further arms: L = 256 vs 512; s_cut inf vs 3 (L 256); L = 128. If an arm moves delta(16 -> 32) across a band edge, the reading is INCONCLUSIVE.
  - P1's sweep is as registered (nq 32, 48, 64 and c = 2, drift < 1e-4).
- **A2.6 Reported, descriptive:** Sum sigma-dot per layer for W = 2 and 4, against Neon's -8/3 (a GUESS; the normalisation is unchecked).
- **A2.7 Cost.** INFERRED from the measured P2-lite probe (under 1 s per W at L = 256, Ny 32): nq = 64 nodes at L = 512 is about 30-60 s per W, and the whole P2RUN is under 30 min. P1: minutes (1D integrals).
- **A2.8 Cannot settle:** everything in A1.6 (the counterterm-subtracted T_sad pair only; a mixed-state torus in t; k = 1; necessary, not sufficient). The torus is still finite in x and t, but now L >> R, and y is infinite.
- **A2.9 (control-only fix, 2026-11-29, before any P2-yinf reading value).**
  - The P2 plant "drop a pole at the first q node" did not fire (4.96e-10 < 1e-3; p2_controls_run1_plantmisplaced.out kept). With q = pi u^3 clustering, the first node is at q ~ 1e-9, with quadrature weight ~ 1e-6. That is the fixed-index plant failure again (cf. EXP-100 (d) amendment 1).
  - The plant now drops the pole at the LARGEST-weight q node, with the same 1e-3 threshold. The P2 known-answer controls had already PASSED (5.0e-11 / 4.8e-11 / 4.3e-10), and they are re-run unchanged.
  - Also recorded: P1CONTROLS run 1 returned NaN (p1_controls_run1_NaN.out kept). Two causes:
    - m2 = 2 - 2 cos q underflowed to 0 at q ~ 1e-9;
    - arccosh(1 + x) lost x below 1e-16.
  - The fix uses the exact forms m2 = 4 sin^2(q/2), mu = 2 asinh(sqrt(x/2)) and sinh mu = sqrt(x(x + 2)), with the k-integral split by decades, plus a new lattice-identity row at m2 = 1e-18. P1CONTROLS then passed, and P1 has been read (PASS at both k). This fix was made before any P1 value.
