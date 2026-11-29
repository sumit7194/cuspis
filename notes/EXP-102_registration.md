# EXP-102 REGISTRATION (DRAFT, NOT RUN): the full O(N⁰) sum in the y-infinite window code, on the width pair, with R- and L-convergence [model: Opus 5.5]

*2026-11-29 ~14:00 IST. Sumit chose NOT to park after the EXP-101 firm stop, and authorised the full-sum test path. The Bridge asked for this draft: commit it and run nothing.*
- *A one-off derivation question is out to Neon and to Fable, on four points: whether dk is continuum-finite; the cancellation among t0 + T_sad + C[g]; an exact IR-convergent rewrite; and whether this window test is well posed.*
- *This text WILL be amended with whatever survives checking from those answers, before GO. No t0 or C[g] code exists yet, and no EXP-102 value.*

## 0. Question
- EXP-101: the counterterm-subtracted T_sad pair alone grows with the window radius R in the y-infinite torus.
- Does the FULL O(N⁰) sum on the (2, 4) pair converge in R and in the torus size L? Or does it grow too?
- The full sum is S⁽⁰⁾ = ½(t0 + T_sad + C[g]) − Y_bulk, the production estimator S_T0 (exp081d_analyze.S_T), with the bulk counterterm subtracted.

## 1. Geometry and objects (the EXP-101 amendment-2 machinery, extended)
- The (x, t) torus is L × L: periodic x, antiperiodic t. y is INFINITE, by clustered Gauss quadrature, as in exp101_yinf.py.
- Strip widths W = 2 and 4 (k = 1). The cut is the middle t-link. The twist is the production rank-2W Woodbury on FFT torus columns.
- **Window.** Ω_R holds the sites within Chebyshev distance R of the cut links. The window truncates ONLY the twist-induced change δB^(β) = B^(β) − B1, to Ω_R × Ω_R.
  - B1⁻¹ is the FULL-torus inverse (translation-invariant, by FFT), with its entries restricted to Ω_R.
  - For a δB supported on Ω_R, det(1 + B1⁻¹ δB) = det(1 + (B1⁻¹)_{ΩΩ} δB_{ΩΩ}) exactly (Sylvester). So R tests only the far tail of δB, not any truncation of B1.
- **Terms, each per unit y-length:**
  - **t0_R** = Σ_k-quadrature Tr[(B1_k⁻¹)_{ΩΩ} (∂_n B_k^(0))_{ΩΩ}]. This is the continued β = 0 sector, by the production pole/residue continuation (sigma3d.inner_beta0, dn), restricted to Ω_R.
  - **T_sad**: as EXP-101 (exact on the whole torus; reduction A1.2, T_sad = T_c Σσ̇), and also window-restricted, T_sad,R, for consistency with t0_R and C_R.
  - **C_R** = C[g_R], with g_R(β) = Σ_k-quadrature log det[1 + (B1_k⁻¹)_{ΩΩ} δB_k^(β)_{ΩΩ}] at the production 48 C-nodes (route_b: cpts 12, panels 0-0.5-1.5-3-6) and the production impact/s_max rule (exp081d_analyze.S_T).
  - **Y_bulk** = ½ c Σσ̇, with c the STORED bulk torus value (exp085/E.json: hi c(384) = −0.114105506; lo end as the bracket).
    - c is a UV constant. The site-resolved Λ-split of c_A is gauge-dependent on an antiperiodic torus (EXP-101 A1.2), so it is not used.
- **Pair:** dk(2, 4; L, R) = −(S⁽⁰⁾(2) − S⁽⁰⁾(4)) / (1/2 − 1/4), per unit y-length.

## 2. Timing probe (run FIRST at GO; wall times only, no value printed)
- At L = 64, R = 8 and L = 128, R = 16, for W = 4, measure:
  - one t0_R evaluation;
  - one g_R(β) node (β = ½ + i·1.974);
  - the B1⁻¹ restriction;
  - the peak memory.
- The projection = t0 + 48 g-nodes + T_sad for each W and each (L, R) arm, scaled from the measured node.
- **Coding estimate (from today's MEASURED pace, not a guess):** P2-lite and P2-yinf each took about 1 h to code, control and run. t0_R and C_R reuse inner_beta0 / inner on Woodbury columns plus the window restriction, so about 2-3 h including the box-limit KA. Inferred from that pace.
- If the probe projects more than 12 h of compute, back to the Bridge before running.

## 3. Controls (each able to fail), in run order
1. **Box-limit KA (the strongest).** The same full-sum code, run with the Dirichlet-box G0 of EXP-100 B0, periodic y with Ny = 16 sectors (not quadrature), and the window equal to the whole box, must reproduce the STORED B0 checkpoints for W = 2 and 4 (route exp100_route):
   - t0 to 1e-10 rel (stored −45.04508847786637 and −53.32704478554899);
   - T_sad to 1e-10 (48.521284909968855 and 57.33132123812816);
   - g at the 5 check nodes, against the stored g| values, to 1e-10;
   - C0, through exp081d_analyze.S_T on the code's 48 g values, to 1e-9.
2. **y known answer:** at L = 32, with the window equal to the whole torus, the y-quadrature t0, T_sad and g == the periodic Ny ≫ L sums (Ny = 256), to 1e-6, with s_cut = inf on both sides (the EXP-101 A2.4 basis).
3. **Sylvester check:** on a small torus (L = 16, the whole torus as the window), the windowed log det == the direct full-torus log det (dense), to 1e-10.
4. **Plants:**
   - g at one C-node × (1 + 1e-3) must move dk by its linear prediction;
   - truncating δB to Ω_{R−2} in place of Ω_R must move C_R by more than 10 × the quadrature drift (the window does matter).
5. **Nuisance sweep, under tolerance or the reading is INCONCLUSIVE (numerics):** quadrature nq 48 vs 64, clustering c = 2 vs 3, and cpts 12 vs 16. dk drift <= 1e-4 rel.

## 4. Reading (fixed now; may be amended after the Neon/Fable answers, BEFORE GO)
- **R-convergence** at the largest affordable L (probe-chosen, L >= 4R): dk(R) for R = 4, 8, 16 (24 if affordable).
  - δ(R → 2R) = |dk(2R) − dk(R)| / |dk(2R)|.
- **L-convergence**, which bounds the torus's mixed-state contamination: dk at fixed R = 8 for L = 4R, 8R and 16R must change by <= 2% between the two largest L. Otherwise INCONCLUSIVE: the torus state is too mixed for that R.
- **PASS:** δ(8 → 16) <= 0.05, δ(8 → 16) < δ(4 → 8), and the L-check holds.
  - It MEANS the full O(N⁰) sum at k = 1 is IR-convergent in the y-infinite window code. The IR growth of the T_sad piece cancels in the sum.
  - Next: the value gate for k >= 1.5 in the same code. dk(2, 4; ∞) at k = 1 is then a candidate number, flagged with the remaining mixed-state and lattice (k = 1) caveats.
- **PARK:** δ(8 → 16) > 0.25, OR the increments grow.
  - It MEANS the full sum grows with R as computed: dk at O(N⁰), as formulated here, is IR-divergent in this geometry at k = 1.
  - That goes to Sumit, with the Neon/Fable answers on continuum finiteness, as the park-or-reformulate decision.
- **INCONCLUSIVE:** anything else. It goes to Sumit with the numbers.
- **Reported, descriptive:**
  - each piece's own R-dependence (t0_R, T_sad,R, C_R, Y_bulk): which pieces carry the growth, and whether they cancel;
  - the bulk-c bracket (hi/lo).

## 5. Run discipline and stop date
- 1 BLAS thread, nice 10, pgate, freepct_guard (pause-only), no-kill watchdog, no caps.
- Every (W, L, R, β-node) is checkpointed (exp081d_results/exp102/).
- **Stop date:** GO + 24 h. If no reading by then, pause at the last checkpoint (never kill) and report the state with the measured per-node times.
- A control FAIL at any point: STOP, report, and ask why it fired before changing anything.

## 6. What EXP-102 cannot settle
- k = 1 only (W = 2, 4), at lattice scale. Nothing about the continuum limit without k >= 1.5 runs.
- The torus is a mixed state in t. The L-check bounds its effect but does not remove it. A pure-state construction (infinite t) is not attempted here.
- A PASS shows IR convergence of the sum as formulated. It does not validate the formulation, which is the question out to Neon and Fable.
