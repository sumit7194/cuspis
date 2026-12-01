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

## A1. Amendment 1 (2026-11-29 ~14:40 IST; Bridge GO): Gates 0-4 in the C-line representation. Supersedes sections 1-4 where they differ. No EXP-102 value exists beyond gate (a) and its diagnostic.
- **A1.0 Inputs.**
  - The Neon and Fable answers (UNVERIFIED).
  - Gate (a) and its diagnostic (6a1a79a):
    - t0's continuation is right at integer n;
    - the rewrite's identity holds to <= 5.2e-9 at A2 / B0W2 / B0W4, in ONE representation;
    - the pole-tail and C-line splits of the off-diagonal single-factor D differ by 12%.
  - **Design rule (fixed):** Term A, Term B and C[g] are ALL built from C-line objects. The pole-tail off-diagonal D is never used.
- **A1.1 Geometry (gauge-trivial).**
  - A PERIODIC n x n x n torus (x, t, y), with the ZERO MODE EXCLUDED from G0. That is the construction of the stored bulk c(384) (exp085c TORUS). It is translation-invariant with no sign twist, so Sigma~1(0) and Lambda are well defined (unlike on the antiperiodic torus, EXP-101 A1.2).
  - The strip has W = 2 and 4 (k = 1); the cut is the middle t-link for all y; the twist is the production rank-2W Woodbury on FFT columns, per y-sector.
  - **The IR limit is n -> infinity.** Windowed pieces use R <= n/4.
  - The periodic t makes the state mixed. Its effect falls with n and is bounded by the n-checks. It is not removed.
  - **Massive variant** (Neon's diagnostic): m^2 > 0 added to every sector, in place of the zero-mode exclusion, at m W in {1/2, 1/4, 1/8}, with n >= 20/m. Every piece then converges exponentially, so the cancellation can be seen before m -> 0.
- **A1.2 Objects (all C-line; 48 production C-nodes: panels 0-0.5-1.5-3-6, cpts 12, extended to s = 9 where a tail check needs it).**
  - Kdot_p = 1/2 C[K_p(a) + K_p(-a)] (2W x 2W) and Gdot_p = -A_p Kdot_p A_p^T.
  - Sigma1(r) = 4 B1^-1(r) G1(r), Sigma1_ren = Sigma1 - Sigma~1(0) delta, K~_ren(p) = G~1(p)^2 [Sigma~1(p) - Sigma~1(0)].
  - **Term A, two ways:**
    - (A_trace) = -1/2 Sum_p Tr_2W[K_ren,p(cut sites) Kdot_p], from momentum-space K_ren (FFT; no window);
    - (A_local) = 2 Sum_{x in Omega_R} Sum_{r != 0} B1^-1(r) G1(r) [Gdot(x, x + r) - 1/2 d(x) - 1/2 d(x + r)], in position space from the A columns.
  - **Term B** = Tr(B1^-1 Qdot), Qdot = C[Delta^(a) o Delta^(-a)], in the window.
  - **R2** = Term B + 1/2 C[g] = 1/2 C[log det(1 + M_beta) - Tr M_beta] (Fable), with M_beta = (B1^-1)_{Omega Omega} dB^(beta)_{Omega Omega} (the window truncates only dB; Sylvester-exact).
  - **S^(0)(W) = A + R2;** dk(2, 4) = -(S(2) - S(4)) / (1/2 - 1/4), per unit y-length.
- **A1.3 Identity tolerance: 1e-8 relative.** Basis: a numerics floor from the three geometries observed in gate (a) (5.2e-10, 3.5e-9, 5.2e-9). It was chosen after seeing those three values and before any new value. Every gate keeps a plant that must fail.
- **A1.4 Gates (in order; a gate FAIL stops the line and goes to the Bridge).**
  - **GATE 0 (convention; minutes):**
    - (a) On the periodic zero-mode-excluded torus at n = 16, 24, 32, Neon's delta(1/g_c) = -(1/n^3) Sum_p G~^2 [Sigma~(p) - Sigma~(0)] == our c formula (exp085c c_of_n, verbatim), to 1e-10. That fixes the N-convention between Neon (Sigma = 4 B^-1 G) and Fable (Sigma = (4/N) B^-1 G).
    - (b) On the same torus with a strip: Lambda uniform (spread <= 1e-10), and (1/2 T_sad - Y) / Sum_3D d == -2 Sum_r B1^-1(r) G1(r), to 1e-10.
    - Plant: Sigma~ x (1 + 1e-6) at one momentum moves delta(1/g_c) by its prediction.
  - **GATE 1 (Fable's sum rule, box, C-line):**
    - C[Tr M_beta] == -2 Tr(B1^-1 Qdot) at B0W2 and B0W4. The right-hand sides come from the gate (a) Q_*.json: so C[Tr M] must be +2.712453 and +14.548237, to 1e-8.
    - Tr M_beta = Sum_k Tr(B1_k^-1 dB_k^(beta)) from sigma3d.inner at the 48 C-nodes (s_cut = inf).
    - Plant: Tr M x (1 + 1e-6) at one node.
  - **GATE 2 (Neon's full identity on a small dense periodic torus, n = 12, zero mode excluded):** A_trace + Term B + 1/2 C[g] == the production 1/2 (t0 + T_sad + C[g]) - Y, all on that torus with Y from the same torus's c, to 1e-8 (whole torus as the window). Plant: Kdot x (1 + 1e-6) in one sector.
  - **GATE 3 (decisive: Term A):**
    - (i) A_local(R -> n/4) agrees with A_trace, to 1e-6 rel at the largest R (window-limited; recorded as a check that can fail, not a 1e-8 identity).
    - (ii) IR convergence of the PAIR A(2) - A(4) in n = 32, 64, 128, 256 (A_trace only at 256). delta_A(n -> 2n) = |A_pair(2n) - A_pair(n)| / |A_pair(2n)|.
    - PROCEED if delta_A(128 -> 256) <= 0.05 and shrinking. PARK if > 0.25 or growing. A PARK here means the derivation or the far-field claim is wrong.
  - **GATE 4 (R2):** the pair R2(2) - R2(4), R-convergence at the largest affordable n (R = 4, 8, 16, plus 24 if the probe allows), and an n-check at fixed R = 8 (n vs 2n). The same 0.05 / 0.25 bands at the largest R-step.
- **A1.5 PRIMARY reading:** dk(2, 4) = the pair of (A + R2) at the largest (n, R) reached.
  - **PASS:** Gate 3 (ii) PROCEED, AND Gate 4 PROCEED. MEANS the full O(N^0) sum at k = 1 is IR-convergent in this formulation; the growth seen in T_sad cancels against t0 as both readers derived. Then the k >= 1.5 value gate. dk(2, 4) at k = 1 becomes a candidate number with its mixed-state and lattice caveats. Its sign is reported; the dk < 0 guess is NOT a gate.
  - **PARK:** Gate 3 or Gate 4 PARK. To Sumit, with the readers' answers.
  - **INCONCLUSIVE:** otherwise, to Sumit with the numbers.
- **A1.6 Diagnostics (DESCRIPTIVE).**
  - The massive variant: each piece, and the cancellation, at m W = 1/2, 1/4, 1/8.
  - The far-field ray test: r ln(r/W) d(r) along x at t = tcut on the largest torus. If the readers are right it is about constant; reported against their -1/8 (continuum units, a GUESS).
  - Sum sigma-dot x ln n (Fable's 1/ln check).
- **A1.7 Probe (MEASURED, run first at GO).** Wall time and peak memory at n = 32 and 64 for: Gate 0; one Gate-1 node; Gate 2 at n = 12; A_trace and A_local; Term B and one C[g] node at R = 8.
  - The projection is scaled from those. More than 12 h goes back to the Bridge.
  - Coding: about 2-4 h (today's measured pace: about 1 h per pilot of similar size).
- **A1.8 Stop date:** GO + 24 h. Pause at the last checkpoint (never kill) and report. A control FAIL means STOP and ask why it fired.
- **A1.9 Cannot settle:** everything in section 6, plus the zero-mode exclusion (an IR prescription, shared with the stored c(384)), whose effect is bounded only by the n-checks.

## A2. Amendment 2 (2026-11-29 ~14:55 IST; Neon read of A1, relayed by the Bridge; before any EXP-102 value beyond gate (a)). Fixes 2, 4, 5 and 6.
- **A2.0 Noted from the read (not changes):**
  - The torus setting is sound for an IR test.
  - Zero-mode exclusion is an O(1/n) shift. The thermal (periodic-t) contamination is about W/n^2 per unit y-length; fixing sigma = 0 instead of the true T^3 gap gives O(1/n). So the extrapolation will NOT assume pure 1/n^2.
  - Expected rates (Neon, UNVERIFIED): the A pair O(1/n); R2 about 1/(n ln^2 n); dyadic increments shrinking about 1.7-2.0 times per doubling.
- **A2.1 (fix 2) Gate 3 agreement moved.**
  - The 1e-6 A_local == A_trace agreement is now required UNWINDOWED, on the dense n = 12 torus inside Gate 2 (whole torus as the window), at 1e-8.
  - At large n, windowed A_local is only checked to approach A_trace like O(1/R) (DESCRIPTIVE: R |A_local(R) - A_trace| reported for R = 4, 8, 16). No 1e-6 test across a window.
- **A2.2 (fix 4) Bands tightened, with a dyadic-ratio test.** Throughout, Delta(n -> 2n) = dk(2n) - dk(n), with dk = the pair of (A + R2).
  - **PROCEED:** |Delta(128 -> 256)| / |dk(256)| <= 0.02, AND the dyadic ratio |Delta(128 -> 256) / Delta(64 -> 128)| <= 0.65 (power-law decay, not ln n).
  - **PARK:** |Delta(128 -> 256)| / |dk(256)| > 0.25, OR a dyadic ratio >= 1 (not shrinking).
  - **INCONCLUSIVE:** otherwise.
  - The same rule applies to R2's R-doubling at the largest n (R 8 -> 16 against 4 -> 8).
  - Absolute increments are reported in dk and in R_D units.
  - Reading of "0.02": the read's "<= 0.02 in dk units" is taken as a RELATIVE 2%. An absolute 0.02 would exceed the guessed |dk| itself. Stated so the Bridge can correct it.
- **A2.3 (fix 5) The continuation ambiguity (argued, and tested where cheap).**
  - **Where it sits.** Gdot = -A Kdot A^T, so the ambiguity is entirely in the 2W x 2W core Kdot. K(a) = (C(z)^-1 + M)^-1 is RATIONAL in z = e^{2 pi i a}.
  - **The canonical continuation.** (1/n) Sum_k K(e^{2 pi i k/n}) has the closed-form continuation of the pole-tail representation, a finite sum of z_j^n terms. It is bounded for Re n >= 1, so under Carlson's theorem it is the unique continuation with growth below e^{pi |n|}.
  - **Why the C-line single-factor rule can differ.** K's poles lie ON Re a = 0, the boundary of the strip, where the bare C-rule's derivation is not secured. Argued, not proved.
  - **dk depends on the SUM, not the split.** S = A + R2 = 1/2 (t0 + T_sad + C[g]) - Y. That is pinned by:
    - t0 (the canonical pole-tail continuation of the product; integer-n verified to 1.9e-10 at B0W4);
    - the outer C[g] (production; validated in EXP-079: P3 free scalar, P4' integer n = 2..6, P5 two outer routes);
    - T_sad and Y.
    - The gate (a) diagnostic showed that the C-line split ALSO closes to t0 (5.2e-9). So a non-canonical split cannot shift dk, provided A and R2 share one representation, which the A1 design rule enforces.
  - **Consequences (fixed now):**
    - (i) **The go/park signal is dk** (the pair of A + R2, A2.2).
    - (ii) **Gate 3's A-alone convergence is REPRESENTATION-LABELLED and DESCRIPTIVE for go/park.** It is reported in the C-line split, and also in the canonical (pole-tail) split, where the PAIR is cheap enough to run.
    - (iii) **Independent continuation check (cheap; a 2W x 2W object; must be able to fail):** at B0W2, B0W4 and the n = 12 torus:
      - the honest integer sums K_n = (1/n) Sum_{k=0}^{n-1} K(k/n) for n = 1..8 must equal the pole-tail closed form at each n, to 1e-12;
      - the pole-tail form must stay bounded along n = 1 + i tau, tau in [0, 4] (its growth reported against e^{pi |n|});
      - the difference Kdot_line - Kdot_poles is reported (it is expected to be nonzero off the diagonal, about 12% at B0W4).
      - If the honest sums do NOT match the pole-tail form, STOP: the canonical continuation is not what we think.
  - **Neon's Peschel / modular-Hamiltonian alternative:** NOT taken. It needs the lattice Euclidean-time transfer-matrix construction for off-slice points: more code and more conventions to get wrong. And dk depends on the canonical SUM, which is already pinned. Stated so the Bridge can overrule.
- **A2.4 (fix 6) R2's B1^-1.** CONFIRMED by the A1 text ("the window truncates only dB; Sylvester-exact"): M_beta uses the FULL-torus B1^-1 (FFT), restricted to Omega x Omega, NEVER the inverse of the window-restricted submatrix. Added: a C-node check at the largest n, 48 vs 96 nodes (cpts 12 vs 24). The R2 pair drift must be <= 1e-6 rel; otherwise INCONCLUSIVE (numerics).
- **A2.5 Unchanged:** the probe first; the identity tolerance 1e-8 (basis as in A1.3); plants in every gate; stop date GO + 24 h; the cannot-settle list.

## A3. Amendment 3 (2026-11-29 ~15:20 IST; Bridge G4 ruling after the measured probe; before any G4 value)
- **Probe (measured, probe.out):** one R2 C-node took 11.3 s at n = 32 and 34.3 s at n = 64 (R = 8, N_Omega = 320). A_trace takes under 1 s.
- **G4 sweep:** R = 4, 8, 12 at n = 64, plus the n-check at R = 8 (n = 32 / 64 / 128).
  - Node-split into single-thread processes as in EXP-100 B. Start with 2 processes; add a 3rd and 4th only if the box load stays under 8 for 10 minutes.
  - The split-vs-whole KA is run on one node (bitwise).
  - nice 10, pause-only guard, 25% check-in.
- **R2's non-doubling rule (a stated deviation; replaces the dyadic rule for R2 only):** ratio = |Delta(8 -> 12)| / |Delta(4 -> 8)|.
  - Basis: 1/R decay predicts 0.33; ln-type growth predicts 0.585.
  - **PROCEED:** ratio <= 0.45 AND |Delta(8 -> 12)| / |dk| <= 2%.
  - **PARK:** ratio >= 0.585 OR > 25%.
  - **INCONCLUSIVE:** otherwise.
- **GO for G4** only after the cheap gates (KN, G0-G3) pass. Any FAIL there stops the line first.

### Record: the KN check (A2.3 iii) FAILED as registered. STOP before G0 (2026-11-29 15:15)
- **KN run 1** (KN_run1_plainresidues.out): honest integer K_n against the pole-tail closed form, tolerance 1e-12. B0W2 2.0e-10, B0W4 4.9e-01, T12W2 4.4e-10: FAIL at all three.
- **My own bug:** the run-1 growth metric divided by |K_poles(1)|, which is about 0 (K(0) = 0). The ratios of about 1e10 it printed are meaningless. Fixed in the diagnostics (normalised by max |honest| over n = 2..8): growth along n = 1 + i tau is bounded, at about 2.0x.
- **Why it fired (KN_diag.out, KN_sector.out; descriptive):**
  - For n >= 2, every sector matches to <= 2.2e-11 at B0W4, and to 6e-11 at the G level at B0W2. So the pole-tail closed form IS the continuation of the integer sums for n >= 2.
  - The failure is at n = 1, where the honest value is exactly 0 and the closed form must cancel O(1) terms:
    - The high-s poles (s about 3-4) have residues of order e^{2 pi s} (|Rp| up to 4.7e9), so their n = 1 tails are each O(0.5).
    - Their residues are only accurate to about 1e-7 ... 4e-3 (contour-radius dependence grows with |Rp|), and the n = 1 error tracks |Rp| (2e-7 -> 3e-3).
    - Sector 6 has only 3 of its 4 poles (the reciprocal-pair filter of _poles drops a badly conditioned large-s root), which gives the 0.49.
  - Not a continuation problem. The pole census shows no complex or negative-real roots (real z in (0, 1), their reciprocals, and z = 0 only).
- **Consequences:**
  - The pole-tail representation of the OFF-DIAGONAL single-factor objects (K near n = 1, D, Kdot_poles) is NUMERICALLY unreliable at W = 4. So the gate (a) "12% split difference" (6a1a79a) is most likely pole-tail numerical error, not a genuine non-uniqueness. Grade: partially verified; the C-line representation does not use residues.
  - **Production is NOT affected at these geometries** (verified, g_scut_check.out): at B0W4 every g node changes by only 5e-9 to 3e-7 between s_cut = 3 and inf. t0 (2e-7) and d (4.5e-10) were already known to be insensitive.
  - A side check I ran, "inner(1, beta) == 2 G1 o G^beta" (inner_n1_check.out), was INAPPLICABLE. production inner is the joint (n, beta) continuation of the outer sum, anchored at beta = q/n, so it is not expected to equal the k = 0 term at non-integer beta (it "fails" at W2 too). The check was wrong, not the routine.
- **The registered STOP stands.** It goes to the Bridge.

## A4. Amendment 4 (2026-11-29 ~15:30 IST; Bridge KN ruling). POST-RESULT: written after the KN result and before G0.
- **A4.0 Record (verbatim): KN as registered = FAIL** (honest integer K_n == pole-tail closed form at 1e-12): B0W2 2.0e-10, B0W4 4.9e-01, T12W2 4.4e-10 (KN_run1_plainresidues.out).
- **A4.1 The canonical continuation.** The n >= 2 HALF of KN is accepted as the evidence that the pole-tail form continues the integer sums: every sector <= 2.2e-11 at B0W4 (KN_sector.out) and 6e-11 at B0W2 (KN_diag.out). This is the n >= 2 half of KN ONLY. The n = 1 point is replaced by A4.2.
- **A4.2 The n = 1 point, residue-free (the C-line family).**
  - The production outer route (ii) (sigma_engine.lattice_Qcont_route_ii) uses the shifted Abel-Plana at eps = 1/(2n):
    Sum_{q=1}^{n-1} f(q/n) = n Int_eps^{1-eps} f + Int_0^inf (-2 i n) [f(eps + it) - f(eps - it)] / (e^{2 pi n t} + 1) dt.
    At n = 1, eps = 1/2: this is the C-line family.
  - Applied to the UNsymmetrised 2W x 2W K(a), per sector, the n = 1 value is the tail alone, and the honest value is exactly 0 (an empty sum).
  - Since K(-a) = K(a)^T, the integrand is the antisymmetric part K - K^T at a = 1/2 + it. That is NOT zero pointwise, so the vanishing of the integral is a real check. It uses NO residues.
  - Also n = 2 ... 6: AP_n[K] == the honest Sum_{q=1}^{n-1} K(q/n).
  - Geometries: B0W2, B0W4 (plain sigma3d slices) and the n = 12 periodic torus (dense), every unique sector.
  - **Tolerance (from the method, fixed now):** 10 x the quadrature-doubling estimate |AP(Mt = 64, Mx = 36) - AP(Mt = 128, Mx = 72)|, with the tail cut at t = 6, bounded by e^{-12 pi} max|K|, and a floor of 1e-12 (relative to max|K| on the line).
  - **Must-fail control:** f_plant(a) = K(a + 1/2), which puts the poles ON the integration line. |AP - honest| must exceed 1e3 x the tolerance at one sector per geometry.
  - **PASS:** every sector within tolerance at n = 1 ... 6, and the plant fires. **FAIL:** STOP and report.
- **A4.3 Test the diagnosis (alongside G0-G3; must finish before any claim about the 12% split).** Predictions, written before running:
  - (i) Fixing the reciprocal-pair filter in _poles (taking each root z < 1 by its own conditioning instead of the |ev z - 1| < 1e-6 pair test) restores sector p = 6's 4th pole at B0W4, and takes that sector's n = 1 error from 0.49 down to the level of its neighbours (p = 5 and 7: 2.6e-4 and 2.2e-3).
  - (ii) Refining the high-s residues (a contour-radius extrapolation r -> 0 from r = 1e-4, 1e-5, 1e-6, and M = 64 nodes) lowers the n = 1 error in step with the residue error: the per-sector n = 1 error falls by at least the factor by which the residue radius-dependence falls.
  - Until both hold, "the gate (a) 12% split is pole-tail numerical error" is called LIKELY, not verified, everywhere.
- **A4.4 Kept on record:**
  - production is unaffected (g at B0W4: 5e-9 to 3e-7 between s_cut 3 and inf; t0 2e-7; d 4.5e-10);
  - the inapplicable inner(1, beta) side check, with its reason (joint (n, beta) continuation anchored at beta = q/n).
- **A4.5** The rewrite stays C-line only (A1).
- **Order:** A4 commit -> A4.2 and its control. If they PASS: G0-G3, then G4 under A3. A4.3 runs on a free core.

### Record: A4.2 FAILED as registered. STOP before G0 (2026-11-29 15:30)
- **Run 1** (A42_run1_symmetricformula.out/.json): the shifted-AP vs honest check failed at every geometry. |AP - honest| was 1e-3 to 1e-2 at W2 and the torus, and up to 7e-6 at W4, at n = 1 ... 6, against a tolerance of about 1e-12. The plant fired.
- **Why it fired (A42_diag.out; descriptive):** MY ERROR. The route-(ii) tail -2in[g(eps + it) - g(eps - it)] is the 4-term midpoint Abel-Plana REDUCED by the reflection symmetry g(beta) = g(1 - beta). That symmetry holds for route (ii)'s outer g, but NOT for K: K(1 - a) = K(-a) = K(a)^T.
- **The general 4-term form,** -in[f(eps + it) - f(eps - it) - f(1 - eps + it) + f(1 - eps - it)] / (e^{2 pi n t} + 1):
  - sanity f = e^{2 pi i a}: exact (-1 at n >= 2, 0 at n = 1);
  - on K at B0W2 and B0W4: it reproduces the honest integer sums at n = 2 ... 6 to <= 2e-13 and <= 2e-17. That is residue-free, and tighter than the pole-tail form's 2.2e-11.
- **The n = 1 point.** In the 4-term form at eps = 1/2 the four terms cancel IDENTICALLY for any f (observed 1e-20 to 1e-23). So the n = 1 value of the C-line family is a check that CANNOT FAIL. The Bridge's A4.2 n = 1 requirement cannot be met by any C-line-family test; this is stated, not hidden.
- **What it shows (descriptive, pending the Bridge):**
  - The C-line family is a residue-free continuation of the integer sums (n >= 2), and Kdot_line is its derivative at n = 1.
  - Both it and the pole-tail form match the integers and are bounded (growth about 2x along n = 1 + i tau, KN_diag). By Carlson they are the same function (argued). That makes the 12% split difference a pole-tail numerical error, which is MORE likely but still not verified until A4.3 runs.
- **The registered STOP stands.** It goes to the Bridge.

## A4b. Amendment 4b (2026-11-29 ~15:45 IST; Bridge A4.2' ruling). POST-RESULT: the diagnostic had already run A4.2' at B0W2 and B0W4.
- **Why A4.2 is replaced.** The A4.2 n = 1 requirement (as the Bridge ruled it, and as I registered it) asks for a value that the 4-term C-line form gives as 0 for ANY f. That is a check that cannot fail, which breaks control rule 2. A4.2 run 1 = FAIL verbatim (A42_run1_symmetricformula.*). The cause was my use of route (ii)'s 2-term tail, which relies on g(beta) = g(1 - beta); that holds for route (ii)'s g, not for K (K(1 - a) = K(a)^T). **The n = 1 point is untestable in this representation.**
- **A4.2' (replaces A4.2):** the 4-term C-line family == the honest integer sums Sum_{q=1}^{n-1} K(q/n) at n = 2 ... 6, at B0W2, B0W4 and the n = 12 torus, every unique sector.
  - Tolerance: max(10 x the quadrature-doubling estimate (Mx, Mt) = (36, 64) vs (72, 128), 1e-12), relative to max|K| on the line.
  - Plant: K(a + 1/2), which must FAIL (> 1e3 x tolerance).
- **A4.2c (NEW): Carlson growth check.** The C-line continuation K_line(n) = (1/n) AP4[K](n), at complex n = 1 + i tau.
  - Normalised by max_{n=2..8} |honest K_n|, per sector, at B0W2, B0W4 and the n = 12 torus.
  - tau in [0, 6] (fixed now). Fit log max|K_line(1 + i tau)| against tau, linearly over tau in [2, 6]; the slope is the exponential type.
  - **PASS:** slope <= 1.0 in every sector (margin pi - 1 = 2.14 below Carlson's pi).
  - **Plant:** K + c sin(pi n), with c = 1e-3 x the normalisation (zero at every integer, type exactly pi). The fit must report a slope >= 2.5 at one sector per geometry.
  - **FAIL:** STOP.
- **A4.3: disclosure and closure criterion.**
  - A4.3 (i) and (ii) ran (A43.out) AFTER their predictions were committed (A4, 9de3491). Results:
    - (i) HOLDS: p = 6 regains its 4th pole, and its n = 1 error goes 0.486 -> 1.56e-3, the level of its neighbours.
    - (ii) HOLDS at r = 1e-3, M = 64: the n = 1 errors fall 1e3-1e4 fold (for example p = 8: 3.05e-3 -> 2.24e-6) and track the residue change for p <= 3. r = 1e-2 is invalid for p >= 4, because it encloses the neighbouring pole at spacing about 0.01.
  - **A4.3b (the derivative-level test) was RUN BEFORE this closure criterion existed** (A43b.out): the per-sector Kdot_poles (fixed filter, refined residues) against Kdot_line, and the rebuilt T0'.
  - **The closure criterion, written now and after that run (flagged):** "the split closes" iff the T0' gap (pole-tail vs line) falls by >= 10x from the gate (a) value (0.2445, i.e. 0.63% relative) AND the per-sector Kdot gap falls with the residue error.
  - Observed: T0' gap 0.2445 -> 1.4e-7 (3.6e-9 relative), so it fell about 2e6 x. Kdot per sector: 2e-9 ... 4e-5 (larger where the residues are larger). Reading: the split CLOSES, graded verified but post-hoc with respect to the criterion's wording.
  - So the gate (a) "12% split" was pole-tail numerical error: a dropped pole (reciprocal filter) plus inaccurate large-s residues.
- **Order (Bridge):** A4.2' and A4.2c, with their plants firing; then G0-G3, then G4 under A3. No G4 result is interpreted until A4.3 has run, and it now has (A43.out, A43b.out).

### Record: A4.2' + A4.2c run (A42p.out; 2026-11-29 15:50). One registered control FAILED -> STOP before G0
- **A4.2' main check: PASS** at B0W2 / B0W4 / T12W2. The 4-term C-line family == the honest integer sums at n = 2 ... 6 in every sector; worst |e|/tol = 9.4e-5 / 2.4e-5 / 2.8e-4.
- **A4.2c Carlson growth: PASS** at all three. Fitted types (tau 2..6): max +0.069 / +0.077 / +0.024, against PASS <= 1.0. The sin(pi n) plants are flagged at +2.92 / +2.86 / +2.94 (>= 2.5).
- **A4.2' plant K(a + 1/2): FAIL at B0W4.** It fired, but at 21x tol, below the registered 1e3x. B0W2 and T12W2 fired (5.4e4x, 1.4e4x).
- **Why it fired weakly (A42p_plantdiag.out; descriptive):** the plant was placed at a FIXED sector (index 2) and n = 3. At B0W4 sector 2 the shifted poles lie at s >= 0.75, so their effect on the n = 3 Abel-Plana is suppressed by about e^{-2 pi 3 s} ~ 7e-7.
  - Placed by impact (the smallest-s sector, n = 2), it fires at 1.8e7x / 2.7e5x / 1.4e6x tol.
  - The control was weak, not the routine. It is the same fixed-placement lesson as EXP-100 (d) amendment 1 and EXP-101 A2.9.
- **The registered STOP stands.** It goes to the Bridge, with a proposed control-only fix: place the plant at the smallest-s sector and n = 2. That fix is already run as the diagnostic above.

## A4c. Amendment 4c (2026-11-29 ~16:00 IST; Bridge GO; before G0). Plant mechanism; the B0W4 plant record; the A4.3 label.
- **A4.2' B0W4 plant = FAIL (verbatim):** 21x tol against the registered 1e3x. Cause: a FIXED placement (sector 2, n = 3), where the poles sit at s >= 0.75. It still fired, but below the registered strength, and a narrow miss is a FAIL (control rule 8).
  - Replacement, labelled POST-RESULT: placement by impact (the smallest-s sector, n = 2). It fires at >= 2.7e5x at every geometry (A42p_plantdiag.out).
  - It does not touch the target, so A4.2' stands.
- **A4.3: VERIFIED, labelled post-hoc for the criterion's wording.** The 12% split = "pole-tail numerics (a dropped pole and large-s residues), closed by A4.3 (T0' gap 0.2445 -> 1.4e-7); criterion post-hoc". Predictions (i) and (ii) were committed in A4 before the run.
- **Plant mechanism, from now on in EXP-102.** Every must-fail plant is (a) placed by impact OR applied in every sector, and (b) PRE-RUN once, at an OFF-GATE configuration, before the registration that uses it, with its firing ratio written here. A plant without a pre-run ratio is not registered.
- **G0-G4 plants (PRE-RUN, plants_prerun.out):**
  - **G0a:** Sigma~ x (1 + 1e-6) at EVERY momentum except 0 (it was one momentum, weight about 1/n^3). Pre-run at n = 8: ratio 2.3e5 x the 1e-10 tolerance. Registered threshold 1e3.
  - **G1:** Tr M x (1 + 1e-5) on the total (it was 1e-6, only 2x its threshold). Ratio 1e3 x the 1e-8 tolerance, analytic. Threshold 1e-6 relative (10x margin).
  - **G2:** K x (1 + 1e-5) in EVERY sector (it was a fixed sector 1, 1e-6). Pre-run at a dense n = 8 torus: |dA|/|A| = 1.0e-5, i.e. about 1e3 x the 1e-8 tolerance. Threshold 1e2 x (10x margin).
  - **G3 / G4 / PRIMARY (decision-rule plants):** synthetic sequences through the registered band functions. 1/n -> PROCEED and c ln n -> PARK (dyadic, A2.2); 1/R -> PROCEED and c ln R -> PARK (R2, A3). Pre-run: all four as required. Re-run inside every G3 / G4 call.
- Order: G0 -> G1 -> G2 -> G3 (A-alone, descriptive) -> G4 under A3 (2 processes, 25% check-in) -> the PRIMARY reading. A PARK or INCONCLUSIVE goes to the Bridge.

### Record: G0 PASS; G1 FAILED at B0W4 -> STOP (2026-11-29 ~16:30)
- **G0 (G0.out): PASS.**
  - Neon's delta(1/g_c) == the stored c formula c_of_n at n = 16, 24, 32 (to <= 2e-15 rel), which fixes the N-convention: Neon's Sigma = 4 B^-1 G is ours.
  - On the n = 12 torus, Lambda is uniform (4.9e-15) and equals the FFT-kernel Sigma~1(0)/4; c_A is uniform and == c_of_n(12); (1/2 T_sad - Y_A)/Sum d == -2 Sum B1^-1 G1, bitwise.
  - The plant fires at 2.2e5x.
- **G1 (G1_run1.out): B0W2 PASS (C[Tr M] = 2.712452948 against 2.712452946, e 8.7e-10); B0W4 FAIL** (14.403530811 against 14.548237455, e 9.9e-3).
  - My own flaw: the G1 plant check measured |plant - target|, so at B0W4 it inherited the 1% base error and "passed". That is meaningless. It must measure |plant - unplanted|.
- **Why B0W4 fired (descriptive; G1diag_*.out, G1_tail.out):**
  - **NOT pole numerics.** Production install at s_cut 3 gives 14.403530273, and the A4.3-fixed plain slices (fixed filter, refined residues) give 14.403530812. Both are the same as run 1.
  - **C-LINE TRUNCATION at s_max = 6.** The per-panel C[Tr M] at B0W4 is 2.195 / 5.476 / 4.118 / 2.614 for s in [0, 0.5] / [0.5, 1.5] / [1.5, 3] / [3, 6]. The panel [6, 9] adds +0.1446, giving 14.548174228 against the target 14.548237455 (4.3e-6), and the tail is still decaying slowly (about e^{-s} per unit s).
  - Tr M(1/2 + is) grows nearly as fast as pi/cosh^2 decays. The production 48 nodes (to s = 6) were built for g = log det, which grows slowly. So Fable's sum rule HOLDS (to the tail), and the 1% was the truncation.
- **CONSEQUENCE, before G4:** R2 = 1/2 C[g - Tr M] contains -Tr M, so as registered (48 / 96 nodes to s = 6) G4 would carry a percent-level truncation error at W = 4.
  - Every C-line object that contains Tr M (G1, R2), and Kdot (Term A, currently panels to 9), needs an extended line with a tail-convergence check.
  - Production C[g] (log det) is not affected by this: its integrand decays fast (EXP-081 impact rule).
- **The registered STOP stands.** It goes to the Bridge.

## A4d. Amendment 4d (2026-11-29 ~16:45 IST; Bridge GO; before any rerun). An extended C-line with a tail rule.
- **Record:** G1 run 1 at B0W4 = FAIL verbatim (C[Tr M] 14.403530811 vs 14.548237455). Cause: C-line truncation at s = 6 (the sum rule holds to the tail; G1_tail.out). The G1 run-1 plant result is MEANINGLESS: it measured |plant - target|, so it inherited the base error.
- **(1) Extended C-line** for every object that contains Tr M, and for the other C-line objects in G2 / G3:
  - Tr M_beta: G1 C[Tr M]; G4 R2 = 1/2 C[g - Tr M];
  - Kdot = 1/2 C[K(a) + K(-a)]: G2 A_trace and A_local; G3 A_trace;
  - Qdot = C[Delta^(a) o Delta^(-a)]: G2 Term B.
  - (G0 has no C-line object. The production C[g] is not used by any gate.)
  - Initial panels 0-0.5-1.5-3-6-9-12-16-20-24-28 at cpts 12 (120 nodes). Extend in steps of 4 in s if needed.
- **(2) Tail rule (per quantity):**
  - (a) Extend until the LAST panel's contribution is <= 1e-9 relative to the quantity's total (max-abs entry for matrices).
  - (b) Report a remainder bound beyond s_max from the decay ratio r = |last| / |previous panel|: bound = |last| r / (1 - r). It is an error bar ONLY, never added as a correction.
  - (c) The G4 PROCEED / PARK decision requires that bound on dk < 2e-4 relative (1% of the 2% band).
  - The per-quantity s_max and remainder are written in every result.
- **(3) G1 plant comparator fixed** to |plant - unplanted| / |unplanted|, with Tr M x (1 + 1e-5) on the total. PRE-RUN ratio (analytic, since it is a post-multiplication): 1e-5 against the 1e-8 tolerance, 1e3x. Threshold 1e-6 (10x margin).
- **(4) Order:** G1 rerun (W2, W4) -> G2 -> G3 -> G4 (node count from the extended line; re-probed, and the projected wall reported before launch). Any FAIL: STOP.
- **G4 processes:** start with 2 (A3). Go to 3 only if the 1-minute load stays < 8 for 10 minutes, and tell the Bridge when it happens. 4 needs the Bridge's word. 25% check-in.

### Record: G1 run 2 (A4d extended C-line; G1_run2_A4d.out): B0W2 PASS, B0W4 FAIL (e 4.3e-6) -> STOP
- **B0W2:** 2.712452948 vs 2.712452946 (8.7e-10). Tail: s_max 28, last panel 1.5e-61, remainder 3e-72. Plant (fixed comparator) 1.0e-5.
- **B0W4:** 14.548174808 vs 14.548237455 (e 4.3e-6, against tol 1e-8). Tail: s_max 28, last panel 7.9e-49, remainder 1e-59. Plant 1.0e-5.
- **CORRECTION of my earlier tail statement.** The tail does NOT decay like e^{-s}. Only the [6, 9] panel was large (+0.1446); beyond s = 9 adds 5.8e-7, and the integrand then converges fast (last panel 1e-49). The 1% of run 1 was the [6, 9] piece. The residual 4.3e-6 is NOT truncation; the target is itself converged to about 5e-9 (gate (a) panels).
- Diagnostics running on the extended line at B0W4: (b) the exact install at s_cut inf; (c) the A4.3-fixed filter with refined residues (G1diag_*_ext). Suspect: the [6, 9] region of inner(1, 1/2 + is) depends on the fragile high-s pole tails, which arm (c) of the first diagnostic tested only to s = 6.
- **G4 prep (not run):**
  - runner capped at 2 workers (Bridge core reserve);
  - jobs on the A4d line (120 nodes per arm, 240 for the doubling arm);
  - READ applies the A4d tail rule and the < 2e-4 decision bound.
  - Measured probes: an R2 node at L64/R12 takes 143.2 s, and at L128/R8 100.6 s (W4).
- **G1 B0W4 4.3e-6, diagnosed (descriptive; G1diag_*_ext.out, G1_npt_check.out, g_npt_check.out):**
  - NOT poles or s_cut. Arm (b), the exact install at s_cut inf, gives 14.548174815; arm (c), fixed filter and refined residues, gives 14.548174809. Both match run 2.
  - The cause is **sigma3d.inner's fixed npt = 40 alpha-quadrature at large s.** The straight-segment Gauss rule from 0 to beta = 1/2 + is loses accuracy as s grows. Tr M relative change, npt 40 -> 80:
    - B0W2: 1.3e-12 / 1.6e-3 / 4.7e-3 / 5.7e-2 at s = 1 / 4 / 6.5 / 8;
    - B0W4: 3.7e-13 / 3.0e-3 / 1.1e-4 / 3.6e-6 at s = 1 / 4 / 6.5 / 8;
    - still not converged at npt 160.
  - At W2 it is harmless (Tr M about 4e4, killed by the weight). At W4, Tr M reaches 1e15-1e18 at s = 6.5-8, so the large [6, 9] panel carries the error. That fits the 6.3e-5 absolute gap.
  - **Fable's sum rule therefore holds** up to this quadrature error. That is partially verified, because the npt-converged C[Tr M] at W4 was not obtained.
- **Consequence for G4:** R2 = 1/2 C[g - Tr M] needs exactly the large-s Tr M, so it is NOT reliable at W >= 4 with the current inner(). Proposal (A4e): use the sum rule to write **R2 = Term B + 1/2 C[g]** (Neon's original form).
  - Term B = Tr(B1^-1 Qdot) is a C-line of exact Woodbury Delta products, with no inner() (gate (a): converged by s about 9).
  - C[g] is a log det, slowly growing and suppressed by the weight at large s.
- **Production finding (flag):** production g also carries the npt-40 error. At B0W4: g relative error 1.9e-5 / 6.6e-3 / 1.8e-2 at s = 2 / 3.95 / 5.97, weighted |dg| pi/cosh^2 = 5.9e-8 / 6.4e-10 / 4e-15. That is below the production per-node impact tolerance (1e-7), but NOT included in the stated numerical sigma of the production R values. A production npt sweep on stored nodes is owed (not run).

## A4e. Amendment 4e (2026-11-29 ~17:05 IST; Bridge GO with condition; before the inner() fix runs)
- **Record (verbatim): G1 run 2 at B0W4 = FAIL** (14.548174808 vs 14.548237455, e 4.3e-6 vs tol 1e-8). Cause: inner()'s fixed npt = 40 straight-segment alpha rule at large s. Fable's sum rule: PARTIALLY VERIFIED (B0W2 8.7e-10; W4 limited by inner's quadrature).
- **The inner() fix (a new function; production sigma3d.inner is NOT edited, for reproducibility):** inner_path, a copy of Strip3D.inner with ONLY the main alpha-integral path changed.
  - Path 0 -> 1/4 -> 1/4 + i s -> beta for the first piece, and beta -> 3/4 + i s -> 3/4 -> 1 for the second. The verticals at Re a = 1/4 and 3/4 are 1/4 from every pole line: Re a = 0 and 1 for the first factor, Re a = 1/2 for the second factor's anchored poles at beta -+ i s_j.
  - No pole lies between the old and new paths, so the integral is unchanged in exact arithmetic (argued from the pole locations; checked at s = 1 against the original, where both converge).
  - Gauss sub-panels of length h on each leg, cpts per panel; the anchored pole tails are verbatim.
- **Convergence table (before use), at the B0W4 nodes in [6, 9] and at s = 1, 4:** Tr M for (h, cpts) = (0.5, 10), (0.25, 10), (0.125, 10), (0.125, 16), until the change is <= 1e-9 rel. At s = 1 it must agree with the original inner to <= 1e-11.
- **Which panels need the high setting:** the straight segment's error at B0W4 is <= 4e-13 at s = 1 and >= 1e-4 at s >= 4 (G1_npt_check.out). So inner_path is used at every node with s >= 1.5, and the original inner (npt 40) below. Reason: at s < 1.5 the nearest-pole distance s_j/(2s) >= 0.14 keeps the straight segment converged.
- **G1 run 3 (B0W4; B0W2 repeated for control):** C[Tr M] with inner_path at s >= 1.5, on the A4d extended line, against the same tol 1e-8. Plant: Tr M x (1 + 1e-5), comparator |plant - unplanted|, pre-run ratio 1e3 (analytic; A4d). PASS = the gate for using the sum rule. FAIL = STOP (the sum rule itself in question).
- **If PASS, G4 uses R2 = Term B + 1/2 C[g],** and also computes 1/2 C[g - Tr M] with inner_path at the n = 12 torus and at B0W4, as a two-implementation check. They must agree to the stated quadrature error (the convergence table's last change, times 10), or STOP.
- **Order:** this commit -> the inner_path code -> the convergence table -> G1 run 3 -> G2 -> G3 -> G4 (2 workers while the reserve holds).
- **Production caveat** recorded in report.md (production record). Public texts carry no g-based sigma, so no notice line. The production npt sweep runs after G4, before any new public number.

### Record: G1 run 3 (A4e; converged inner_path) at B0W4 = FAIL -> STOP (2026-11-29 ~17:40)
- **Result:** C[Tr M] = 14.548157508 vs target 14.548237455 (e 5.5e-6, against tol 1e-8). Plant (|plant - unplanted|) 1.0e-5: PASS. Tail: last panel 4.7e-49, remainder 6e-60.
- **Per panel:** 2.194671 / 5.476419 / 4.118193 / 2.614245 / 0.1446291 / 5.8e-7 / 3.8e-15 / ...
  - Against run 2 (straight segment), the converged path moved [1.5, 3] +3.7e-5, [3, 6] -4.0e-5 and [6, 9] -1.6e-5. The gap did not close (4.3e-6 -> 5.5e-6).
- **Ruled out:** quadrature (the converged path; convergence table <= 1e-9); truncation (tail 1e-49); pole residues and s_cut (G1 diag arms a, b, c); the target (Qdot is an exact-G line integral; t0 - T0'_line == 2 Tr(B1^-1 Qdot) to 5.2e-9, so t0^inter is consistent).
- **Status (as registered): Fable's sum rule C[Tr M_beta] = -t0^inter is IN QUESTION at W = 4.** It holds to 8.7e-10 at W = 2. Per the Bridge, STOP and report. G4 is NOT launched. The R2 = Term B + 1/2 C[g] route rests on this rule and is suspended.
- **The one untested inner() component that could carry a W-dependent difference (not run):** the "anchored second-factor tails". inner() adds 4 f (Rp o G^(beta - is_j) - Rm o G^(beta + is_j)), and its comment says "first-factor + anchored second-factor tails (equal): 2 x 2". If the second-factor tail set equals the first-factor set only under a symmetry that holds at W = 2 but not exactly at W = 4, then inner()'s B^(beta) is off at W = 4. That would bear on production g as well.

## A4f. Amendment 4f (2026-11-29 ~17:55 IST; Bridge GO; before running): the tail-shortcut test, and the residual-pole confound
- **Record (verbatim): G1 run 3 = FAIL** (14.548157508 vs 14.548237455, e 5.5e-6). Sum rule: holds at W2 (8.7e-10), fails at W4 (5.5e-6), with quadrature, truncation, residues/s_cut (under the OLD inner) and the target ruled out. The R2 = Term B + 1/2 C[g] route is SUSPENDED.
- **(a) The anchored second-factor tail kernel (derivation).**
  - Poisson (EXP-079 engine): (1/n) Sum_{k=0}^{n-1} f(k/n) = Int_0^1 f + Sum_{Im a_p < 0} (-2 pi i) Res[f/(e^{2 pi i n a} - 1)] + Sum_{Im a_p > 0} (2 pi i) Res[f/(e^{-2 pi i n a} - 1)].
  - For f(a) = 2 G^(a) o G^(beta - a) with beta = q/n (ANCHORED), the first-factor poles are a = +- i s_j, with residues R_j^+-. Together they give 2 pi i x 2 [R^+ o G^(beta - is) - R^- o G^(beta + is)] / (e^{2 pi n s} - 1).
  - The second-factor poles are a = beta -+ i s_j, where G^(beta - a) has residue -R_j^+- in a. The kernel is e^{2 pi i n (q/n - is)} = e^{2 pi n s}, using e^{2 pi i q} = 1, so it equals 1/(e^{2 pi n s} - 1) again. They give 2 pi i x 2 [G^(beta - is) o R^+ - G^(beta + is) o R^-] / (e^{2 pi n s} - 1).
  - Because the Hadamard product o is commutative, the two sums are IDENTICAL for any geometry. So inner()'s "2 x 2" is exact by construction, under anchoring.
- **(c) The symmetry.** It is NOT a geometric mirror. It is the relabelling a -> beta - a (k -> q - k), under which F(beta - a) = F(a), together with the commutativity of o.
- **Predictions (written now):**
  - (b) The explicit second-factor tails == the 2 x 2 shortcut to rounding (<= 1e-13 rel) at BOTH W2 and W4, at s = 2, 4, 6.5, 8. So the shortcut is NOT the culprit.
  - (c) F(beta - a) == F(a) to rounding at W2 and W4 (a test that is nearly a tautology, recorded as such).
- **(d) Plant:** one second-factor residue x (1 + 1e-6). The comparison must see it (> 1e3 x the observed rounding).
- **A4f.2 (the residual confound, added):** G1 run 3 used plain slices with the ORIGINAL pole list. At B0W4 that list misses one pole in sector 6 and carries inaccurate large-s residues (A4.3).
  - The earlier "residues/s_cut ruled out" arms (G1diag a, b, c) ran with the OLD straight-segment inner, whose own error (about 6e-5 abs) masks a 1e-5 effect.
  - So: G1 run 4 at B0W4 = inner_path (as in run 3) WITH the A4.3-fixed pole list (relaxed filter) and refined residues (r = 1e-3, M = 64). Tol 1e-8. Plant as in run 3.
  - Prediction (a guess): if the missing pole or the residues carry the 5.5e-6, run 4 PASSES. Otherwise the sum rule itself is in question.
- **(4) For the non-author read:** Fable's sum-rule derivation and the Term A/B rewrite are NOT in the repo as derivations. They reached Cuspis as Bridge relays, and the repo records only the formulas, in notes/EXP-102_registration.md A1.2 (8cf5f43) and A2.3 (792e389). The source text sits in the Bridge's Fable / Neon threads.

### Record: G1 run 4 (A4f.2) at B0W4 = FAIL -> STOP (2026-11-29 ~18:35)
- **Result:** C[Tr M] = 14.548157508504 against the target 14.548237455 (e 5.5e-6, tol 1e-8). The plant passes; the tail is converged (4.7e-49).
- Identical to run 3 within 9e-10. So the A4.3-fixed pole list (sector 6 restored) and the refined residues do NOT move C[Tr M]: the per-sector pole errors cancel in this sum.
- **Every numerical confound is now ruled out:** quadrature (converged path), truncation (tail), the pole list and residues (run 4), s_cut (arms a, b), the 2 x 2 tail shortcut (A4f, exact by derivation), and the target (exact-G line, consistent with t0 to 5e-9).
- **Status:** Fable's sum rule FAILS at W = 4 by 5.5e-6 (8.0e-5 absolute) and holds at W = 2 (8.7e-10). It is a statement about continuations, so the open question is now which continuation step breaks at W4.
- **The Bridge's named hypothesis (continuation of f = Tr M_beta through C):**
  - (i) Growth: from the run-3/4 panels, the weighted Tr M at W4 is 0.1446 on [6, 9], 5.8e-7 on [9, 12], 3.8e-15 on [12, 16]. The product decays fast past s about 9, so (i) holds (descriptive).
  - (ii) Boundary poles: Tr M_beta inherits poles on Re beta = 0 and 1 at beta = i(s_j +- s_k) (from G^(beta -+ i s_j) in inner's tails). At W4 the high-s poles (s about 3-4, residues about e^{2 pi s}) put i(s_j + s_k) near s about 6-8, inside the [6, 9] panel. W2's poles (all s <= 1.33) give only small residues.
  - **Prediction (written before any test):** the boundary-pole correction Sum_poles 2 pi i Res_beta[Tr M] x the n = 1 kernel is about +8.0e-5 at B0W4 (closing the gap to <= 1e-8) and < 1e-9 at B0W2.
- Not run: it needs the beta-residues of Tr M_beta at the boundary poles, which means evaluating inner near Re beta = 0. That waits for the Bridge's word and a registration.

## A4g. Amendment 4g (2026-11-29 ~19:00 IST; Bridge GO for the boundary-pole test, "registered first"): the derivation answers it before any lattice compute
- **Ordering, disclosed.** The Bridge's item 1 (derive the correction, with its sign, and say why the poles are inside the Abel-Plana contour) came first. Deriving it gave ZERO, so I ran a toy check of that derivation (scripts/exp102_a4g_toy.py; A4g_toy.out = run 1, A4g_toy_run2.out = run 2 with the added controls) BEFORE this text was committed. No lattice value was computed. A wall-time-only probe for the FAIL-branch cost (A4g_probe.out; no values) was started after the toy.
- **A4g.1 The derivation (item 1).**
  - The C-line value is d/dn at n = 1 of the midpoint Abel-Plana AP_n[f_n], whose contour encloses only the region 1/(2n) <= Re beta <= 1 - 1/(2n). For every n >= 1 that region excludes Re beta = 0 and 1. **So poles at beta = i(s_j +- s_k) and 1 + i(...) are NOT inside the contour**, and in this representation their correction term is identically 0.
  - The n-dependence of f_n = Tr M_n(beta) (from inner(n, beta)) cannot bring them back. AP_1[g] = 0 for ANY g (empty interval; the four tail terms cancel at eps = 1/2), so d/dn AP_n[f_n] at n = 1 = C[f_1] whatever f_n does in n.
  - In the full-period Poisson form (EXP-079 engine) the boundary poles DO appear, with kernel 2 pi i Res / (e^{2 pi n sigma} - 1). That form and AP_n are two continuations of the same integers, both of bounded type along n = 1 + i tau (the kernels are bounded there). By Carlson they are the same function, so the boundary poles are already inside C[f]. They are not a correction to it.
  - **Stronger, found by the toy (item B below):** the n = 1 derivative is LOCAL to Re beta = 1/2. AP_n[f] is non-analytic in n only where a pole crosses the region edge, at n = 1/(2 Re beta_p) > 1, so near n = 1 it is the admissible continuation for a pole ANYWHERE off the line. Only a pole ON Re beta = 1/2 (the A4.2 plant) or a non-admissible continuation can make C[f] wrong.
- **A4g.2 The toy** (f_c(beta) = 1/(e^{2 pi i beta} - c); exact S(n) = n c^{n-1}/(1 - c^n) - 1/(1 - c), continued through c^n = e^{n log c}; mpmath, 40 digits):
  - (A) Boundary poles at beta = i sigma, sigma = 0.3 ... 7, with |Res_beta| up to 2.0e18: C-line == dS/dn(1) to 1.6e-47 ... 1.3e-19 (the last is mp.diff's step error). The 4-term AP == the honest sums at n = 2 ... 5 to <= 2e-27.
  - (B) As first written, "must-fail: interior poles at Re beta = 0.3, 0.1": it did NOT fire (|diff| 0.0). **That check could not fail** (see the locality point). It is recorded verbatim (run 1) and replaced by (C).
  - (C) The control that can fire: the same integer values, continued non-admissibly (c^n -> c^n e^{2 pi i k n}, type 2 pi k >= pi; the integers agree to 1e-45). C-line misses it by 6.31 / 6.28 / 12.6. FIRES.
    - Noted: that miss is purely imaginary, so a real-part reading would not see this toy's version of it. That is descriptive only; G1's gap is real.
  - (D) Comparator plant: C-line x (1 + 1e-10) is seen at 4.3e-9 (expected 4.3e-9). FIRES.
- **A4g.3 Reading against the Bridge's rule (item 2).** The correctly derived correction is 0 at B0W4 and at B0W2. Against the registered prediction (+8.0e-5 at W4) that is a miss, so **A4g = FAIL by derivation: hypothesis (ii) is excluded.**
  - My prediction in the run-4 record was written before this derivation. It assumed that the poles sit inside the contour, and they do not.
  - Grade: the zero is DERIVED, and verified on the toy (residues to 2e18). Applied to Tr M it is PARTIALLY VERIFIED: it rests on F(n, beta) = Tr M from inner(n, beta) being analytic in a neighbourhood of Re beta = 1/2 and of bounded type in n. That is argued from the pole locations (the straight-segment inner is singular only at Re beta in Z) and from the bounded kernels 1/(e^{2 pi n s_j} - 1) along n = 1 + i tau.
- **A4g.4 Items 3-5 NOT run, with the reason.** There is no formula in which the boundary residues enter, so a residue-radius table, a drop-the-pole plant and the pole list would measure inputs to a term that is 0. The pole list (item 5) can still run as a description if the Bridge wants it (about 1-2 h code, minutes of compute).
- **A4g.5 What the derivation leaves (logical; not tested).** The C-line C[Tr M] is the n = 1 derivative of the admissible continuation of Sum_{q=1}^{n-1} Tr M_n(q/n). So a 5.5e-6 failure of C[Tr M] = -t0^inter at W4 means one of:
  - (a) the INTEGER-n identity behind the sum rule fails at W4;
  - (b) the target's continuation (t0 by inner_beta0, or T0', whose relation t0 = T0' + 2 Tr(B1^-1 Qdot) holds to 5.2e-9) is a different, non-admissible continuation of the same integers. Toy (C) shows a mismatch of that kind is invisible at integers and order 1 at n = 1;
  - (c) a W-dependent error in an object not yet re-checked.
  - Descriptive, from the G1 run-4 log: on the C-line at B0W4, Tr M grows from 1.3e3 (s = 1.3) through 5.4e9 (s = 3.9) to a plateau of 1.0555e18 by s about 10. The integrand stays decaying only because of the 4 pi e^{-2 pi s} weight. At the convergence table's relative precision (<= 1e-9) the node error is <= 1e-12 absolute after weighting, so this does not explain 8e-5 (argued).
  - **Cheapest discriminator for (a), proposed and NOT registered:** the integer-n statement of Fable's sum rule at n = 2, 3 at B0W2 and B0W4. It needs Fable's exact integer-n form, which is not in the repo (A4f (4)).
- **FAIL branch (the Bridge's ruling):** the cost of G4 with 1/2 C[g - Tr M] directly goes to the Bridge, from the measured probe (A4g_probe.out).

### Record: A4g closed by the Bridge (2026-11-29 ~19:20 IST)
- The Bridge stopped A4g and withdrew the boundary-pole hypothesis. It checked Neon's refutation at source: for f(b) = sin^2(pi b)/(sin^2(pi b) + sinh^2(pi s0)), which has poles exactly at b = +- i s0, dS/dn(1) = 2 pi s0/sinh(2 pi s0) = C[f] to 30 digits at s0 = 0.7 and 1.7. A non-zero boundary term would double count. This agrees with A4g.1-2 (independent toy, 0fdcb48).
- My +8.0e-5 prediction is withdrawn, and the reason is recorded: it assumed the poles sit inside the contour, and they do not.
- The cost probe for the FAIL branch (A4g_probe.out) was stopped by verified PID after its first line, because that branch no longer applies.
  - Wall times only: original inner 30.4 s, inner_path h 0.125 101.4 s, M + logdet 0.2 s, at L 64 R 8 W 4, s = 2.3.
  - The probe also printed numpy slogdet warnings (divide by zero, overflow) at that node. That is noted for G4 (log det(1 + M) at huge Tr M) and is not looked into here.

## A4h. Amendment 4h (2026-11-29 ~19:30 IST; Bridge/Neon; registered before any A4h code runs)
- **A4h.0 Neon's sum-rule algebra, checked by me (item 2).** Write G^(a) = G0 + Delta^(a) (Delta^(0) = 0, period 1) and D_n = Sum_{k=1}^{n-1} Delta^(k/n). At integer n:
  - Sum_{q=0}^{n-1} B_n^(q/n) = (2/n) (Sum_k G^(k/n)) o (Sum_m G^(m/n)), so Sum_q (B_n^(q/n) - B1) = 4 G0 o D_n + (2/n) D_n o D_n.
  - B_n^(0) - B1 = (2/n) [2 G0 o D_n + Sum_k Delta^(k/n) o Delta^(-k/n)].
  - D_n = O(n - 1), so d/dn at n = 1 of the q >= 1 part is C[dB] = 4 G0 o Ddot - (4 G0 o Ddot + 2 Qdot) = -2 Qdot.
  - So t0 = T0' + 2 Tr(B1^-1 Qdot) with T0' = 4 Tr(B1^-1 G0 o Ddot), as gate (a) has it, and the sum rule follows.
  - **It holds at the MATRIX level, C[dB_k] = -2 Qdot_k elementwise, for every sector k, before any B1^-1 weight.** Graded DERIVED (algebra checked line by line), for the admissible continuations (A4g.1).
  - So the 5.5e-6 gap is numerics or a construction error, as Neon says.
- **A4h(a) Float64 cancellation in the [6, 9] panel (B0W4).**
  - Method: an independent EXACT reformulation of inner_path's Tr M, low rank. G_p = G0_p - U_p K_p U_p^T with U_p = A_p (160 x 8). Then Tr(B1_k^-1 (X o Y)) reduces to 8 x 8 contractions:
    - linear: -sum(K o Lam_p), with Lam_p = Sum_q U_p^T (Ainv_{p+q}^T o G0_q) U_p;
    - quadratic: vec(K_p)^T Ttil_pq vec(K_q), with Ttil[(ab),(cd)] = Sum_ij U_p[i,a] U_q[i,c] Ainv_{p+q}[j,i] U_p[j,b] U_q[j,d];
    - tails the same, with RK for K;
    - the G0 o G0 part cancels B1 analytically.
  - Same path as G1 run 4 (inner_path legs, h 0.125, cpts 10) and the same relaxed pole set.
  - Two implementations of the arithmetic: float64 numpy, and python-flint acb at 200 bits. In the HP one, K_p(a) is computed in HP from the float64 M_p, the pole locations are refined in HP (findroot on det), and the residues come from an HP contour (r 1e-3, M 64).
  - The float64 inputs (G0, U, M, Ainv = inv(B1) in float64) are taken as exact data. The target side uses the same float64 Ainv. Qdot uses no pole tails, so its side is not recomputed.
  - **Control 1 (the reformulation), first:** float64 low-rank Tr M == the run-4 per-node Tr M to <= 1e-8 rel at the 12 [6, 9] nodes. Else STOP: the reformulation is wrong, and nothing else is read.
  - **Control 2 (HP noise):** one node at 200 vs 256 bits; |diff| is the HP noise.
  - **Must-fail plant:** the residue with the largest |tail contribution| to the panel (placed by impact) x (1 + 1e-6), in HP. The predicted shift is 1e-6 x that contribution, computed first and recorded with its ratio to the HP noise (A4c). It must be seen to within 10% and exceed 1e3 x the HP noise.
  - **Reading:** C[Tr M] with the HP [6, 9] panel in place of the float64 one, against the target 14.54823745457646.
  - **Predictions (written now):**
    - Bridge/Neon: under cancellation the gap falls to <= 1e-8 rel.
    - Mine: it stays at 5.5e-6. HP and float64 agree on the panel to <= 1e-9 rel (|change| << 8e-5 abs). Reason: the inner_path convergence table varied the path and the panel count, which changes the rounding pattern completely, and Tr M moved by <= 2.5e-9 rel. Float64 cancellation large enough to give 8e-5 would need about 1e-4 rel noise at s about 6-7.
  - Also reported: the float64 cancellation ratio per node, max|term|/|Tr M| and Sum|term|/|Tr M|, over the path points and tail terms.
  - Probe first: one node's HP wall time. Over 3 h for the panel goes back to the Bridge.
- **A4h(b) Symmetry and periodicity.**
  - (b1) Reflection: |Tr M(1/2 - is) - Tr M(1/2 + is)| / |Tr M|.
  - (b2) Reality: |Im Tr M(1/2 + is)| / |Tr M|.
  - Both at s = 2, 4, 7, at B0W4 and B0W2, with inner_path (h 0.125) and the run-4 pole set. Prediction: both <= 1e-9 (the convergence floor). A larger value is a construction defect: STOP, and it is production-relevant.
  - (b3) Periodicity B^(beta + 1) vs B^(beta): **NOT run, with the reason.** The production construction (inner, inner_path) is defined only on 0 < Re beta < 1; its path runs from 0 to beta and from beta to 1. At beta + 1 the formula's path encloses the first-factor poles at a = 1 + i s_j, so a literal B^(beta + 1) differs from B^(beta) by those residues even if the construction is right. A non-zero value would not detect a bug. The honest test of the construction is (c).
- **A4h(c) (added; minutes) The construction at integer n, against honest Hadamard sums:**
  - inner(n, q/n) == (1/n) Sum_{k=0}^{n-1} 2 G^(k/n) o G^((q - k)/n) (conv over y-sectors, / Ny), at n = 2 (q = 1) and n = 3 (q = 1, 2), every sector k, at B0W4 and B0W2. The production straight-segment inner (npt 40, real beta) is used, and also inner_path at n = 2.
  - Prediction: <= 1e-10 rel (max entry / max |B|).
  - Must-fail: the same comparison with ONE sector's pole list missing its largest-s pole. It must move the n = 2 comparison by > 1e3 x the unplanted error.
  - A FAIL here is a construction bug: STOP, production-relevant.
- **Proposed, not registered: A4h(d), the matrix-level sum rule.** E_k = C[dB_k] + 2 Qdot_k at B0W4. Reported as ||E|| / ||Qdot|| per sector, and as Tr(Ainv E), the gap.
  - If ||E|| is at rounding while Tr(Ainv E) = 8e-5, the inverse B1^-1 amplifies (numerics).
  - If ||E|| / ||Qdot|| is about 5e-6, the matrices themselves disagree, and E's sector and entry pattern localises the error.
  - Cost: one C-line pass storing the weighted dB sum, about 1 h single process.
- **Order (1 process under the reserve):** (b) and (c) first (minutes), then (a): the reformulation control, then the HP probe, then the panel.
- **A4h(c) plant amended before any (c) code runs:** "drop the largest-s pole" was a FIXED placement, and at n = 2 that pole has the SMALLEST impact (f_j R_j ~ e^{-2 pi s_j}), which is the same mistake as the four earlier plant misfires. Replaced by placement by impact: drop, in one sector, the pole with the largest |f_j(n = 2)| x max|Rfull_j|. Its predicted impact and its ratio to the unplanted error are printed before the comparison.

### Record: A4h (b) + (c) (A4h_bc.out/.json; 2026-11-29 ~19:55). (b1) FAILED at B0W4 s = 7 -> the registered STOP; reported
- **(b1) reflection** |Tr M(1/2 - is) - Tr M(1/2 + is)|/|Tr M| (tolerance 1e-9):
  - B0W4: 4.4e-13 (s = 2), 7.7e-10 (s = 4), **6.1e-9 (s = 7): FAIL** against 1e-9;
  - B0W2: 1.4e-15 / 4.5e-15 / 3.1e-15.
- **(b2) reality:** <= 1.2e-17 everywhere. PASS.
- **(c) integer n:** inner(n, q/n) == the honest Hadamard sums at n = 2 (q 1) and n = 3 (q 1, 2), every sector, at B0W4 and B0W2. Both inner npt 40 and inner_path give <= 2.2e-15. PASS. The by-impact plant (sector 0, pole s 0.43 / 0.41 dropped) fires at 1.4e-3 / 2.2e-3, against an unplanted 2e-15.
- **Why (b1) fired (descriptive; not yet decided):** at W4 the asymmetry grows with s, about 10x per unit of s between 2 and 4 and slower after. At W2 it sits at rounding. That is the signature of float64 error growing with the W4 magnitudes (Tr M about 5.5e16 at s = 7), and also of a W4-only construction asymmetry.
  - Size: 6e-9 rel at s = 7 is about 1e4 below the about 1e-4 rel per node that the 8e-5 gap would need at s about 6-7 (argued), so it cannot by itself carry the gap.
  - The integer-n construction (c) is exact at W4.
  - The A4h(a) HP code decides between float64 noise and a construction defect. It is the GO'd (a) test, extended to beta = 1/2 - 7i as a DIAGNOSTIC of this fire.
- **A4h(b) record additions (Bridge ruling, 2026-11-29 ~20:05):** the (b1) FAIL stands verbatim, cause UNDECIDED until the HP evaluation at beta = 1/2 -+ 7i, which is part of (a). The outcome is binary: HP symmetric means float64 noise; HP asymmetric means construction. The size argument (about 1e4 too small to carry the gap) is graded argued. (b3) skipped, reason accepted.
- **A4h(a) control 1 (A4h_a_ctrl.out): PASS.** The float64 low-rank Tr M equals the run-4 per-node Tr M to 3.4e-10 ... 2.9e-9 rel at all 12 [6, 9] nodes. The low-rank value is SYSTEMATICALLY below run 4 by that amount, and the gap grows with s (descriptive).
  - Cancellation in this exact form is small: max|term|/|Tr M| = 0.9-1.8e-2, Sum|term|/|Tr M| = 1.0-3.1.
  - The float64 bound (eps x Sum|term| x w), summed over the panel, is 4.4e-17 abs, against the 8.0e-5 gap.
  - The plant (by impact) is class 1, pole s 0.558, RK+. Its panel tail contribution is 9.25e-9, so the predicted panel shift is 9.3e-15. The tails are a small part of this panel.

## A4h(d) (registered 2026-11-29 ~20:10, before (a)'s HP value or any (d) value; Bridge GO): the matrix-level sum rule at B0W4, plus the target's own convergence
- **Found while registering (descriptive; scripts/exp102a_gate.py read at source):** the target 2 Tr(B1^-1 Qdot) = -14.54823745457646 (Q_B0W4.json) was built on the OLD line, panels 0-0.5-1.5-3-6 at cpts 12 (48 nodes). There is NO tail beyond s = 6 and no cpts doubling at W4; a cpts-16 file exists for B0W2 only.
  - Gate (a) checked only the COMBINATION t0 - T0'_line - 2 Tr(B1^-1 Qdot), on those same 48 nodes, to 5.2e-9. Its two line pieces can carry truncation and quadrature errors that cancel in the combination: the q = 0 integrand 2(G^a o G^-a - G0 o G0) is bounded while its pieces need not be.
  - So "the target is ruled out" (the A4e/A4f records) was checked through a combination only. It is PARTIALLY VERIFIED, not verified.
- **(d0) The target's convergence (minutes; exact Woodbury Delta via the same installed S as exp102a_gate.py; no inner):**
  - Tr(B1^-1 Qdot) and T0'_line:
    - (i) on the 48-node line, which must reproduce the stored -14.54823745457646 to <= 1e-12 (the control);
    - (ii) on the A4d extended line (SEG_EXT, tail rule <= 1e-9) at cpts 12;
    - (iii) the same at cpts 24.
  - Reported: each against (i), and the per-panel parts of 2 Tr(B1^-1 Qdot).
  - **Predictions:**
    - (d0-A) target under-resolution: (ii)/(iii) move 2 Tr(B1^-1 Qdot) by about 8.0e-5 toward -14.5481575 (|rhs| DOWN), and the G1 gap closes to <= 1e-8 against the new target;
    - (d0-B) the target is converged: (ii) and (iii) agree with (i) to <= 1e-9 rel.
    - My guess: (d0-A), at 50/50. Reason: at W4 the integrand Delta^(1/2+is) o Delta^(1/2-is) peaks near the high-s poles (s_j up to 3.95), and the line is cut at 6, where C[Tr M] still has 0.14 in [6, 9].
- **(d) The matrix identity.** E_k = C[dB_k] + 2 Qdot_k, per sector k:
  - C[dB] on the G1 run-4 line (120 nodes; original inner for s < 1.5, inner_path h 0.125 for s <= 12, h 0.5 beyond; run-4 pole set), accumulating the weighted dB matrices;
  - Qdot on the SAME 120 nodes, plus its cpts-24 version;
  - reported: ||E_k||_max / ||Qdot_k||_max per sector, Tr(Ainv_k E_k) per sector, and the total.
  - **Predictions:** (i) amplification: ||E|| at rounding (<= 1e-12 rel) with Tr(Ainv E) about 8e-5; (ii) matrix disagreement: ||E||/||Qdot|| about 5e-6, and its pattern by sector and entry points to the source.
  - **Plant:** dB of the sector with the largest |Tr(Ainv_k C[dB_k])| (by impact) x (1 + 1e-6). E must change in THAT sector only, by 1e-6 ||C[dB_k]|| (within 10%), and be bitwise unchanged elsewhere.
  - One process. About 30 min for the 120 inner calls (run-4 per-node times), plus minutes for Qdot.
- **Order:** (a) PROBE -> B1HP -> PANEL; then (d0), then (d), whatever (a) shows. Reports: after (a) plus the HP reflection, then after (d).

### Record: A4h(a) and the HP reflection (2026-11-29 ~20:45). The gap STAYS; float64 cancellation is ruled out; the (b1) fire is input conditioning, not construction
- **Control 2 (HP noise; A4h_a_probe.out):** HP200 vs HP256 at s 7.69 differ by 6.3e-52 rel, and the arb radius is <= 1e-25. HP vs float64 run 4 there: 3.0e-8 rel.
- **The panel (A4h_a_panel.out):** HP [6, 9] = 0.14462907164292724 (radius 1.4e-44), float64 0.14462907240934889, so HP - float64 = -7.7e-10.
  - Per node, float64 is HIGH by 2.6e-9 (s 6.0) rising to 5.9e-8 (s 9.0), with the same sign at every node.
  - **C[Tr M] with the HP panel = 14.548157507738, against the target 14.548237454576: e 5.495e-6. The gap stays (my prediction); the cancellation prediction (gap <= 1e-8) FAILS.**
- **Plant:** HP planted - unplanted +9.255e-15 against the predicted +9.255e-15. PASS; the ratio to the HP noise is > 1e30.
- **Cancellation ratios (control 1):** Sum|term|/|Tr M| <= 3.1. The float64 summation bound is 4.4e-17 abs on the panel. Neon's picture, residues of 1e10-1e11 cancelling against the path, does not occur in the exact reformulation.
- **HP reflection at s = 7 (A4h_b1hp.out):** HP raw = 5.5483696376985e16 (+7i) vs 5.5483696916717e16 (-7i), so 9.7e-9, radius <= 4e-27. By the registered binary rule that reads "construction".
  - **That rule was incomplete:** it left out a third cause, the asymmetry of the float64 INPUTS.
  - **Diagnostic (A4h_b1sym.out):** |G0 - G0^T| <= 1.7e-16, |M - M^T| <= 1.1e-16, |Ainv - Ainv^T|/max <= 2.3e-16. With the inputs symmetrised exactly, the HP reflection = 2.1e-53.
  - So the construction is exactly reflection-symmetric. The 6-10e-9 asymmetry is input rounding (about 2e-16) amplified by about 4e7: the conditioning of Tr M at s = 7, W4. **Cause of the (b1) fire: numerics (input conditioning).** Graded verified, by the symmetrised control.
  - That conditioning moves the panel by <= 1e-9 abs (above), so it cannot carry 8e-5.
- **Status:** the [6, 9] panel is exact to 1e-9; the gap is not float64. Next: (d0), then (d).
- **Bridge note (2026-11-29 ~20:55):** the binary reflection rule, as the Bridge wrote it, was incomplete; input asymmetry was a third cause. The symmetrised-input control settles the (b1) fire as conditioning (VERIFIED). (d0) runs to the end as registered, with no reading of its first line; then (d); both are reported together.

### Record: A4h(d0) + (d) (2026-11-29 ~21:40; A4h_d0.out, A4h_d.out, A4h_d_sym.out)
- **(d0) the target's convergence:**
  - (i) the 48-node control reproduces the stored rhs exactly (rel 0). PASS.
  - (ii) the extended line at cpts 12 moves rhs by -6.9e-8. The tail beyond 6 is only [6, 9] = -6.9e-8; the rest is <= 4e-16.
  - (iii) cpts 24 moves rhs by -1.53e-6 against (i), from the [1.5, 3] and [3, 6] panels.
  - **Both predictions FAIL:** (d0-A) the target moves about 8e-5 toward closing: it moves 1.5e-6, AWAY (G1 e 5.50e-6 -> 5.60e-6). (d0-B) converged to <= 1e-9 rel: the cpts drift is 1.0e-7 rel.
  - In every line, T0'_line and rhs move by exactly opposite amounts (+-1.530e-6), so t0 - T0'_line - rhs = +1.118e-5 is line-independent. That number is recorded and NOT read (Bridge ruling).
- **(d) run 1, verbatim:** max|E|/max|2 Qdot| = 0.91-0.96 in every sector, with the argmax at the cut-link entry (84, 83) = (x 10, t 4 / 3). Tr(Ainv E) total -8.001e-5 on Q120 and -8.147e-5 on Q240. The plant PASSES (sector 0: 6.166e-7 as predicted, 0 elsewhere). C[dB] traces back to the G1 run-4 C[Tr M] to 3.3e-14. PASS.
  - The normalisation control 2 Sum Tr(Ainv Qdot) (Woodbury, sector-conv) == stored (installed G, real-space) gives 3.2e-10 against the 1e-10 tolerance: **FAIL verbatim.** Cause: two implementations of G (exp081c installed exact vs plain Woodbury), which differ at about 1e-12 per entry. It is 1e5 below the effect read here.
- **Why run 1 fired at 0.9 (MY SCRIPT ERROR; the two-sided C-line was not respected):** the registered C[dB] is the two-sided line Int_R (pi/2)/cosh^2 dB(1/2 + is) ds = Int_0^inf pi/cosh^2 1/2 [dB(1/2 + is) + dB(1/2 - is)], and dB(1/2 - is) = dB(1/2 + is)^T. exp102_a4h_d.py accumulated dB(1/2 + is) alone, which is exact for traces and not for matrices.
  - Check: max|CdB - CdB^T|/max|CdB| = 0.98 (the twist's antisymmetric part on the cut links), against max|Qdot - Qdot^T|/max = 1.6e-9.
  - Corrected by post-processing the saved CdB: C[dB]_sym = 1/2 (CdB + CdB^T). No new inner call.
- **(d) corrected, E_sym = C[dB]_sym + 2 Qdot (Q120):** max|E|/max|2 Qdot| = 2.6e-6 ... 1.8e-5 per sector. **Prediction (ii) (matrix disagreement about 5e-6) HOLDS; (i) (amplification, ||E|| at rounding) FAILS.**
  - **Pattern:** E is concentrated on the (l, u) entries of the two MIDDLE cut links, x = 9 and 10 (sector 0: 16.2e-6; cross entries 0.4e-6). It is about 0 on the edge links x = 8 and 11. Off the cut-site block it is <= 1.7e-6, which is the size of Qdot's own cpts 12 -> 24 matrix drift (1.9e-6).
  - Grade: the matrix-level disagreement is VERIFIED at the stated quadrature (cpts 12 on both sides). Its cause is NOT decided.
  - Untested on the C[dB] side: G1 / (d) used cpts 12 only, and C[dB] has never been doubled. The Tr M integrand spans 1 ... 1e18 on the line, and Qdot alone drifts 1.5e-6 (trace) / 1.9e-6 (matrix) under doubling.

## A4h(e) (registered 2026-11-29 ~22:00, Bridge GO; before any (e) code runs): C[dB] cpts doubling, twice
- **Kept verbatim (Bridge):** (d) run 1 (the one-sided matrix C-line, 0.9 mismatch) and the 3.2e-10 normalisation-control FAIL stand as recorded above.
- **Method:** C[dB] matrices (one-sided accumulators, symmetrised 1/2 (CdB + CdB^T) at read) on SEG_EXT at cpts 24 (240 nodes) AND cpts 48 (480 nodes), with the same inner settings as G1 run 4 / (d) and the run-4 pole set. The nodes are split by interleaving over 3 processes (after a 10-min load check: the 1-min load must stay < 8). Partial sums are added at read. Qdot on SEG_EXT at cpts 12, 24 and 48.
  - Nothing is read until BOTH doublings are in.
- **Reported:**
  - E_sym(c) = C[dB](c) + 2 Qdot(c) for c = 12, 24, 48, per sector. The headline is the middle-link (l, u) entry of sector 0 (16.2e-6 of max|2Qdot| at c = 12) and the max over sectors of the middle-link entries;
  - the observed rate |E(24) - E(48)| / |E(12) - E(24)|;
  - C[Tr M](c) against the target -2 Tr(Ainv Qdot(c)), and against Qdot(48);
  - both sides' doubling drifts: Qdot 12 / 24 / 48 and C[dB] 12 / 24 / 48, matrix and trace.
- **Outcomes (fixed now; ratio rho = middle-link |E_sym(24)| / |E_sym(12)|, max over sectors):**
  - **(Q) quadrature:** rho <= 0.1, and the gap at c = 24 or 48 closes to the level of the two sides' measured doubling drift (about 1e-7 rel).
  - **(P) partial:** 0.1 < rho <= 0.5.
  - **(R) real:** rho > 0.5. Within (R) I also say whether E stays within 10% (rho in [0.9, 1.1]); a change between 10% and 2x is read as (R) for the STOP rule.
  - The c = 48 point must confirm the class: under (Q) or (P), E(48) keeps falling at the observed rate (within 2x of the rate predicted from 12 -> 24). Otherwise the class is reported as UNSETTLED.
- **If (R): STOP,** and the derivation question goes to the Bridge: the continuation of the middle-link (l, u) entries, with the entries named.
- **Plant (as in (d)):** sector of the largest |Tr(Ainv C[dB])| x (1 + 1e-6) at c = 24. It must show in that sector only, at the predicted size.
- **Cost (measured base: (d) 1,107 s for 120 nodes single):** about 720 nodes x 9.2 s / 3, about 37 min. Disk: about 40 MB of partial sums.
- **Process count, fixed before launch:** if the 10-min load check fails (any 1-min load >= 8), run 2 workers instead of 3. Two was the G4 allowance even under the reserve; the cost becomes about 55 min. The first two samples read 9.95 and 10.08.

### Record: A4h(e) (A4h_e.out/.json; 2026-11-29 ~23:10). THE GAP CLOSES: it was C[Tr M]'s own outer C-line quadrature at cpts 12. Fable's sum rule HOLDS at W4
- **Trace:** C[Tr M] vs -2 Tr(Ainv Qdot) on the same line:

  | cpts | C[Tr M] | -2 Tr(Ainv Qdot) | gap | e |
  |---|---|---|---|---|
  | 12 | 14.548157508504 | 14.548237518570 | -8.001e-5 | 5.500e-6 |
  | 24 | 14.548238962031 | 14.548238979202 | -1.717e-8 | 1.180e-9 |
  | 48 | 14.548238988951 | 14.548238987858 | +1.093e-9 | 7.5e-11 |

- **Doubling drifts:**
  - C[dB]: trace 12 -> 24 -8.145e-5, 24 -> 48 -2.69e-8; matrix 1.75e-5, 8.5e-9.
  - Qdot: trace 12 -> 24 +7.3e-7, 24 -> 48 +4.3e-9; matrix 3.7e-6, 3.8e-9.
  - So the 8e-5 sat almost entirely in C[Tr M]'s quadrature; the target was off by only about 1.5e-6.
- **Matrix:** the middle-link E_sym, max over sectors, is 1.618e-5 / 7.16e-9 / 1.45e-9 at cpts 12 / 24 / 48. Sector 0's (76, 75) entry goes 1.6e-5 / 1.9e-9 / 6.6e-13. E_sym max over all entries at cpts 48 is 1.45e-9.
- **Registered reading, verbatim:**
  - rho = 0.000 (4.4e-4) -> **class Q**. The (Q) gap criterion (<= 1e-7) is MET at cpts 24 and 48.
  - **cpts-48 confirmation: NO -> UNSETTLED.** My rule asked E(48) <= E(24) x 2 x (E24/E12) = 6e-12, and E(48) = 1.45e-9.
  - Plant: PASS (sector 0: 3.233e-7 as predicted, 0 elsewhere).
- **Why the confirmation fired (descriptive):** E(48) = 1.45e-9 is at the measured floors: C[dB]'s own 24 -> 48 drift (8.5e-9), the inner_path convergence table (<= 1e-9 rel), and the float64 input conditioning (about 1e-8 rel at s about 7-9, A4h(b)).
  - A geometric fall at the 12 -> 24 factor (4e-4 per doubling) could not continue below those floors. The criterion, as I wrote it, could not pass once a floor was reached, so it was badly designed. Recorded as UNSETTLED, as registered; the Bridge rules.
  - The single entry that carried the signal (sector 0 middle link) does keep falling geometrically: 6.6e-13.
- **Grades:**
  - "The G1 gap was outer-quadrature error in C[Tr M] at cpts 12" is VERIFIED: two doublings; the gap goes 5.5e-6 -> 1.2e-9 -> 7.5e-11 with a working plant.
  - "Fable's sum rule holds at W4" is VERIFIED to 1.2e-9 (cpts 24) and 7.5e-11 (cpts 48) for the trace, and to <= 1.5e-9 of max|2 Qdot| for the matrices.
- **My error, recorded:** every G1 record listed "quadrature" as ruled out. That covered only the INNER alpha-path, through the inner_path convergence table. The OUTER C-line point count (cpts 12) was never doubled for C[Tr M]: A4d extended the panels and tested the tail, not the count. The Bridge's (d) localisation plus the never-doubled C[dB] found it.
- **Consequences (for the Bridge; nothing changed):**
  - (1) The R2 = Term B + 1/2 C[g] route can come back, but every C-line object at W >= 4 needs cpts >= 24 with a recorded doubling.
  - (2) Production C[g] and t0 / T0' at W4 use cpts-12 lines. A cpts-doubling of production g at W4 now has a concrete reason, and joins the owed npt sweep through the Bridge.
  - (3) The gate (a) combination t0 - T0'_line - rhs = +1.118e-5 (recorded, not read) has the same structure and is now readable only after a doubling of its line pieces.

### Bridge rulings on A4h(e) (2026-11-29 ~23:30)
- **The cpts-48 confirmation sub-rule stays UNSETTLED, as recorded.** The rule asked for geometric decay below a measured floor (C[dB]'s 24 -> 48 drift 8.5e-9, inner_path about 1e-9, conditioning about 1e-8), so it could not pass once the floor was reached. It was badly designed; it is not a failed result. The main reading, class Q with the gap criterion met at cpts 24 and 48, stands.
- **Grades accepted.** "The G1 gap was outer cpts-12 quadrature": VERIFIED. "Fable's sum rule holds at W4": VERIFIED (7.5e-11 trace, <= 1.5e-9 matrices).
- **Standing rule:** every convergence claim names WHICH discretisation was doubled (inner path, outer C-line points, panel range, residues).
- **G1 PASS via A4h(e)** (cpts 24: e 1.2e-9; cpts 48: 7.5e-11; tol 1e-8). This route was chosen after the registration; no separate run 5.

## A5. Amendment 5 (2026-11-29 ~23:35; Bridge GO; before any G2 / G3 value): G2 and G3 on an outer C-line ladder
- **Rule (Bridge):** every C-line object at W >= 4 uses cpts >= 24, plus a recorded 24 -> 48 doubling, or the 12 -> 24 -> 48 ladder where it is cheap. Here the ladder is used at W2 and W4 alike: these objects (Kdot 2W x 2W; Qdot on the dense n = 12 torus) are cheap.
  - The C-line objects are Kdot (A_trace and A_local) and Qdot (Term B), on the A4d extended line (SEG_EXT, tail rule 1e-9) at cpts 12, 24 and 48.
  - NOT C-line objects (one evaluation, not doubled here): t0 (production C.t0_term, inner_beta0 dn), T_sad and Y_A. Their own discretisation (inner_beta0 npt / residues) is NOT doubled in G2. That is named, not hidden.
- **Code change (no behaviour change):** exp102_core.Kdot_adapt and A_trace_adapt take an optional cpts (default 12, as before).
- **G2 (dense periodic n = 12 torus, W2 and W4; scripts/exp102_g23.py G2):**
  - the identity A_trace + Term B == 1/2 (t0 + T_sad) - Y_A, and A_local == A_trace, each to 1e-8 rel, judged at cpts 24 AND 48 (both must pass);
  - the cpts-12 values and the 12 -> 24 -> 48 drifts are reported;
  - plant: K x (1 + 1e-5) in every sector, at cpts 24. The residual must exceed 1e2 x tol (pre-run ratio per A4c: the plant moves A_trace by about 1e-5 rel, against a tolerance of 1e-8, so about 1e3 expected).
- **G3 (Term A pair, n = 32, 64, 128, 256, W 2 / 4; A_trace FFT; DESCRIPTIVE per A2.3):**
  - the dyadic band (A2.2) read on the cpts-24 values;
  - required: the cpts 24 -> 48 drift of dk_A at every n <= 1e-3 x |Delta(128 -> 256)|, and the band computed at cpts 48 in the same class. Otherwise the G3 band is UNSETTLED;
  - cpts-12 values reported alongside;
  - band self-test plants as before.
- **Then:** re-cost G4 (R2 = Term B + 1/2 C[g]) at cpts 24 plus a 24 -> 48 doubling, from a measured probe; the projection goes to the Bridge, with the value gate if it is over 12 h.
- **(b), registered separately before it runs:** the production cpts-doubling CHECK of C[g], t0 and T0' at W4, with the gate (a) line combination folded in. 1 process, alongside G2 / G3. The cost goes to the Bridge first if it is over 2 h. Nothing in production changes.

### Record: A5 G2 FAILED (W2 and W4) -> STOP; G3 UNSETTLED (2026-11-29 ~23:55; G2_A5.out, G3_A5.out, G2_A5_diag.out)
- **G2 W2 (dense n = 12):**
  - A_local == A_trace: <= 4.8e-15. PASS.
  - The identity: e = 2.29e-8 / 2.35e-8 / 2.35e-8 at cpts 12 / 24 / 48, against tol 1e-8. **FAIL at 24 and 48.** It is STABLE under the outer C-line doubling (drifts 2e-10, then 2e-15).
  - So the residual (about 9e-9 abs on lhs 0.3806) is not outer-line quadrature. It sits in a piece NOT doubled here: t0 (inner_beta0 npt / residues), T_sad, Y_A, or a real small defect (not decided).
  - Plant: PASS (3.5e3).
- **G2 W4 (dense n = 12):** e = 28.8 / 23.3 / 8.9. **FAIL.** A_trace drifts -2.42, then +1.04; Term B +0.04, then -7.27: the outer C-line does not converge at all. A_local == A_trace still holds to 1e-15 at each cpts (the same Kdot on both sides). Plant: PASS.
- **Why it fired (diagnostic, G2_A5_diag.out; descriptive):**
  - On the periodic zero-mode-excluded torus at W4, sector 0 has a NEGATIVE-real root of det(I + M C(z)). That is a pole of K ON the C-line, at a = 1/2 +- 0.5527 i (n = 12) and 1/2 +- 1.2644 i (n = 32). The integrand is singular on the integration line.
  - None at T12W2. None at T64W4 (no negative-real root in any sector). The production Dirichlet boxes B0W2 and B0W4 were not re-scanned here, but G1 closes there (A4h(e)).
  - So **the C-line representation is INVALID for those geometries.** G2 W4 on n = 12 cannot be tested in this representation, at any cpts. A property of the geometry (argued from the root location; verified as a root), not a code bug.
- **G3:** dk_A drifts 24 -> 48 = +7.5e-2 (n 32; the on-line pole), +5.5e-10 (64), +6.0e-10 (128), +6.2e-10 (256).
  - The band is PROCEED at cpts 12, 24 and 48 (rel 1.18e-2, ratio 0.509).
  - **Registered ladder condition: NOT MET -> UNSETTLED**, because of n = 32 alone.
  - Descriptive: band_dyadic reads only n = 64, 128 and 256, whose drifts are <= 6.2e-10 against 1e-3 x |Delta(128 -> 256)| = 2.1e-5. The band value is therefore unaffected by n = 32, but the registered condition covers every n.
- **Consequence for G4 (not run):** its n-check row L = 32 (R 8) sits on a geometry with an on-line pole. That row is invalid as registered.
- **STOP** (a gate FAIL); to the Bridge.

## A5(b) (registered 2026-11-30 ~00:05, Bridge GO; a production CHECK, nothing in production changes; before any value): production C[g], t0 and T0' at B0W4, one discretisation at a time
- **Production objects (exactly as stored):** S = Strip3D(20, 8, 16, cut 8-11, 3, s_cut = 3.0) with exp081c install (refine auto, lowrank). Production ckpt sigma_W4_P4_box4_c2_cp12_sc3.0_dd0_gL8_gR8_hT4_Ny16_ckpt.json:
  - C[g] on panels 0-0.5-1.5-3-6 at cpts 12, inner npt 40;
  - t0 = inner_beta0(1, dn) at npt 64, residue rad 1e-5, M 32, s_cut 3.
- **Each variation changes ONE discretisation, named:**
  - (b1) C[g], OUTER C-line points: cpts 12 (stored) / 24 / 48. Control: three stored nodes recomputed bitwise.
  - (b1') C[g], PANEL RANGE: the [6, 9] panel at cpts 12, same inner npt 40.
  - (b2) t0, INNER path npt 64 -> 128.
  - (b2') t0, RESIDUE contour M 32 -> 64.
  - (b2'') t0, POLE SET s_cut 3 -> inf. Control: equals exp102a diag.out -53.327055976288804 bitwise.
  - (b3) T0'_line, OUTER points 12 / 24 / 48, extended line (A4h(d0) values plus 48).
  - (b4) the gate (a) line combination t0 - T0'_line - rhs (unread so far), for each t0 variant and the cpts-24 / 48 line pieces.
- **Predictions (written now):**
  - (b2'') -1.119e-5, taken from the STORED diag value, so this is a control, not a prediction.
  - (b4) with t0(s_cut inf): |t0 - T0'_line - rhs| <= 1e-8 abs. The s_cut = 3 truncation of production t0 is the whole +1.118e-5 residual. This is a guess resting on the stored numbers' coincidence (1.118 vs 1.119).
  - (b2), (b2'): |change| <= 1e-9 abs (guess).
  - (b1): |C[g](24) - C[g](12)| <= 1e-6 abs. A guess: production g reaches about -1000 at s = 6, but has no 1e18 amplification.
  - (b1'): the [6, 9] panel <= 1e-9 abs (guess).
- **Cost (from the ckpt stats):** about 15 s per g node at s about 6, and 96 s per t0. So (b1) needs 96 + 192 new nodes (about 50-70 min), and (b2) 4 t0 evaluations (about 7 min). Under 2 h on 1 process.
- **The result goes to Sumit through the Bridge, with the owed npt sweep, before any production number changes.**

## A6. Amendment 6 (2026-11-30 ~00:20; Bridge rulings on A5)
- **Records, verbatim (Bridge):** G2 = FAIL at both widths. G3 = UNSETTLED.
- **On "invalid at any cpts" (Bridge / Neon):** too strong. A pole ON Re a = 1/2 needs a principal value or an indented line, not just more points. Corrected: the plain C-line quadrature is invalid there.
- **STANDING RULE (A6.1):** every geometry used for a C-line object is root-scanned FIRST, before any value is computed:
  - all finite roots of det(I + M C(z)), in every sector;
  - a negative-real root is an on-line candidate;
  - a candidate counts as a GENUINE on-line pole only if (i) its reciprocal partner is present (z and 1/z, since K(-a) = K(a)^T), and (ii) 50-digit |K(1/2 + is)| shows a pole signature: |K(s + 1e-3)|/|K(s + 1e-2)| > 5, where a simple pole gives about 10;
  - a geometry with a genuine on-line pole is EXCLUDED, or treated with PV / an indented line, decided before computing.
  - (ii) was added after the first scan (below) showed unpaired rounding candidates. It is applied uniformly, and the controls fix it.
- **A6.2 Scan results (A6_rootscan.out, A6_rootverify.out/.json):**
  - Controls: T12W4 fires (sector 0, +-0.5527, paired; HP ratio 9.36, |K| 7.6e6). T12W2 is clean. No-root control (T12W4 sector 0, s 1.7): ratio 0.95.
  - **Production, every sigma_* checkpoint tag (31 geometries):** W2 / W3 / W4 have no candidates. All W >= 5 geometries (W5 / 6 / 8 / 10 / 12) show negative-real candidates, mostly at s 5.8-6.6, a few at s 3.4-4.1.
  - **EVERY one is UNPAIRED and fails the HP test** (max ratio 1.68). They are rounding-level pencil eigenvalues (|z| about e^{-2 pi 6} = 4e-17, or 1/z of 1e9-1e11). **No genuine on-line pole in any production geometry.** Grade: verified by the HP test and the controls. Consequence: no production finding. The large |K| at s about 6 (1e16) is the known e^{2 pi s} growth, not a pole.
  - **G4 tori:** PTorus L 32 W4 has a GENUINE on-line pole (sector 0, +-1.2644, paired), which excludes it. L 32 W2 and L 64 / 128 at W 2 / 4 are clean. So G4's n-check uses L 64 / 128 (and 256 if affordable); the L 32 row is excluded by root.
- **A6.3 G2 at W4:** on a root-scanned geometry, picked by the scan and not by the identity's value: a larger dense torus (n = 16 or 20; the massless physics). Massive variant only as a fallback.
- **A6.4 G2 W2's 2.3e-8:** one variable at a time: t0's INNER path npt 64 -> 128, then its RESIDUE M 32 -> 64. If neither moves it: STOP and report.
- **A6.5 G3:** both steps. n = 32 is excluded for the recorded geometric reason (a genuine root, found by the scan and not chosen by value), AND n = 512 (A_trace) is added, so the band rests on four sizes. **Label: "UNSETTLED as registered; PROCEED on n >= 64 (post-registration, n = 32 excluded by root)"**, if that is what n = 512 gives.
- **A6.6 (b) flag (Bridge):** my (b4) prediction used the gate-(a) residual +1.118e-5, which I had called "not yet read". Matching it to the stored t0 s_cut gap IS reading it. **The (b4) prediction is recorded as INFORMED by that residual, not blind.** (b) also reports the dk impact of a 1.1e-5 shift in t0 at B0W4 on dk(2, 4), absolute and relative. Beyond any stated error, it goes to Sumit through the Bridge.
- **Order:** root scans (done) -> (b) and A6.4 on 1 process each -> A6.3 and A6.5 -> G4 re-cost.

### Record: A6.4 (G2 W2 residual) and A6.3 (G2 W4 geometry), 2026-11-30 ~00:40
- **A6.4 (A6_g2w2_t0.out, _run2.out):**
  - **INNER npt 64 -> 128: t0 bitwise unchanged. That check COULD NOT FAIL:** read at source, inner_beta0 uses npt only when dn = False, so t0 (dn = True) is pure residue / contour terms. Recorded as such.
  - **RESIDUE M 32 -> 64:** t0 moves by -1.785e-8, which doubles e_identity (2.35e-8 -> 4.69e-8). That is a move of exactly the residual's size, in the wrong direction.
  - **M ladder (same variable; rad 1e-5):** t0 vs M 32 = +9.0e-8 (M 16), 0, -1.8e-8 (64), -8.5e-9 (128), +6.8e-10 (256). e_identity = 9.5e-8 / 2.3e-8 / 4.7e-8 / 3.5e-8 / 2.3e-8.
  - **Reading:** t0's double-pole contour at rad 1e-5 does NOT converge in M. It wanders at about 1e-8 abs, and the G2 W2 residual (2.3e-8 rel, i.e. 1/2 x 1.8e-8 in t0) sits INSIDE that band.
  - Likely the round-off of a radius-1e-5 contour (amplitudes about 1/rad); argued, not tested. The untested variable is the contour RADIUS.
  - Status: neither npt nor M CLOSES the residual; M moves it, inside a noise band. Per A6.4 that is not a "neither moves it" STOP; reported.
- **A6.3 root scan of the candidate dense tori (A6_rootscan_g2.out):**
  - T16W4 has a GENUINE on-line pole (sector 0, +-0.8217, paired, HP ratio 9.33), and so does T20W4 (sector 0, +-1.0036, ratio 9.22). T16W2 and T20W2 are clean.
  - The sector-0 on-line pole moves outward with n: 0.553 / 0.822 / 1.004 / 1.264 at n = 12 / 16 / 20 / 32, and none at 64.
  - **So no affordable DENSE torus is valid for G2 at W4.** n = 64 dense is N = 4096 x Ny 64, too big. G2 W4 is NOT run. Options go to the Bridge: the massive variant (the Bridge's fallback), or a windowed / FFT form of G2 on L = 64.
- **A6.5 G3 n = 512:** naive kernels_3d(512, 512) holds about 8 arrays of 512^3, about 10 GiB, against 16 GiB total and 5.7 GiB free. Not run. It needs a memory-lean blocked kernels_3d (about 1 h of code) or a cloud box (policy: flag the size to the Bridge). The n = 32 exclusion by root is recorded (A6.2).

### Record: A5(b) production CHECK at B0W4 (A5b_prodcheck.out/.json; 2026-11-30 ~01:40). Nothing in production changed
- **(b1) control:** 3 stored g nodes recomputed. Two are bitwise equal; one differs by -5.7e-14 (2e-15 rel), so the registered "bitwise" is a **FAIL verbatim**. Likely floating-point reordering (thread count / install path); not decided, and 1e4 below anything read here.
- **(b1) C[g], OUTER C-line points:** -1.5445750650931 (12, stored) / -1.5445750649026 (24) / -1.5445750649025 (48). Shift +1.9e-10 abs, and the 24 -> 48 step is 1e-13. **Prediction (<= 1e-6) holds.** Production C[g] at B0W4 is converged in its outer points: VERIFIED.
- **(b1') C[g], PANEL RANGE [6, 9]:** -9.0e-14 (prediction <= 1e-9 holds).
- **(b2) t0, INNER npt 64 -> 128: bitwise unchanged. A check that COULD NOT FAIL** (npt is unused when dn = True; A6.4). Recorded as such.
- **(b2') t0, RESIDUE M 32 -> 64:** +4.27e-9. **Prediction (<= 1e-9) FAILS.** The double-pole contour at rad 1e-5 wanders, as on the n = 12 torus (A6.4).
- **(b2'') t0, POLE SET s_cut 3 -> inf:** -1.1190e-5, bitwise equal to the stored diag value (control PASS).
- **(b3)** T0'_line and rhs at cpts 48: -38.7788169770 / -14.5482389926.
- **(b4) gate (a) line combination t0 - T0'_line - rhs:**
  - +1.1184e-5 with production t0 (s_cut 3) on all four lines, and the npt variant the same;
  - +1.1188e-5 with M 64;
  - **-6.53e-9 (48-node line), -6.73e-9 (cpts 24 / 48) with t0(s_cut inf).**
  - **Prediction (INFORMED by the residual, A6.6): <= 1e-8 abs. HOLDS.**
  - So the line identity t0 = T0'_line + 2 Tr(B1^-1 Qdot) holds at W4 to 7e-9 once t0 includes ALL poles. Production t0's s_cut = 3 truncation is the whole +1.12e-5: VERIFIED, by four lines and a bitwise control.
- **dk impact (Bridge ask):**
  - dk(2, 4) at B0 = (S(4) - S(2))/(Ny x 1/4) = +0.053077658 (normalisation verified: it reproduces the EXP-100d value to all printed digits).
  - With t0(B0W4) at s_cut inf: delta S(4) = -5.60e-6, so **delta dk = -1.40e-6 abs: 2.6e-5 relative to dk, and 7.8e-4 relative to dk_corr (+0.001794)**. At B0W2 the s_cut is inert (no poles above 3).
  - It moves the 6th printed decimal of the EXP-100d dk (0.053077658 -> 0.053076260). That table states no error bar.
  - B1 = T(2) (gL16 gR16 hT8 Ny32 W4) was not checked; its s_cut-3 truncation is unknown.
  - **To Sumit through the Bridge.** Whether s_cut = 3 is a prescription (production since EXP-081) or an error is a ruling, not mine.

### Bridge rulings on A6 / (b) (2026-11-30 ~02:00), recorded
- **The root-scan HP pole-signature criterion is a POST-SCAN criterion:** added after the first scan showed unpaired candidates, fixed by controls (T12W4 9.36, no-root 0.95), and applied to every geometry. "No genuine on-line pole in production": VERIFIED.
- **Two narrow production-check FAILs, verbatim:** the g control's bitwise criterion (5.7e-14); the t0 residue M step (+4.3e-9 against my <= 1e-9 guess). C[g] outer-converged: VERIFIED. The s_cut = 3 truncation is the whole gate (a) residual: VERIFIED.

## A7. The production s_cut = 3 question (Bridge 6(a)-(c)), 2026-11-30 ~03:30. A production CHECK; nothing in production changed
- **6(a) Reconciliation.** The A4.4 statement "t0 2e-7 between s_cut 3 and inf" at B0W4 was RELATIVE: 1.1191e-5 / 53.327 = 2.10e-7. Same number, two framings.
  - "Production unaffected" judged t0 relative to itself. In dk terms the shift is 2.6e-5 of dk(B0) and 7.8e-4 of dk_corr(B0), because dk is a small difference ((S4 - S2)/4, with S of order 1 against t0 of order 50).
  - **The relative-to-t0 framing understated the impact.** My error of framing, recorded.
- **6(b) Method (scripts/exp102_scut_t0.py):**
  - dt0 = the inner_beta0(dn) terms from pole LOCATIONS with |Im a0| > 3 only. These never merge with locations <= 3, so this is EXACTLY t0(inf) - t0(3), for production's own pole lists and the same rad 1e-5 / M 32.
  - Controls:
    - (1) plain Woodbury at B0W4: 4.6e-7 off the stored diag (FAIL verbatim). The B0W4 production t0 was on the exp081c-INSTALLED S (refined residues), not plain;
    - (1') installed S: -1.119074e-5 against the stored -1.119074e-5, |diff| 4.2e-15. PASS;
    - (2) plain, poles in (3, 3.5] at W4 P6 box4: -7.640816e-6 against the stored t0(sc 3.5) - t0(sc 3.0), |diff| 1.5e-16. PASS.
  - Census (A7_scut_census.out): production's own pole lists reach s <= 4.06 in every geometry. The scan's "structure out to 6.6" was rounding candidates (A6.2), not poles.
  - Every W = 2 geometry has no pole above 3, so dt0 = 0 there. Every W >= 3 geometry has 5-26 such poles.
- **Results, installed construction (A7_scut_t0.out):** dt0 = -3.9e-6 (W3) ... -1.1e-5 to -1.7e-5 (W4) ... -2.4e-5 to -5.0e-5 (W6) / -6.9e-5 (W5) / -7.6e-5 (W8) / -8.5e-5 (W10) / -5.4e-5 (W12). The sign is negative throughout.
  - **The PLAIN construction is unreliable above s = 3 at large W:** W8 +0.280, W6 P6 -8.9e-3, W6 P12 +2.5e-3, W4 box8 +6.7e-4, against installed -7.6e-5 / -2.4e-5 / -5.0e-5 / -1.4e-5.
  - That is consistent with the EXP-081a high-s instability, which plausibly motivated s_cut = 3 originally (argued). With the installed (refined) residues the high poles are well behaved.
  - Several production tags (exp081b_results) computed t0 on the PLAIN path.
- **dk table (A7_scut_table.out): delta dk = (dS(W2) - dS(W1)) / (Ny (1/W1 - 1/W2)), dS = dt0/2, every same-box pair:**
  - B0 (2, 4): -1.399e-6 against dk +0.053077658, so 2.6e-5 rel; against dk_corr +0.001794 it is 7.8e-4.
  - **B1 (2, 4): -8.74e-7 against +0.083760845, so 1.0e-5 rel; against dk_corr -0.002431 it is 3.6e-4.**
  - box6: (2, 3) -5.6e-7 (8.8e-6 rel), (2, 4) -6.7e-7 (9.7e-6), (2, 6) -1.5e-6 (2.2e-5), (3, 6) -2.5e-6 (3.2e-5), (4, 6) -4.0e-6 (5.5e-5).
  - box10: (2, 4) -5.9e-7 (6.8e-6), (2, 5) -2.9e-6 (3.0e-5), (2, 10) -2.7e-6 (2.5e-5), (4, 5) -1.4e-5 (1.0e-4), (4, 10) -6.1e-6 (4.3e-5), (5, 10) -2.1e-6 (1.4e-5).
  - box12 (6, 12): -5.2e-7 (2.7e-6).
  - box8 (no stored S): (2, 8) -3.1e-6, (4, 8) -7.7e-6, (6, 8) -1.84e-5.
  - box4 families (2, 4): -6e-7 to -1.4e-6.
  - **Largest relative: 1.0e-4** (box10 (4, 5)). **Largest absolute: -1.84e-5** (box8 (6, 8)).
- **6(c) Public texts:**
  - README and STATUS quote no dk value.
  - The write-up (notes/WRITEUP_EXP100_walled_box.md, 0b2898e) quotes dk(2, 4) = 0.0531 -> 0.0838, the 37% shift, 97% / 103%, and +0.0018 / -0.0024.
  - With the shifts: dk 0.053076259 / 0.083759971; Delta_B 0.366319 -> 0.366329; dk_corr +0.0017927 / -0.0024315; Delta_corr -0.050437 -> -0.050431.
  - **Every quoted figure is unchanged at its printed precision.** No public sentence becomes false. Graded verified for the write-up's figures; other public texts (preprints, Zenodo) not searched tonight.
- **A6.4 closed: G2 W2 with the contour RADIUS (A6_g2w2_rad.out; one variable, M 64):**
  - e_identity = 4.69e-8 (rad 1e-5) / 2.36e-10 (1e-4) / 7.68e-12 (1e-3). t0(1e-4) vs t0(1e-3): 1.7e-10.
  - **The residual was round-off in t0's radius-1e-5 residue contour. G2 W2 PASSES at rad >= 1e-4 (post-registration discretisation change; label).**
  - Production t0 uses rad 1e-5, so it carries about 1e-8 of this noise. That is about 1e-9 in dk, 1e3 below the s_cut effect.
- **6(c) CORRECTION (the Bridge caught it):** "README and STATUS quote no dk" was WRONG. My grep searched for "dk" and "0.05307" and missed the "δκ" spelling. A check that could not find the target.
  - README.md line 3 and STATUS.md line 9 quote δκ(2, 4) 0.0531 -> 0.0838, 37%, Delta_B = +0.366 and "0.0398 in the small box". All are unchanged at printed precision: the small box (12, 8, 16) (2, 4) goes 0.039827310 -> 0.039825929.
  - STATUS.md line 8 quotes R_D = 1.0045 / 1.944 / 2.948 / 4.005 / 5.085 (k = 1 ... 3):
    - k = 1: unrounded 0.039827310 / kappa_free = 1.004520 -> 1.004485, which still prints 1.0045. Verified.
    - k = 1.5: (3, 6) box6, 1.943965 -> 1.943903; STATUS's 1.944 is unchanged, but **notes/NORMALISER_AUDIT_EXP100.md (in the public repo) prints 1.9440, which becomes 1.9439 at its 5th significant figure.** Verified.
    - k = 2, 2.5, 3: R_D comes from EXP-090's R^c_T0 (a T0-tail construction), which I did not map one-to-one onto these stored S values (k = 2.5's (5, 10) S_all ratio gives 3.621, not 4.005). Estimated relative shifts are <= 1e-4, below the printed digits, but UNVERIFIED.
  - The repo is public and there is no Zenodo record (Bridge).
- **Bridge 3, dense-torus scan for G2 W4 (A7_rootscan_dense.out; A6.1 rule):** M from the FFT kernel equals the dense cut block to 2.7e-15 (n 24).
  - W4: n = 24 / 40 / 48 have GENUINE sector-0 on-line poles at s = 1.111 / 1.415 / 1.704. n = 64 is clean (0 candidates). W2 is clean at every n.
  - Dense memory is Ny x N^2 x 16 B per array: 0.13 / 1.6 / 4.1 / 17 GiB at n = 24 / 40 / 48 / 64. So the only clean dense W4 torus (n = 64) does NOT fit in 16 GiB. **No affordable clean dense n.** Per the Bridge: scope the windowed form (b) next; the massive variant stays last.
- **Bridge 4, blocked kernels_3d (scripts/exp102_kern_blocked.py; A7_kern_ctrl.out):**
  - blocked == naive for g, Binv and Sig to 0.0 (bitwise) at n = 128 and 256. PASS.
  - Peak RSS: blocked 0.09 / 0.48 GiB, naive 0.36 / 2.23 GiB.
  - Projected n = 512 blocked peak: about 3.8 GiB (x8 scaling; argued).
  - **RAM guard:** 5.87 GiB free now (a sister's job holds 2.8 GiB). Keeping >= 4 GiB free leaves about 1.9 GiB, so **n = 512 is NOT launched.** It runs when free RAM >= 8 GiB, or after a leaner variant (Sig-only storage, g recomputed per block: about 2 GiB; about 1 h of code).

## A8. Windowed (FFT) G2 on the periodic L = 64 torus (registered 2026-11-30 ~03:10, Bridge GO; before any A8 code)
- **Why:** every affordable dense torus at W4 carries a genuine on-line pole (A6.3, A7). L = 64 is clean at W2 and W4 (A6.2 scan).
- **The identity (as G2):** A_trace + Term B == 1/2 (t0 + T_sad) - Y_A, on PTorus(64, 64, W), W = 2 and 4, zero mode excluded.
- **Pieces, all translation-invariant except the rank-2W cut.** G_p = G0_p - U_p K_p U_p^T, with U_p(x, a) = G0_p(x - c_a), and Binv_k the FFT inverse kernel of B1_k.
  - (A) A_trace: existing (exp102_core.A_trace_adapt; FFT).
  - (B) Term B = Sum_k Tr(Binv_k Qdot_k), Qdot = C[(1/Ny) Sum_p Delta_p^+ o Delta_{k-p}^-].
    - Tr(Binv_k (Delta_p o Delta_q)) = vec(K_p)^T Ttil_pq vec(K_q), with Ttil[(ab),(cd)] = Sum_{x,y} V_ac(x) Binv_k(x - y) V_bd(y) and V_ac = U_p(., a) U_q(., c). These are FFT convolutions on the L^2 grid.
    - Precomputed once per sector-class pair, then contracted per C-node (8 x 8 / 64 x 64).
  - (C) t0 = Sum_k Tr(Binv_k dB^(0)_k) from inner_beta0(dn)'s residue / contour terms, in the same low-rank form (R o G and the double-pole contours G(al) o G(-al)).
    - The linear pieces use L_{k,q,p} = U_p^T (Binv_k^T o G0_q) U_p, an FFT convolution with the product kernel Binv_k(r) G0_q(-r).
    - **Contour radius 1e-3, M 64** (converged, A6.4: rad 1e-4 vs 1e-3 at 1.7e-10).
  - (D) T_sad: d(x) from the residue diagonals; sigdot = Binv_0 * (2 d) (FFT).
    - Tr(Binv_k (G0_q o G0_r D G0_r)) = (Sum_z sigdot(z)) x (G0_r * P_kq * G0_r)(0), with P_kq(r) = Binv_k(r) G0_q(-r): the site sum factors out by translation invariance (derived).
  - (E) Y_A: Lambda and c_A are constants on the torus, so Y_A = 1/2 Ny c_A Sum sigdot, with c_A = -4 term1 + 2 Lambda Sum_r B1_0(r) and term1 = (1/Ny) Sum_k (G0_k * M_k * G0_k)(0), M_k = Sig_k / 4 (derived).
  - Outer C-line: the A4d extended line at cpts 24 and 48 (Bridge rule).
- **Controls, run in this order; any FAIL means STOP:**
  - (c1) every piece (A)-(E), and the identity, == the dense code at n = 12, W2 (clean): pieces <= 1e-11 rel. Tolerance from the method: FFT vs dense rounding is about 1e-13 on these sizes, x100.
    - The dense side uses the same rad 1e-3 / M 64 for t0, and its own exp102_g23 pieces. T_sad and Y_A as in exp102_g23 / sigma3d.
  - (c2) d = coincident_dn: the windowed d(x) == dense d(x) at n = 12 (<= 1e-12), and the gap check mean_q diag(G0_q D G0_q) == d (<= 1e-10), on the windowed side at n = 64.
  - (c3) at n = 64, W2 (clean; it passed on n = 12 at rad >= 1e-4): the identity to 1e-8 rel. That is the independent route at n = 64, the W2 member of the same machinery.
  - (c4) plant: K x (1 + 1e-5) in EVERY sector at n = 64 W4. It must move the identity residual > 1e2 x tol (pre-run ratio per A4c: A_trace moves about 1e-5 rel, so about 1e3 expected).
- **Reading:** G2 W4 PASS if the identity holds to 1e-8 rel at n = 64, at cpts 24 AND 48, with (c1)-(c4) passing. A FAIL is reported verbatim with its cause, if found.
- **RAM and cost (measured-pace estimates):** RAM 1-2 GiB (Ttil class pairs about 70 MB; kernels at L 64 tiny). Code 3-4 h. Compute <= 2 h on 1 process. Under 12 h: the Bridge's word (given).

### Record: Bridge 4 (lean kernels, G3 n = 512) and A8 (c1, c2), 2026-11-30 ~03:30
- **Lean kernels (scripts/exp102_kern_lean.py), ONE (Ny, L, L) array stored:**
  - lean == the current blocked code BITWISE (Sig and g) at n = 128 and 256. PASS.
  - Peak RSS (kernels only) 0.06 / 0.23 GiB.
  - Run 1 of the control kept slice VIEWS, so every full kernel stayed alive: 0.53 GiB at 256. Fixed by copying rows (A7_kern_lean_ctrl_run1_views.out kept).
  - G3 mode builds the tori first and strips their unused per-slice .g (never read; grep), then builds the kernels.
  - n = 256 G3: dk_A == A5 naive EXACTLY (0.0) at cpts 12 / 24 / 48.
  - n = 384: peak 0.92 GiB. That run was killed by SIGPIPE after its cpts-24 line (my `| head -2`); it was a peak measurement only.
- **G3 n = 512 (A7_G3_n512_lean.out):** dk_A = 1.769292880253 / 1.769293764426 / 1.769293765045 at cpts 12 / 24 / 48. Wall 145 s.
  - **Peak RSS 2.09 GiB, ABOVE the fitted projection of 1.72 GiB.** At launch 5.94 GiB was free, so about 3.85 GiB stayed free at peak: **0.15 GiB under the 4 GiB guard. A guard breach by misprojection, recorded.** The a + b n^3 fit from two points underestimated the base term.
- **G3 band on four sizes, n >= 64 (A7_G3_band.out):** 64 / 128 / 256 / 512 = 1.6974386 / 1.7382404 / 1.7589918 / 1.7692938 (cpts 24).
  - |Delta(256 -> 512)|/|dk| = 5.82e-3; ratio Delta(256 -> 512)/Delta(128 -> 256) = 0.496. **PROCEED** at cpts 12, 24 and 48 alike.
  - Ladder: the 24 -> 48 drift at 512 is 6.2e-10, against 1e-3 x |Delta| = 1.0e-5. MET.
  - **Label (Bridge, verbatim form): "UNSETTLED as registered; PROCEED on n >= 64 (post-registration, n = 32 excluded by root)".** DESCRIPTIVE per A2.3. The ratio 0.496 is close to 1/2, i.e. 1/n convergence of the Term A pair (argued).
- **A8 (c1) at n = 12 W2, windowed vs dense:** A_trace 8.2e-16, Term B 7.6e-15, t0 (rad 1e-3, M 64) 4.6e-12, T_sad 1.7e-12, Y_A 1.8e-12. All <= 1e-11. **PASS.** The windowed identity there: e 7.35e-11 (cpts 24).
- **A8 (c2): d(x) windowed vs dense = 6.2e-12 against the registered 1e-12. FAIL verbatim -> the registered STOP; reported.** The dense gap check is 9.8e-16.
  - Why it fired (descriptive): the FFT kernel and the dense pseudo-inverse G0 differ by about 2.7e-15 (A7 dense scan), and d is built from contour residues of K (rad 1e-6), which amplify input rounding. My 1e-12 was not derived from that amplification.
  - The integrated downstream uses of d (T_sad, Y_A) agree to <= 1.8e-12 under c1.
  - Not decided whether a defect hides here. RUN64 waits for the Bridge.
- **Bridge rulings (2026-11-30 ~03:40):** G3 label as set. From now on, peaks are projected from >= 3 points plus a 20% margin.
- **A8 c2, decision rule (written BEFORE measuring; Bridge (ii)):**
  - Vary ONLY the residue-contour radius of K's residues (Slice.residue_K rad; production default min(1e-6, 0.3 x spacing)): 1e-6 / 1e-5 / 1e-4, the same on the dense and windowed sides, at n = 12 W2 (M 32 as in production). Record max|d_windowed - d_dense| / max|d_dense| at each.
  - **If the discrepancy falls as the radius grows, with a log-log slope of -0.7 or steeper:** c2 was a tolerance misdesign. The FAIL stays verbatim, and a derived tolerance is stated (the measured FFT-vs-G0 input difference x the measured amplification at the production radius), labelled post-result. Then L = 64 runs under (i): c3 W2 control, W4 reading, c4 plant. c1 stays the binding check on d's integrated effect.
  - **If it does NOT follow the radius (flat or growing):** the difference is real. STOP and report; no L = 64.
- **A8 c2 diagnostic result (A8_c2rad.out):** the input difference max|M_fft - M_dense|/max|M| = 1.5e-15. The d discrepancy is 6.23e-12 / 6.73e-13 / 1.58e-13 at residue rad 1e-6 / 1e-5 / 1e-4; log-log slope -0.80.
  - **Per the pre-written rule: it FALLS with the radius (slope <= -0.7), so c2 was a TOLERANCE MISDESIGN.** The c2 FAIL stays verbatim.
  - **Derived tolerance (post-result):** input difference 1.5e-15 x amplification at the production radius (6.23e-12 / 1.5e-15 = 4.2e3) = 6.2e-12. The c2 value equals it: consistent with rounding amplification, nothing more.
  - c1 stays the binding check on d's integrated effect.
  - Proceeding under (i): L = 64, with the c3 W2 control, the W4 reading and the c4 plant.
- **Peak projection for RUN 64 (Bridge rule: >= 3 points + 20%):** not needed at this size. The kernels at L = 64 are < 0.02 GiB, and Ttil for 33 x 33 class pairs x 64 x 64 is about 0.03 GiB. Bounded well below 1 GiB (argued from array sizes).
- **Bridge (3): the k = 2-3 R_D mapping, CLOSED (A7_RD_map.out).**
  - EXP-090's R^c_T0(k) = -(S(W1) - S(W2)) norm(k), with norm = 1/(4P)/(1/W1 - 1/W2)/kappa_lat (exp090_reread.py, read at source). So R^c kappa_lat = dk on the convention-A pair (2k, 4k) at P = 4k, box 4k, and delta R_D = delta dk / kappa_free, using the A7 table rows.
  - EXP-087's cluster fix does not interact: none of the ten geometries has a pole cluster (gap < 1e-5) involving a pole above s = 3.
  - **R^c_T0 (4 dec):** 2.2552 -> 2.2551; 4.2334 -> 4.2333; 6.5877 -> 6.5873; 9.0902 -> 9.0901; 11.7582 unchanged.
  - **R_D (4 dec):** 1.0045 unchanged; 1.9440 -> 1.9439; 2.9481 -> 2.9479; 4.0049 -> 4.0048; 5.0854 unchanged.
  - **The 081d PRIMARY r:** 1.7368 -> 1.7370 (R^c); 1.6163 -> 1.6165 (R_D). The power-divergent reading (r >= 1.33) is unchanged.
  - **Public files touched at 4 decimals:** notes/NORMALISER_AUDIT_EXP100.md (rows 12-15, line 22) and report.md (e.g. 13026, 13249). STATUS.md's series (1.0045 / 1.944 / 2.948 / 4.005 / 5.085) is unchanged. No public text prints 1.005.
  - kappa_lat(3) = 0.017147713 was typed from the audit table (9 digits; not a stored JSON value). It affects only the absolute R_D(3), not the shift. Labelled.
  - **No public file is edited before Sumit rules (Bridge).**

### Record: A8 windowed G2 on L = 64 (A8_run64.out/.json; 2026-11-30 ~04:10). G2 W4 PASSES (narrow margin)
- **(c3) W2 control, n = 64:** lhs 2.0106756683527 vs rhs 2.0106756684480 (cpts 24 and 48 alike): e 4.74e-11. PASS.
- **READING W4, n = 64:** lhs 2.3207455184913. rhs 2.3207455366974 (cpts 24) / 2.3207455372389 (cpts 48): e 7.84e-9 / 8.08e-9, against tol 1e-8. **PASS at both. The margin is narrow: 0.78-0.81 of tol.**
  - Pieces: A_trace 35.3213991 (drift 24 -> 48 +8.9e-9); Term B -33.0006535 (-8.3e-9); t0 -755.2285170; T_sad 776.1714163; Y_A 8.1507041.
  - The 1.8e-8 abs residual is NOT decomposed. Candidates, none tested: t0's residues (rad 1e-6 production residues inside the low-rank t0), the conditioning at W4, the outer lines. That gives an error bar, not a value.
- **(c4) plant K x (1 + 1e-5) in every sector, W4:** residual ratio to tol 1.3e4 (> 1e2). PASS.
- **Grades:**
  - "Neon's full identity A_trace + Term B == 1/2 (t0 + T_sad) - Y_A holds at W4 on the periodic zero-mode-excluded L = 64 torus" is VERIFIED to 8.1e-9 rel (tol 1e-8; controls c1, c3, c4 pass; c2 a recorded tolerance misdesign).
  - At W2 it is verified to 4.7e-11 (n = 64) and 7.4e-11 (n = 12, windowed).
- With G1 (A4h(e)), G2 (this) and G3 (PROCEED on n >= 64) in, the next step is the G4 re-cost for R2 = Term B + 1/2 C[g] (A5).
- **Bridge notes on A8 (2026-11-30 ~04:20):**
  - (1) The "derived tolerance" 6.2e-12 equals the observed c2 value BY CONSTRUCTION. It is recorded as an EXPLANATION of the c2 fire (rounding amplification, measured), NOT as a tolerance that c2 passes. c2 stays FAIL verbatim.
  - (2) The W4 PASS is labelled NARROW (0.78-0.81 of tol; 1.8e-8 abs residual undecomposed). One DESCRIPTIVE follow-up, one variable: the residue radius of the K residues used INSIDE the low-rank t0 only (1e-6 / 1e-5 / 1e-4; M 32), with T_sad and Y_A held at their run values, at W4 L = 64, cpts 24. Nothing is re-graded from it.
  - (3) The R_D k = 2-3 shifts are noted for Sumit's packet; no public edits.
- **A8 follow-up result (descriptive; A8_t0rad.out, A8_t0rad_ext.out).** One variable: the residue radius of K's residues inside the low-rank t0 only (M 32), with T_sad, Y_A, A_trace and Term B held at their run values (cpts 24).
  - Control: t0 with production residues == the run value (PASS).
  - t0 shift vs the run (production residues): 0 (rad 1e-6), -2.06e-8 (1e-5), -4.98e-8 (1e-4), -3.39e-9 (3e-4), -2.18e-8 (1e-3). e_identity: 7.85e-9 / 1.23e-8 / 1.86e-8 / 8.58e-9 / 1.25e-8.
  - **The 3e-4 and 1e-3 rungs were ADDED after the registered three**, because e did not drop. They are the same variable, labelled.
  - The smallest within-sector pole gap is 3.3e-3, so every contour encloses one pole, and aliasing (r/d)^32 is negligible up to 1e-3.
  - **Reading (descriptive):** t0 does NOT converge in the residue radius. It wanders non-monotonically in a band of about +-5e-8 abs (7e-11 rel on t0 = -755). e does NOT drop, so the residual is not explained as rounding that a larger radius removes.
  - **The W4 identity residual sits INSIDE t0's residue-noise band, and e straddles the 1e-8 tolerance across radii (7.8e-9 ... 1.9e-8).**
  - Not re-graded (Bridge). The label "NARROW" stands, plus this: the W4 pass at the production radius is not robust to this one discretisation. The identity is verified at W4 to about 2e-8 (the t0 noise floor), not to 1e-8 robustly.

## G4 re-cost and value-gate packet (2026-11-30 ~04:45; prep only, for Sumit via the Bridge; nothing launched)
- **Measured probe (G4_reprobe.out; wall times only).** inner_path h 0.125: L64 R8 W4 = 80.5 / 188.3 / 288.2 s at s = 2 / 6 / 10, about 28.6 + 25.9 s.
  - At s = 6, relative to L64 R8: R4 16.4 s (x0.087), R12 738 s (x3.92), L128 R8 433 s (x2.30).
  - M + logdet and TB_node: <= 1.4 s. Original inner (s < 1.5): about 30 s (L64 R8, earlier probe).
  - Some probe calls overlapped other jobs (the A8 follow-ups), which may inflate times by about 10-30% (argued).
- **Projection at cpts 24 (SEG to 12, 144 nodes per (L, R, W); inner_path for s >= 1.5):**
  - L64 R8 = 5.4 h per W, so 10.9 h for the pair. L64 R4 = 0.95 h. L64 R12 = 42.7 h. L128 R8 = 25.0 h. **Total 79.6 h single-process; about 27 h on 3 processes.**
  - The 24 -> 48 doubling (Bridge rule) adds +159 h on every row, or +21.8 h on the L64 R8 row only.
  - Cutting option: inner_path h 0.5, which the convergence table shows within <= 5.6e-9 rel of h 0.25. It needs its own G4-geometry check. It would cut inner_path cost about 2-4x, to about 25-40 h total. Not measured.
- **PRE-LAUNCH FINDING (prep diagnostics; descriptive; G4_slogdet.out, G4_detsign.out, G4_window.out):**
  - The numpy slogdet warnings are SPURIOUS: slogdet == scipy LU log|det| exactly.
  - **The WINDOWED g is not the full-torus g at large s.**
    - At L64 R8, det(1 + M_window) < 0 in 4-6 sectors at s = 2.3, at both W2 and W4; the smallest |eig(1 + M)| is 7e-6. That means zero crossings, i.e. log singularities of the windowed C[g] integrand on the line.
    - The FULL dense n = 12 W2 torus has no negative det up to s = 6.
    - On n = 16 W2 (clean), windowed vs full g at R = 2 / 3 / 4: 1.5e-2 / 1.8e-4 / 1.3e-3 (s 0.3); 0.16 / 0.016 / 4e-3 (s 1); 0.39 / 0.071 / 4.9e-3 (s 2.3); 0.87 / 0.59 / 0.33 (s 4). The windowed versions carry negative-det sectors that the full torus does not.
  - So the window-truncation assumption ("Sylvester-exact", A1.2) fails once dB is large. dB is not supported in Omega, and Tr M reaches 4e4 at s = 2.3.
  - **G4 as designed (windowed R2 = Term B + 1/2 C[g] at R 4 / 8 / 12) would integrate log-singular, window-biased g over s up to 12.** Grade: verified on n = 16 W2 and observed at L64 R8. Its weighted impact on C[g] is NOT measured. The proposed measurement: windowed vs full C[g] at n = 16, all R, about 20 min.
- **Value-gate items (fleet practice, runs > 12 h):**
  - **Why it matters:** G4 is the last gate. With G1, G2 and G3 in, G4 PROCEED would make dk(2, 4) at k = 1 the first IR-convergent full O(N^0) number in this formulation (A1.5 PASS). PARK would say that the derivation or the far-field claim is wrong.
  - **Outside view:** this programme's long-run estimates have slipped 2-5x (EXP-081 / 084 memory slips; G4's own 12-18 h estimate is now 80+ h). Every gate so far hit at least one numerical trap first (outer cpts, on-line poles, contour radius).
  - **Premortem, most likely first:**
    - (1) **the windowed-g defect above makes R-convergence meaningless at large s.** Most likely; already observed;
    - (2) the A4d decision bound (2e-4) is missed at L128 because of the tail;
    - (3) the R-sequence is not monotone, giving INCONCLUSIVE;
    - (4) node times exceed the probe by 1.5x;
    - (5) RAM: <= 1.5 GiB per process (L64 R12 arrays), safe.
  - **Kill / pause criteria (pause, never kill):** at any registered control FAIL; at any non-finite g, or any det(1 + M) < 0 at a node (this must be decided BEFORE launch, given the finding); at the 25% check-in if node times exceed 1.5x the projection. Stop date: launch + 1.5 x the projected wall.
  - **25% check-in:** after 25% of the nodes of the first row, report the node times against projection, the per-panel R2 parts, and the det signs.
- **Recommendation (mine, for the Bridge and Sumit):** do NOT launch G4 as designed. First measure the windowed-vs-full C[g] at n = 16, all R (about 20 min). Then redesign the R2 piece: for example, compute g on the full torus by an FFT / low-rank route (as A8 did for Term B and t0), or restrict the window method to s where the window error is measured to be small. Re-cost after the redesign.
- **Bridge ruling (2026-11-30 ~05:00):** G4 as designed is NOT launched (agreed). The n = 16 windowed-vs-full C[g] measurement counts as PREP (descriptive). The redesign is drafted as a registration; development is the Bridge's word. A production launch over 3 days goes to Sumit with the value-gate items ("pause, never kill").
- **A8 and the window defect (Bridge item 3):** NO A8 piece touches the window truncation, so the window bias cannot reach A8.
  - A_trace is the FFT cut trace; Term B and t0 are the full-torus low-rank FFT contractions; T_sad and Y_A are full-torus closed forms.
  - A8 uses no g, and no (B1^-1)_OmegaOmega restriction anywhere.
- **Prep measurement W1 (written BEFORE running; descriptive, Bridge-approved):** on the clean periodic n = 16 torus, W2. The n = 16 W4 torus has a genuine on-line pole (A6.3), so W2 only.
  - Measured:
    - (i) C[g] full (dense torus, no window) vs C[g]_R windowed at R = 2, 3, 4, on cline_nodes(12, SEG 0-0.5-1.5-3-6-9-12) (72 nodes). Both sides use the SAME production inner (npt 40), so only the window varies.
    - (ii) the s-profile: per panel, C-weighted g_R - g_full, and the per-node relative difference;
    - (iii) per node, the number of sectors with det(1 + M) < 0, windowed and full;
    - (iv) the same for C[Tr M] (the R2 = 1/2 C[g - Tr M] form's other half).
  - **How it feeds the redesign:**
    - if the windowed C[g] error at the largest R is small against the G4 decision scale (A4d: 2e-4 rel on dk) and falls fast with R, a window restricted to s <= s* (with s* from the profile) plus a measured bound beyond s* is viable;
    - if it is large or slow in R, the full-torus FFT / low-rank route for g is required.

### Record: G4 prep W1 (G4_W1.out/.json; 2026-11-30 ~05:25; descriptive)
- **Ordering, corrected:** I told the Bridge that W1 "launched anyway" before its notes commit. That was WRONG: the blocked commit stopped the && chain, and only my trailing `echo launched` ran. W1 ran AFTER the notes commit (e067851).
- **Totals (n = 16, W2, production inner npt 40 on both sides, cpts 12, SEG to 12):**
  - C[g]: full -1.3432283; windowed R2 / R3 / R4 rel 2.60e-2 / 1.83e-3 / 7.00e-4.
  - C[Tr M]: full +2.6853895; rel 4.25e-3 / 3.77e-4 / 7.27e-4.
- **s-profile (C-weighted g_R - g_full):**
  - [0, 0.5]: -1.59e-2 / +9.6e-5 / +1.67e-3. NON-monotone in R.
  - [0.5, 1.5]: -1.91e-2 / -1.91e-3 / -3.75e-4.
  - [1.5, 3]: +1.5e-4 / -6.4e-4 / -3.6e-4, against a full part of -5.7e-3.
  - [3, 6]: <= 2.7e-6; [6, 9]: <= 7e-14; [9, 12]: <= 5e-22.
  - **The weighted window error sits at SMALL s.** The per-node O(1) error at large s (s 3-12: windowed g off by 18-71% at R 4) carries C-weight <= 3.4e-6 abs in total.
- **Negative-det nodes:** in the WINDOWED g, at s 1.5-3 (R2: 5 sectors at s 1.51; R3 / R4: 2-5 sectors at s 2.3-3.0), i.e. in the weight-relevant [1.5, 3] panel. In the FULL g, at s >= 7.7 (5-10 sectors), which none of the earlier full-torus checks reached (n = 12 went to s 6). So det(B^beta B1^-1) itself crosses zero at large s; its C-weight is <= 1e-13.
- **Feeding the redesign (my reading, descriptive):**
  - (1) The large-s window defect is real but weight-negligible (<= 3e-6 abs on C[g] at n = 16). That supports a window restricted to s <= s* = 3 plus a measured bound beyond.
  - (2) The binding issues are the small-s window error (7e-4 at R 4, non-monotone in R) and the negative-det (log-singular) nodes inside [1.5, 3].
  - (3) n = 16 is small against the window (2R = 8 = n/2 at R 4), so R-convergence here is confounded by the torus size.
  - **The next prep measurement (W2):** the same comparison on the clean dense n = 32 W2 torus at R = 4 / 6 / 8, which separates the window from the torus size and shows whether the [1.5, 3] negative-det nodes vanish as R grows. Measured-pace estimate: about 1-1.5 h on 1 process (dense N = 1024 x Ny 32, about 0.5 GiB per array, peak about 2 GiB with margin; RAM checked at launch).

## G4 prep W2 (written BEFORE running; Bridge GO as prep, 2026-11-30 ~05:40): windowed vs full g on the clean dense n = 32 W2 torus, R = 4 / 6 / 8
- **Measured:** (i) the C-weighted g_R - g_full over the panels 0-0.5-1.5-3 (cpts 12, 36 nodes). Both sides use the production inner npt 40, so only the window varies. (ii) Per node, the number of sectors with det(1 + M) < 0, windowed and full. (iii) The same for Tr M.
  - s > 3 is not computed: W1 showed its C-weight is <= 3.4e-6 abs at n = 16; carried as a bound, not re-measured.
- **The bound G4 uses:** A4d, "G4 decision bound: remainder on dk < 2e-4 rel" (exp102_g4.py READ). Following the Bridge, the window test is (b) <= 1/10 of it, i.e. **<= 2e-5 relative on C[g] over s <= 3.**
  - Caveat: dk is a width-pair difference, so a C[g] error could be amplified in dk by |C[g]| / |Delta_W C[g]|. That factor is not measured at n = 32 W2 alone; this is a proxy, stated.
- **Decision rule (numeric, fixed now). The restricted-window route ONLY IF ALL hold:**
  - (a) the C-weighted window error over s <= 3 falls MONOTONICALLY across R = 4 / 6 / 8 (in absolute value);
  - (b) at R = 8 it is <= 2e-5 relative to the full C[g] over s <= 3;
  - (c) no node at s <= 3 has a negative det(1 + M_window) in any sector for R >= 6.
  - Otherwise: the full-torus Krylov route.
- **RAM:** peak projected from >= 3 sizes (one-node probes at n = 16, 24, 32) + 20%, checked against free RAM at launch, keeping >= 4 GiB free. Time from the same probe.
- **For the redesign, whichever route (Bridge):** the FULL g has genuine negative-det sectors at s >= 7.7 (W1, n = 16). G4's pause rule must not fire on real crossings. The redesign states the s-range, or an explicit treatment of the log singularity with a weight bound, so that "det(1 + M) < 0 at a node -> pause" catches only defects.
- **W2 launch check (G4_W2_probe.out):** one-node probes at n = 16 / 20 / 24: full node 2.0 / 5.2 / 18.2 s; peak RSS 0.16 / 0.35 / 0.75 GiB.
  - 3-point fit: RSS ~ n^3.80, so n = 32 = 2.18 GiB, **2.62 GiB with the 20% margin**. Time ~ n^5.4, so 78 s per full node and about 52 min for the 36 nodes.
  - Free RAM at check: 5.48 GiB, which would leave about 2.9 GiB, **under the 4 GiB guard. W2 is NOT launched.**
  - A smaller n does not serve: R = 8 needs n >= 32 (R <= n/4), and smaller tori confound the window with the torus size (W1).
  - Options to the Bridge: run when free RAM >= 6.7 GiB (a sister's job holds about 2.8 GiB now), or reduce memory (B1 kept real saves about 0.25 GiB; not enough alone).
- **W2 waiting launcher (Bridge):** scripts/run_g4_W2_wait.sh, started 2026-11-30 03:42:50 (pid 9868). It re-checks free RAM every 300 s and launches W2 RUN the first time free - 2.62 GiB >= 4 GiB. Launch time and free RAM go to G4_W2_wait.log. A wait, not a cap: no kill, no timeout.

## G4 redesign SKELETONS (doc only, 2026-11-30 ~05:50; whichever W2 picks gets filled in and registered before code)
- **Common to both:**
  - **Term B comes from A8's full-torus low-rank FFT contraction** (exact on the torus; no window). G4's windowed TB_node is RETIRED. Only g (equivalently g - Tr M) needs a new route.
  - A_trace as in G3 (FFT).
  - Outer line: cpts 24 with a recorded 24 -> 48 doubling (Bridge rule); every geometry root-scanned (A6.1); L 32 excluded.
  - **Real det crossings:** the FULL g has genuine negative-det sectors at s >= 7.7 (W1, n = 16). Both routes compute g only on s <= s_max, with s_max BELOW the first real crossing found by a full-g scan of that geometry. Beyond it, a C-weight bound: |Int_{s_max}^inf pi/cosh^2(pi s) g ds| <= (measured max|g| on [s_max, s_max + 3]) x 4 e^{-2 pi s_max}, plus a check that the tail is smooth.
  - The pause rule then reads: "det(1 + M) < 0 at a computed node (s <= s_max) -> pause". By construction it fires only on defects (or on a crossing the scan missed, which is itself a finding).
- **(RW) Restricted window (if W2 passes (a)-(c)):**
  - g windowed at R in {4, 8, 12} for s <= s* (s* = 3 from W1, confirmed by W2); the full-g tail bound for s > s*.
  - Window-error bound at the largest R: W2's measured R = 8 relative error, carried to L64 as an error bar (argued; the L64 and n32 window errors are not equal).
  - Controls that can fail: (i) windowed g at R 4 / 8 / 12 monotone at every s <= s* node; (ii) the n = 32 W2 R = 8 window error <= 2e-5 rel (W2's own number); (iii) no negative det at s <= s*; (iv) plant g x (1 + 1e-6) at the largest-impact node, ratio pre-run (A4c).
  - Reading as A3 (R 4 / 8 / 12) plus the n-check, with the window error bar alongside.
- **(K) Full-torus Krylov (if W2 fails any of (a)-(c)):**
  - g - Tr M = Sum_k Sum_i [log(1 + lambda_i) - lambda_i] over the eigenvalues of X_k = B1_k^-1 dB_k on the FULL torus (N = L^2).
  - The matvec is FFT-based: dB_k's pieces are Hadamard products of a circulant G0 with rank-2W U K U^T (= D_u C_G0 D_v, so (2W)^2 FFT convolutions per sector pair), plus a rank-(2W)^2 part. The path integral is pre-combined into effective 2W x 2W coefficient matrices per sector pair. B1_k^-1 is the FFT inverse kernel.
  - Spectrum: localised near the cut, so Arnoldi or Lanczos gives the dominant eigenvalues. The small-|lambda| tail is closed by -1/2 (Tr X^2 - Sum_dominant lambda^2), with Tr X^2 computed exactly in the low-rank / FFT form (as A8's Ttil).
  - Branch: log(1 + lambda) phase tracked continuously in s; only s <= s_max is used (above).
  - Controls that can fail: (i) Krylov g == dense g at n = 12 and 16 W2 (<= 1e-10 rel); (ii) convergence in the Krylov dimension (doubling the dimension changes g by <= 1e-11 rel); (iii) the tail closure checked against dense at n = 16; (iv) plant as above.
  - Cost: code about 4-6 h (pace-based). Compute UNKNOWN until a prototype: a guess of 200 Arnoldi steps x 0.1 s x Ny 64 sectors = about 20 min per node, i.e. about 50 h per row at 144 nodes. That is likely over 3 days in total, so it goes to Sumit. A prototype timing comes first.
- **Either way:** re-cost from a measured probe; launch over 3 days goes to Sumit with the value-gate items ("pause, never kill").

### Record: G4 prep W2 (G4_W2.out/.json, G4_W2_wait.log; finished 2026-11-30 05:14 IST by the launcher's clock). ROUTE by the fixed rule: FULL-TORUS KRYLOV
- **Timestamp correction (all mine):** the "~" stamps in the headings from the G4 re-cost onward were estimates and ran 1-2 h AHEAD of the clock. Commit times (IST): re-cost f7455fb 03:33 (heading "~04:45"); W1 notes e067851 03:34; W1 result 3a9f3dc 03:39 (heading "~05:25"); W2 notes 8d6e0cc 03:40 (heading "~05:40"); skeletons 8e0a077 03:43 (heading "~05:50"). From here on, stamps come from `date`.
- **Launch (waiting launcher, as the Bridge set it):** started 03:42:50; 8 waits of 300 s; LAUNCH 04:22:50 at free 7.15 GiB (free - 2.62 = 4.53 GiB); W2 exited rc 0 at 05:14:23. Wall 51.5 min (projection 52 min).
- **RAM: the projection MISSED, the floor held by 0.06 GiB.**
  - Peak RSS 3.09 GiB, flat from the first node, against the 3-point projection 2.18 GiB (2.62 with 20%): +42% raw, +18% over the margin. Free at launch minus peak = 4.06 GiB >= 4 GiB, assuming the other jobs did not grow (not measured during the run).
  - Second miss of the same kind (G3 n = 512: 2.09 vs 1.72 GiB).
  - **Cause (verified by arithmetic on the probe numbers):** the dense arrays (B1, B1^-1, B^beta: n sectors x N^2, N = n^2) scale as n^5. The probes at n = 16 / 20 / 24 sat in a regime where fixed overheads still mattered, so the fitted slope (3.80) was below the structural one. n^5 from the n = 24 probe alone gives 0.75 x (32/24)^5 = 3.16 GiB, against 3.09 measured.
  - **Proposed mechanism (to the Bridge):** projection = max(3-point fit, structural byte count of the dominant arrays scaled at its exponent) + 20%.
- **Totals (n = 32, W2, s <= 3, cpts 12, 36 nodes; production inner npt 40 on both sides):**
  - C[g] full = -3.3634213990.
  - Weighted window error: R4 -4.384e-2, R6 -4.634e-3, R8 -4.029e-4. Relative: 1.30e-2 / 1.38e-3 / 1.20e-4. Successive factors: 9.5 and 11.5.
  - Per panel (g_R - g_full, C-weighted):
    - [0, 0.5]: R4 -2.37e-2, R6 -2.21e-3, R8 +9.94e-5;
    - [0.5, 1.5]: R4 -2.03e-2, R6 -2.02e-3, R8 -3.66e-4;
    - [1.5, 3]: R4 +1.35e-4, R6 -4.03e-4, R8 -1.37e-4, against a full part of -1.335e-2.
  - Per node: the R8 relative error grows with s, from 7.7e-5 (s 0.005) to 1.3e-3 (s 1.06) to 6.1e-2 (s 2.99).
- **Negative det:**
  - FULL g: 0 sectors at all 36 nodes. So every windowed negative det at s <= 3 is a window DEFECT, not a real crossing (n = 32 W2; verified).
  - Windowed: R4 from s 1.29; R6 from s 1.67 (1-6 sectors); R8 from s 1.81 (1-5 sectors), through s 3.
- **The rule (fixed before the run):**
  - (a) monotone fall across R 4 / 6 / 8: TRUE;
  - (b) R8 relative <= 2e-5: FALSE (1.20e-4, 6x over);
  - (c) no negative det at R >= 6: FALSE.
  - **-> ROUTE: FULL-TORUS KRYLOV.** (b) and (c) fail independently.
- **Reading (descriptive):**
  - The window error does fall about 10x per +2 in R. Extrapolating that rate, (b) would need R ~ 10, beyond R <= n/4 = 8 at n = 32. That is an extrapolation (unverified), and (c) fails at every R tested anyway.
  - W1's n = 16 R4 error (7.0e-4) was 19x smaller than n = 32's R4 error (1.30e-2). That confirms the W1 caveat: at n = 16 the window (2R = n/2) was confounded with the torus size.

## G4-K. The full-torus Krylov route, filled in from the skeleton (written 2026-11-30 05:19 IST by `date`, after W2 and before any K code). Development needs the Bridge's word (Bridge ruling ~05:00 record above)
- **What is computed:** R2_n = Term B (A8 full-torus low-rank FFT form) + 1/2 C[g - Tr M]. Here g - Tr M = Sum_k Sum_i [log|1 + lambda_i| - Re lambda_i] over the eigenvalues lambda of X_k = B1_k^-1 dB_k^(beta) on the FULL n x n (x, t) slice of y-sector k. No window anywhere.
- **Why the matvec can be FFT-based (checked against exp102_core.inner_path, not assumed):** G_p(alpha) = G0_p - U_p K_p(alpha) U_p^T. G0 does not depend on alpha; only the 2W x 2W K does.
  - So the alpha-path integral of G(alpha) o G(beta - alpha) splits into:
    - the alpha-independent G0 o G0 part;
    - the linear parts: Hadamard products of G0 with U (Int K) U^T, i.e. D_u G0 D_v sums with pre-integrated 2W x 2W coefficients per sector pair;
    - the quadratic part: rank <= (2W)^2 per sector pair, with a pre-integrated (2W)^2 x (2W)^2 coefficient.
  - The pole tails have the same structure (Rfull is built from the low-rank residues). This is A8's Term B pre-combination, reused.
  - Per sector, a matvec is about Ny x 4W batched FFTs of size n^2. B1_k^-1 is a circulant (FFT) apply.
- **Spectrum and closure:** Arnoldi on X_k gives the m dominant eigenvalues (by |lambda|). The small tail is closed by -1/2 (Tr X^2 - Sum_dominant lambda^2), with Tr X^2 exact in the low-rank / FFT form (as A8's Ttil). The closure error is about Sum_tail |lambda|^3 / 3. The sign of det(1 + X) comes from the dominant set (tail factors are about 1).
- **Real crossings:** s_max sits below the first sign change of det(1 + X) found by the route's own scan of that geometry; the tail beyond is bounded as in the skeleton. The pause rule fires on a negative det at a computed node (s <= s_max), so only on defects.

### G4-K.0 Gate meaning: a decision for Sumit, NOT made here
- In the K route there is no window, so G4's R-ladder (A1.4 GATE 4; A3's ratio rule on R 4 / 8 / 12) has nothing to vary. What survives is A1.4's n-check.
- Options for the replacement reading (the decision is Sumit's, via the Bridge):
  - (i) n = 64 -> 128 only: delta_R2(64 -> 128) <= 0.05 PROCEED, > 0.25 PARK. Weaker than G3: there is no "shrinking" clause with two points.
  - (ii) G3's dyadic rule on n = 64 / 128 / 256 (n = 32 is excluded at W4 by its on-line pole, A6.3). This needs L256, whose cost is likely prohibitive.
  - (iii) non-dyadic n = 48 / 64 / 96 / 128 with a ratio rule in the A3 style. Each new n needs its own root scan (A6.1).
- My recommendation: decide after K0 and K1 give a measured cost.

### G4-K.1 Prep K0: the spectrum census on the dense tori (descriptive; registered now, run on the Bridge's GO)
- **Question:** how many eigenvalues m does the closure need, and how does m grow with n? That decides whether Krylov beats dense at all (Rule VIII: bound the best case before building).
- **Method:** on clean dense W2 tori n = 16 / 24 / 32 (W4 has an on-line pole at n = 16 and is excluded at 32; W4 is a stated gap), at s in {0.25, 1, 2, 3}. Per sector k: all eigenvalues of X_k (numpy eig), sorted by |lambda| descending.
  - m_k(eps) = the smallest m with |closure error| <= eps x |Sum_k (g_k - Tr M_k)|, for eps in {1e-6, 1e-8, 1e-10}.
  - Report max_k m_k, Sum_k m_k, and the slope in n.
- **Controls that can fail:**
  - (c1) Sum log|1 + lambda| == slogdet (1e-10 rel) per sector. It fires if eig is inaccurate on this non-normal X.
  - (c2) Sum lambda == Tr X and Sum lambda^2 == Tr X^2 (direct), 1e-10 rel.
  - (c3) The closure must beat plain truncation by >= 10x at the m where the largest tail |lambda| < 0.1. A sign or factor error in the closure fails it.
- **Decision (numeric, fixed now):**
  - If the slope of max_k m_k(1e-10) in n is >= 1.8 (bulk-like, m ~ N), Krylov is not cheaper than dense. Stop and report. Dense at L64 is then the only route, at about 43 GiB by the n^5 structural count: over the Mac, so a cloud job, flagged by size per the cloud policy. L128 would be out of reach.
  - Otherwise proceed to K1.
- **Cost:** about 20 min. The n = 32 inner dominates, about 80 s per node, plus eig at about 3 s per sector.
- **RAM:** projected by the new mechanism, max(3-point fit, structural n^5 count) + 20%, checked at launch against >= 4 GiB free. No windowed objects are built, so it should be below W2's 3.09 GiB; measured at the n = 16 / 20 / 24 probe first.

### G4-K.2 K1: prototype, controls, timing (after K0 passes; needs the Bridge's GO)
- **Controls that can fail:**
  - (k1) FFT matvec == dense dB_k x at n = 12 and 16 W2, to 1e-12 rel, in every sector.
  - (k2) Krylov g - Tr M == dense at n = 16 and 24 W2, to 1e-10 rel, at the K0 nodes.
  - (k3) Doubling the Krylov dimension changes g - Tr M by <= 1e-11 rel.
  - (k4) The closure is checked against dense (K0's numbers) at n = 24.
  - (k5) Plant: g x (1 + 1e-6) at the largest-impact node; ratio stated before the run (A4c).
- **Then:** a one-node timing probe at L64 and L128 (W2 and W4, root-scanned), a re-cost, and, if over 3 days, the value-gate packet to Sumit ("pause, never kill").
- **Code:** about 4-6 h at today's pace. It reuses A8's pre-combined tensors.

### G4-K.1a Bridge ruling on K0 (received 2026-11-30 ~05:21 IST by `date`; written before any K0 value)
- **RAM rule ADOPTED (fleet):** projection = max(3-point fit, structural byte count of the dominant arrays at its exponent) + 20%.
- **K0 GO, sized to the free memory now** (about 7.6 GiB; DeepStrain's K1 is queued behind a memory-wait launcher):
  - n = 16 / 20 / 24 / 28 W2 now, with the same s, eps, controls (c1)-(c3) and growth rule. Four sizes fit the exponent better than three.
  - n = 32 later, descriptive, whenever memory allows (waiting launcher). **Fixed now:** if n = 32's m lies outside the 2-sigma prediction band of the 16-28 fit, report it before K1.
  - The n^1.8 stop rule stands. If it triggers, report before any cloud talk; a 43 GiB cloud job goes to Sumit under the cloud policy.
  - K1 needs the Bridge's GO after K0.
- **Implementation details, fixed before running (scripts/exp102_g4_K0.py):**
  - Per (n, s, k): F_k = Sum_j [log|1 + lambda_j| - Re lambda_j]; F = Sum_k F_k.
  - Eigenvalues sorted by |lambda| descending. Closure error E_m = |Sum_{j>m} [log|1 + lambda_j| - Re lambda_j + 1/2 Re lambda_j^2]|, which equals the -1/2 (Tr X^2 - Sum_{j<=m} lambda_j^2) closure because Tr X^2 = Sum lambda^2. Plain truncation T_m = |Sum_{j>m} [log|1 + lambda_j| - Re lambda_j]|.
  - m_k(eps) = the smallest m with E_m' <= eps |F| for EVERY m' >= m, so a chance cancellation cannot pass it.
  - (c1) |Sum log|1 + lambda| - slogdet| <= 1e-10 max(1, |slogdet|).
  - (c2) |Sum lambda - Tr X| <= 1e-10 max(1, |Tr X|), and the same for lambda^2 against Tr X^2 = Sum_ij X_ij X_ji.
  - (c3) At m* (the first m whose largest tail |lambda| < 0.1): E_m* <= T_m* / 10. Applied in sectors with T_m* > 1e-13 |F|, below which both are roundoff.
  - Growth: per s, an OLS fit of log max_k m_k(1e-10) against log n over n = 16..28, giving slope b and a 2-sigma prediction band at n = 32. **STOP if b >= 1.8 at any of the 4 s.** Saturation (m = N) is reported; it is bulk-like by itself.
  - The eps 1e-6 / 1e-8 slopes, Sum_k m_k and m / N are descriptive.
- **Smoke (Tier 1, n = 12 W2, scratchpad output, not a registered size):**
  - It runs. max_k m(1e-10) is 10-11 of N = 144 at all 4 s.
  - **(c1) FIRED once:** n 12, s 3, k 0, e1 4.5e-10 against 1e-10 (max|lambda| 2.2e3 there). All other c1, c2 and c3 checks passed.
  - The tolerance is NOT changed. A diagnostic is added before the registered run: min|1 + lambda| per sector, so a c1 fire can be traced to eig conditioning (a 1 + lambda near 0, or a large-norm non-normal X) rather than read as a finding. Any c1 fire in the registered run is reported as a FAIL with that diagnostic.
- **K0 launch check (2026-11-30 05:22 IST):** structural projection 3.09 GiB (W2's measured peak, same dense arrays, plus windowed objects K0 does not build) x (28/32)^5 = 1.58 GiB, so 1.90 GiB with 20%. The 3-point fit comes from the run's own n = 16 / 20 / 24 sizes, which are checked before n = 28. Free 7.65 GiB, leaving 5.75 GiB >= 4: launch. Load 6.6, 1 process, nice 10, 1 BLAS thread.

### Record: K0 spectrum census, n = 16 / 20 / 24 / 28 W2 (G4_K0_a.out, G4_K0_b.out, G4_K0.json; finished 2026-11-30 05:29 IST). GROWTH RULE: PROCEED to K1 (needs the Bridge GO)
- **Closure count:**
  - max_k m(1e-10) is FLAT in n: 10 / 11 / 9 / 11 (s 0.25), 10 / 10 / 12 / 10 (s 1), 11 / 11 / 12 / 12 (s 2), 10 / 10 / 11 / 11 (s 3).
  - Fitted slopes 0.04 / 0.11 / 0.19 / 0.20, far below the 1.8 stop line. m / N falls from about 0.04 (n 16) to 0.014 (n 28).
  - m(1e-6) = 6 and m(1e-8) = 8 at every n and s (one 6 at n 16 / s 0.25).
  - Sum_k m(1e-10) grows about linearly in n (112 -> 203 at s 0.25), i.e. about 10 per sector times Ny sectors.
  - **Reading:** the spectrum of X_k is CUT-LOCALISED. About 12 dominant eigenvalues per sector plus the exact Tr X^2 closure reach 1e-10 of |F|, independent of n over 16-28.
  - Caveat: m counts the eigenvalues the closure needs. Arnoldi needs more steps than m to converge them; K1 measures that.
- **Controls:**
  - (c2) PASS everywhere (max 1.0e-14). (c3) PASS in every sector (none n.a.).
  - **(c1): FAILED as registered (41 sectors, all s = 3, e1 <= 5.1e-10).** By n = 16 / 20 / 24 / 28: 3 / 7 / 13 / 18 sectors. My first write-up said 22; the count is corrected.
    - Every fire has min|1 + lambda| about 4-6e-7.
    - Over s, min|1 + lambda| falls about e^{-2 pi s}: 5e-2 at s 1, 2e-4 at s 2, 4e-7 at s 3.
    - It is a near-null direction of 1 + X that does not cross: det stays +, neg 0 everywhere.
  - **POST-RESULT diagnosis, why c1 fired (exp102_g4_K0_c1diag.py, written and run after the result; exact log|det| of the same float64 matrix, python-flint acb_mat at 300 bits; n 16, s 3, k 0 / 1 / 3):**
    - slogdet matches exact to <= 9e-12 abs; the EIG SUM is off by 7.8e-10 / 3.6e-9 / 2.5e-9 abs.
    - So the check fired on eig's accuracy for this non-normal X near lambda = -1, not on the closure or the matrix. Verified at 3 sectors.
    - The u ||X|| / min|1 + lambda| estimate (2-4e-6) is a loose upper bound, not a prediction.
    - (The diagnostic ran without the 1-thread BLAS env, 7 s; recorded.)
  - **Consequence for K:**
    - The Krylov eigenvalues will carry the same kind of error on the near -1 factor. Its C-weight at s = 3 is pi/cosh^2(3 pi) = 8e-8, so about 3e-16 on C[g]: negligible against G4's 2e-4.
    - But (k2) must compare Krylov against SLOGDET, not against an eig sum. If K needs better, refine the near -1 eigenvalue by inverse iteration on 1 + X (an option, not registered).
- **RAM:** RSS 0.15 / 0.42 / 1.04 / 1.73 GiB.
  - My launch-check projection for n = 28 (1.90, scaled from W2's arrays) was WRONG in its base: K0 at n = 24 already used 1.04, more than W2-scaled (0.73).
  - The registered re-check after n = 24 caught it: max(fit 2.14, structural 2.25) + 20% = 2.70, with 7.67 free -> launched. The rule worked as meant; the measured 1.73 sits under it.
- **n = 32 (descriptive, Bridge):**
  - Projection max(4-point fit 3.38, n^5 from n = 28 3.37) + 20% = 4.06 GiB, so it needs free >= 8.06 GiB. Free now 7.67: NOT launched.
  - Waiting launcher scripts/run_g4_K0_n32_wait.sh (300 s re-check; launches only after TWO consecutive passing checks, so a sister's memory-wait launcher that fired first shows up in the second reading; no kill, no timeout).
  - The n = 32 2-sigma bands for m(1e-10) from the 16-28 fit: [7, 15] / [8, 15] / [11, 13] / [10, 12] at s 0.25 / 1 / 2 / 3. Outside -> report before K1.
  - Note: at eps 1e-6 / 1e-8 the bands have zero width (integer m, zero residual). The registered contradiction rule is on m(1e-10) only.

### G4-K.2a K1 amendment, before any K1 code (2026-11-30 05:35 IST; Bridge K1 GO received ~05:35). Written after K0 and the design diagnostic G4_K1_tail.out
- **Bridge (verbatim intent):** record c1 as "FAILED as registered" with the diagnosis labelled post-result (done above). k2's reference is SLOGDET. **Premortem item added:** Arnoldi runs on the same non-normal X; near lambda = -1 at s >= 3 (min|1 + lambda| ~ 5e-7) Ritz values can carry the same kind of error, amplified by log. k2's grid includes s = 3 at n = 16 and 24.
- **CORRECTION to the skeleton (mine):** "Tr X^2 exact in the low-rank / FFT form (as A8's Ttil)" was WRONG. Ttil is FIRST order in B1^-1, i.e. Tr(B1^-1 (X o Y)). Tr X^2 = Tr(B1^-1 dB B1^-1 dB) is second order, and its D C D x D C D cross terms cost about N^2 per term over Ny^2 (2W)^4 terms. No cheap exact form is known to me.
- **Design diagnostic (descriptive; G4_K1_tail.out; dense n = 16 / 24 W2, s 0.25 / 1 / 3; max over sectors, relative to |F|):**
  - The PLAIN truncation tail (no closure) at m = 8 / 16 / 32 / 48 is:
    - s 0.25: 1.8e-6 / 1.6e-9 / 2.6e-15 / 6.9e-16 (n 16);
    - s 1: 7.9e-7 / 7.3e-10 / 1.7e-16 (n 16);
    - s 3: 7.6e-8 / 8.1e-11 / 8.1e-12 / 3.1e-12 (n 16), and 6.7e-8 / 2.5e-11 / 2.3e-12 / 9.0e-13 (n 24).
  - At s = 3 there is a slow tail (|lambda_m| about 1e-4 at m 48). The closure would remove it, but it is <= 8e-12 relative at m = 32. Its C-weight is 8e-8.
- **Amendment:**
  - g - Tr M per sector = Sum over the m dominant Ritz values of [log|1 + lambda| - Re lambda], plain truncation, m = 32 (production choice to be confirmed by k3).
  - No Tr X^2. k4 becomes "the plain tail at m = 32 on dense K1 sizes <= 1e-11 rel", read from the dense eigenvalues already computed in k2.
- **K1 controls, fixed now:**
  - (k1) FFT matvec X_k v == dense X_k v, max rel <= 1e-12 (3 random v, all sectors, s 0.25 / 3), at n = 12 and 16 W2.
  - (k2) Krylov F == dense F (slogdet - Re Tr X, summed over sectors), <= 1e-10 rel, at n = 16 and 24 W2, s 0.25 / 1 / 2 / 3.
    - **Expected size at s = 3, stated before running:** (i) truncation <= 8e-12 rel; (ii) the near -1 Ritz value. Dense eig's absolute error there was 1-4e-9 per sector; ARPACK residuals are likely 10-100x looser, so 1e-8 to 4e-7 absolute per sector against |F| about 4e4 / 6e4. That is <= 1e-11 rel in total.
    - So k2 at 1e-10 rel would NOT catch an absolute error of up to about 4e-6 on that factor. A per-sector descriptive comparison of the near -1 sector (absolute difference) is printed alongside. Weight impact is <= 4e-6 x 8e-8 = 3e-13 on C[g].
  - (k3) m 32 -> 64 changes F by <= 1e-11 rel (same grid).
  - (k5) plant: Lambda_c (the linear coefficient) x (1 + 1e-6) in class 1 only. k2 must FAIL with residual >= 1e2 x tol (predicted: about 1e-6 x the class-1 linear share of F, i.e. >= 1e-8 rel).
- **Then** PROBE: one node (s = 1) at L64 and L128, W2 and W4, giving the time per sector matvec, ARPACK steps and RSS. Root scans before any production geometry.

### Record: K1 controls (G4_K1_ctrl.out; 2026-11-30 05:48 IST by `date`). FIVE REGISTERED CONTROLS FAILED -> STOP, to the Bridge
- **As registered:**
  - k2 PASS at all 8 (n, s): max 9.5e-11 at n 24 s 3, 7.8e-11 at n 16 s 3, <= 1e-12 elsewhere. k4 PASS at all 8.
  - **FAIL:**
    - k1 at s 0.25, n 12 / 16: 5.8e-12 / 6.1e-12 against 1e-12. It passes at s 3 (1.6e-13 / 2.5e-14).
    - k3 at s 3, n 16 / 24: 1.7e-11 / 5.2e-11 against 1e-11.
    - **k5 (the plant) FAILED to fire:** rel 2.6e-14, ratio 2.6e-4 to tol.
  - ARPACK used 66-116 matvecs per sector at m 32.
  - The near -1 sectors at s 3 differ Krylov - dense by up to 1.1e-6 (n 16) and 2.3e-6 (n 24) absolute. My stated expectation (1e-8 to 4e-7) was low by about 6x.
- **POST-RESULT diagnoses (exp102_g4_K1_diag.py, G4_K1_diag.out; written after the result):**
  - **k5, my design error:** the plant was on the LINEAR coefficient Lam_c, which is about 1e-10 at s 1 against |K| about 1e2 and |Tq| about 3e3 (D2).
    - Consistent with A4.2: the n = 1 single-factor sum is an empty sum. At s 3, Lam is NOT negligible (forcing it to 0 moves Xv by 1.4e-3 abs; D1b), so Lam stays in the code; its analytic value is unverified.
    - A fixed-target plant with no impact prediction is the exact slip the plants-by-impact rule exists for. Mine.
  - **k1:**
    - The dense side is self-consistent at s 0.25 (3e-15), which FALSIFIES my first guess (dense subtraction).
    - The FFT - dense gap there (about 2e-12 abs, |Xv| 0.67) is the SAME size as the linear term's whole contribution at s 0.25 (FFT - FFT(Lam = 0) = 1.5-6.3e-12; D1b). That is a sum of O(|K|) pieces cancelling to about 1e-10, which the two constructions round differently.
    - At s 3, where all terms are large, FFT == dense to 1.8e-14 rel. So no structural matvec error is seen.
    - Grade: the size match is verified; that it is the CAUSE is partially verified.
  - **k3 and the near -1 sectors:**
    - The near -1 factor 1 + lambda_0 is about 5.2e-7 at s 3. Ritz (m 32), Ritz (m 64) and dense eig agree on it to about 3e-13 abs, i.e. u ||X|| (||X|| about 2.5e3) (D3).
    - The resulting log|1 + lambda_0| spread, about 6e-7, is u ||X|| / |1 + lambda_0|: the FLOAT64 FLOOR of the problem, shared by dense, since the rounded I + X matrix carries it too.
    - **This CORRECTS my c1 post-result reading:** slogdet is "exact" only for the rounded float64 matrix. Against the true operator, both slogdet and eig sit on the same u ||X|| / min|1 + lambda| floor (about 5e-7 per sector at s 3).
- **FINDING: a precision horizon (descriptive; unverified beyond s 3).**
  - min|1 + lambda| falls about e^{-2 pi s} (K0) while ||X|| grows. The float64 floor on log|1 + lambda_0| is about 1e-6 at s 3, about 1e-3 at s 4 (extrapolated) and O(1) at s 5. Beyond that the SIGN of 1 + lambda_0 is noise.
  - **Hypothesis (UNVERIFIED):** W1's "genuine negative-det sectors of the FULL g at s >= 7.7" (n 16) are this float64 artifact, not real crossings. That bears directly on the s_max design.
  - Proposed test: build X at one (n 12, s 6-8) node in higher precision (mpmath / flint for K and the inner sum) and read the sign.
  - The weight at s 4 is 1.5e-10, so the floor's impact on C[g] is <= about 1e-8 abs on a per-sector O(1) error. Stated, not measured.
- **Timing probe (descriptive; RAN WITH THE K1 CONTROLS NOT ALL PASSED; no value used; G4_K1_probe.out).**
  - My first loop passed the arguments unsplit (zsh), so 5 tracebacks are kept in the file; no compute ran there.
  - V is now built on the fly (a (c, d) table would be about 35 GiB at L128 W4); the re-smoke is unchanged.
  - Per node, all sectors, m 32:

    | L, W | per node | matvec | RSS |
    |---|---|---|---|
    | L64 W2 | 1.4 min | 0.02 s | 0.11 GiB |
    | L64 W4 | 4.6 min (s 1 and s 3) | 0.07 s | 0.19 GiB |
    | L128 W2 | 25.5 min | 0.18 s | 0.40 GiB |
    | L128 W4 | 99-101 min | 0.70 s | 0.70 GiB |

  - 66-83 ARPACK matvecs per sector.
  - At L64 W4 s 3, F is about -1.6e6 per sector, so W4's near -1 floor must be measured before production.
- **Re-cost (projection from the probe; one process; the pair W2 + W4):**
  - L64: 6.0 min per node, so 14.4 h at 144 nodes (cpts 24 to s 12) or 7.2 h at 72 nodes (to s 3).
  - L128: 125 min per node, so 301 h (144 nodes) or 151 h (72 nodes).
  - The k <-> Ny - k symmetry (unverified) would halve these; 3 processes divide by about 3.
  - So L64 is cheap (hours). L128 at 72 nodes with symmetry is about 75 h, or about 25 h on 3 processes. The 24 -> 48 doubling rule is extra.
  - The s range should follow the precision horizon (s_max about 3-3.5) with a weight bound beyond. That is to be designed, not chosen here.
- **Proposed amendments (need the Bridge's GO; NOT run):**
  - **k1':** FFT == dense to 1e-12 rel at s 1 / 2 / 3, where the matvec is not dominated by the empty linear sum. At s 0.25, report the absolute gap against the linear-term size. Plus a plant that must fire: drop one class pair's Tq; k1' must fail by >= 1e2 x tol.
  - **k3':** m 32 -> 64 at 1e-11 rel for s <= 2. At s 3, against the per-sector computed floor Sum_k u ||X_k|| / min|1 + lambda| (stated before the run).
  - **k5':** plant BY IMPACT on Tq (which carries dB): all class pairs x (1 + 1e-6). Predicted dF / F about 1e-6, so a ratio of about 1e4 to tol; the margin is stated before the run.
  - **k6 (new):** k <-> Ny - k symmetry at n 16 / 24, to 1e-12, before it is used to halve cost.
  - Also an m 32 -> 64 self-check on 3 sectors at L64 and L128 in production (no dense there).

### G4-K.2b K1 amended controls, registered before running (2026-11-30 05:52 IST; Bridge GO with one change and one mechanism)
- **Mechanism (Bridge):** tools/reg_lint.py runs in the commit-msg hook after overclaim_check. A NEW registration section is refused if a tolerance line lacks "derived from:" or a plant line lacks "predicted impact/ratio:".
  - Self-test 5/5 PASS.
  - It fires on the real 05:35 K1 registration (9 hits, including k1, k3, k5).
  - A live commit with a bad section was REFUSED (rc 1; HEAD unchanged).
- **Run order:** PRECHECK first (bounds, floors and plant impacts, printed and committed; NO gate quantity computed; predicted impact/ratio: per plant, in the k1' plant and k5' lines), then CTRL2 (the gates). Grid as before: k1' at n 12 / 16; k2 / k3' / k5' at n 16 / 24; k6 at n 16 / 24.
- **k1' (matvec), s 0.25 STAYS IN THE GATE (Bridge):**
  - At s 1 / 2 / 3: max over sectors and 3 random v of |FFT - dense| / |dense| <= 1e-12 rel.
    - derived from: the measured gap at s 3 (1.8e-14 rel) is u-level, and K0's (c2) trace agreement is <= 1e-14. 1e-12 = about 10^4 u, room for the about 10 cancelling-free rounding stages (inner sum, two convolutions, B1^-1) at the observed scale. Registered 05:35, kept.
  - At s 0.25: |FFT - dense| <= c u |y_abs| + 10 u |Xv| (absolute, per sector and v).
    - derived from: Higham's summation bound gamma_n ~ n u on the linear coefficient Lam_c, a sum of n_p = 4 npt + 2 n_poles pieces (160 + 2 n_poles); plus about log2 N u per FFT convolution, for 2 convolutions (G0 and B1^-1).
    - So c = n_p + 4 log2 N.
    - |y_abs| = | |B1^-1| * Sum_r |U_r| (|G0_{k-r}| * (Lam_abs_r |U_r| |v|)) / Ny |, the same operator with every piece in absolute value (Lam_abs = entrywise Sum |pieces|).
    - The 10 u |Xv| term covers the non-cancelling remainder (quadratic part etc.) at about 10 stages of relative-u rounding.
  - **k1' plant (must fire):** drop the class pair (c, d) whose Tq contribution to |X_k v| is largest (chosen in PRECHECK, by impact).
    - predicted impact/ratio: |Delta| / tol from PRECHECK (Delta = that pair's contribution, computed alone). Must be >= 1e2.
- **k2 (unchanged):** Krylov F (m 32) == dense slogdet F, <= 1e-10 rel.
  - derived from: NOT derived; registered 05:35, before derivations were required; kept unchanged so a passed gate is not loosened.
  - The derived bound 2 floor + tail (below) is printed alongside, descriptive.
- **k3' (Ritz):** |F(m 32) - F(m 64)| <= 2 Sum_k u ||X_k||_2 / min_j |1 + lambda_j| + 2 tail_32 (absolute).
  - derived from: first-order perturbation of log|1 + lambda_0| under an eigenvalue backward error u ||X|| (D3: Ritz and dense agree on 1 + lambda_0 to about u ||X||). Factor 2 for two independent Ritz computations. tail_32 = the dense plain tail beyond m 32 (K1 k4).
  - ||X_k||_2 and the eigenvalues are from dense (PRECHECK).
- **k4 (unchanged):** dense plain tail beyond m 32 <= 1e-11 rel.
  - derived from: NOT derived; registered 05:35, kept unchanged.
- **k5' plant (by impact):** every Tq x (1 + 1e-6) at the (n, s) of largest predicted |dF| / |F|. k2 must FAIL there with residual >= 1e2 x tol, and within a factor 2 of the prediction.
  - predicted impact/ratio: dF = 1e-6 Sum_k Sum_j Re[lambda_j / (1 + lambda_j) - lambda_j], from dense eigenvalues. This takes X -> (1 + 1e-6) X, since Lam is about 1e-10 and Tq carries dB (D2). Ratio = |dF / F| / 1e-10, printed in PRECHECK.
- **k6 (symmetry, before use):** dense |(X_k - X_{Ny-k}) v| <= 2 (c u |y_abs| + 10 u |Xv|), for every k, 3 random v, s 0.25 / 3.
  - derived from: two independently assembled dense sums, each under the k1' bound.
  - Analytically dB_{Ny-k} = dB_k and B1_{Ny-k} = B1_k, because g_p = g_{-p} and the classes are symmetric. So any excess is a construction asymmetry.
- **Pre-run amendment to the k5' placement (after PRECHECK2, before any gate quantity; G4_K1_precheck2.out kept as it was):**
  - PRECHECK2 placed k5' at (24, 3) with a predicted ratio of 6.4e6. There the prediction is dominated by the near -1 eigenvalue: lambda_0 / (1 + lambda_0) is about -2e6. A 1e-6 change in X moves 1 + lambda_0 (about 5e-7) by about 1e-6, past zero. So the first-order prediction is INVALID there.
  - New rule: place k5' at the largest predicted |dF / F| among (n, s) with eps_lin = max_j |1e-6 lambda_j / (1 + lambda_j)| <= 1e-2.
    - derived from: the second-order term is about eps_lin / 2 of the first, so the prediction holds to about 0.5%, well inside the registered factor-2 window.
    - predicted impact/ratio: printed by PRECHECK2b; expected (24, 2) at about 8e4, where eps_lin is about 1e-6 / 2e-4 = 5e-3.

### Record: K1 amended controls (G4-K.2b; G4_K1_ctrl2.out; 2026-11-30 06:02 IST). FOUR REGISTERED FAILS -> STOP, to the Bridge
- **PASS:**
  - k1' at s 1 / 2 / 3 (<= 5.6e-13 rel).
  - **k1' plant fired at ratio 1.5e11, exactly its prediction (1.5e11).**
  - k3' at all 8 (n, s), e.g. s 3: |dF| 1.2e-6 / 2.5e-6 against 6.2e-5 / 1.0e-4. At s 3 the derived floor is about 40-50x the observed difference: loose, stated.
  - **k5' fired at rel 7.97e-6 = 1.00 x its prediction** (ratio to tol 8.0e4).
  - k6 symmetry at <= 3.6e-2 of its bound, so the k <-> Ny - k halving is cleared for use.
  - k2 PASS at s <= 2.
- **FAIL:**
  - k1' at s 0.25, n 12 / 16: gap / derived bound 4.83 / 5.88.
  - k2 at s 3, n 16 / 24: 1.1e-10 / 1.2e-10 against the registered (not derived) 1e-10. The SAME gate passed in the first K1 run at 7.8e-11 / 9.5e-11: ARPACK's random start vector makes it vary run to run.
- **POST-RESULT diagnoses (exp102_g4_K1_diag2.py, G4_K1_diag2.out):**
  - **k1':**
    - My next hypothesis, that the bound omitted B1's conditioning, is FALSIFIED: cond(B1_k) <= 1.8, and the B1^-1 path carries <= 1.2e-15 of the gap.
    - The whole gap is in dB: |dB_FFT - dB_dense| is 1-4e-13 abs, about 5e-12 of |dB v|, amplified about 8x by B1^-1.
    - **D2b (decisive for location):** a dense REFORMULATED dB, built from the same Lam / Tq pieces with no G0 o G0 background, matches the FFT matvec to 4e-17 to 4e-16. It differs from the ORIGINAL dense route (inner - B1) by 1.5-5.6e-13, which is the gap.
    - So the excess is in the original dense construction, i.e. the reference: it sums the O(1) G0 o G0 background over 80 nodes and FFTs it over the sector axis before subtracting B1. My derived bound covered only the linear-term pieces. Location verified (D2b); the exact rounding mechanism unverified.
    - Caveat: D2b checks FFT arithmetic against the same pieces. The decomposition algebra is checked by k1' at s >= 1 and by both plants.
  - **k2 at s 3:** it sits on the float64 floor. The derived 2 floor + tail is 1.6e-9 / 1.7e-9 rel, 15x the registered 1e-10. Fix for reproducibility: a SEEDED ARPACK start vector (v0) from now on.
- **Status:** K1 as a gate is FAILED as registered (4 of 31). Every FAIL has a located cause, and no FFT / Krylov defect is seen. The route's correctness rests on k1' at s >= 1, k2 at s <= 2, k3', both plants firing at 1.00 x prediction, and D2b.

### G4-K.2c k1'' and the HP sign test, registered before running (2026-11-30 06:07 IST; Bridge rulings on CTRL2)
- **Bridge rulings recorded:**
  - K1: take (c). k2 at s 3: the CTRL2 FAIL stays verbatim. FROM NOW ON the s 3 gate uses the derived 2 floor + tail (1.6e-9 / 1.7e-9 rel at n 16 / 24) with a seeded ARPACK start; labelled post-result.
    - derived from: PRECHECK2 k3 floors (u ||X_k||_2 / min|1 + lambda|) plus the dense tail beyond m 32.
  - The HP sign test gets a third outcome, INDETERMINATE.
- **The HP reference (scripts/exp102_hp.py):** the ORIGINAL dense formula of sigma3d.Strip3D.inner, i.e. Sum_nodes 2ww Sum_p G^{a1}_p o G^{a2}_{k-p} + pole tails, / Ny, minus B1 = (2/Ny) Sum_p G0_p o G0_{k-p}.
  - Evaluated entrywise in arb (python-flint) at 300 bits, with NO use of the Lam / Tq decomposition.
  - Inputs in arb: the G0 kernel by its momentum sum; M and A; K = C (I + M C)^-1; poles refined by Newton on det(I + M C(z)); residues by the production contour (same radius rule, 32 points).
  - The float64 Gauss nodes and weights are taken EXACTLY, so the discretised operator is the production one and only arithmetic differs.
- **k1'' (gate):** at n 12 W2, s 0.25, all sectors, the same 3 vrand v as CTRL2: |FFT(float64) X_k v - HP X_k v| <= c u |y_abs| + 10 u |Xv| (absolute; the values in G4_K1_precheck2.json).
  - derived from: G4-K.2b's k1' bound (Higham gamma_n on Lam's n_p pieces, plus 4 log2 N u for the 2 FFT convolutions, plus 10 u |Xv| for the remainder).
  - The HP reference's own error at 300 bits is about 2^-300 x Sum|terms|, i.e. 1e-88, negligible.
  - n 16 follows if the n 12 wall time x (16/12)^6 is under 2 h.
  - **k1'' plant (must fire):** FFT side, Lam_1 += 100 c u Lam_abs_1 (entrywise). Gate at sector k 1, v0; must fire at >= 10 and >= 0.5 x predicted.
    - predicted impact/ratio: |Delta X v| / bound from the FFT alone (PRECHECK3, before the gate).
  - **HP reference self-check (known answer):** HP vs FFT at n 12, s 1: <= 1e-12 rel.
    - derived from: the k1' s >= 1 registered tolerance, which the FFT passed against float64 dense at <= 3.6e-13. An HP reference that is wrong by more than that fails.
- **HP sign test (reading):** n 12 W2 at s 7.0 (float64 flags sectors 0 / 1 / 11) and s 8.0 (flags sector 0) (G4_hpsign_scan.out). HP original route at 300 and 600 bits; d_k = det(B1_k + dB_k) / det(B1_k) via acb_mat.det.
  - **ARTIFACT:** for every flagged (s, k), Re d_k is certified > 0 (ball excludes 0) at 300 AND 600 bits.
  - **REAL:** for some flagged (s, k), Re d_k is certified < 0 at 300 and 600 bits.
  - **INDETERMINATE:** a 300-bit ball contains 0, or a sign changes from 300 to 600 bits.
  - Mixed outcomes are reported per sector. The unflagged sectors' HP signs are descriptive.
  - Known-answer control: at s 1 the HP F = Sum_k (log|d_k| - Re Tr X_k) == float64 dense F to 1e-10 rel.
    - derived from: the dense reference's dB relative gap, about 5e-12 (D2), x 1 / min|1 + lambda| (about 20 at s 1) = 1e-10.
- **Cost (measured on a smoke run first):** about 2.4e8 entrywise acb products per s at n 12. Estimate 10-20 min per (s, precision).
- **Pre-gate amendment, G4-K.2c (2026-11-30 06:09 IST; after a SMOKE at n 6 / 8, s 1 only, which is not a registered grid point; the n 12 / 16 gate values are unseen):**
  - Smoke result, disclosed:
    - With HP-refined poles and HP contour residues: |FFT - HP| = 1-2.5e-12 and |dense - HP| = 1e-13 to 4.5e-12 (|dB v| about 2-4).
    - With the PRODUCTION float64 s_j and residues taken exactly as inputs: |FFT - HP| = 1.7-3.3e-15 (u-level) and |dense - HP| = 0.6-2.1e-12.
  - Reading:
    - The original dense formula's DATA include the float64 residues (sigma3d inner uses sp.Rp / sp.Rm). Those residues carry about 1e-12 abs on dB at s 1, an INPUT floor of the production operator shared by every float64 route.
    - So "the original route in HP" (Bridge c) takes the production residues as data, and only the arithmetic changes.
  - **Amendment:**
    - k1'' and its known-answer control use residues = 'f64' (production s_j, Rp, Rm exact; G0, M and K in arb).
    - The 'hp' residue variant is DESCRIPTIVE: it measures the residue-input floor at s 0.25 / 1 at n 12.
    - The HP sign test: the primary reading on 'f64' (the production operator, arithmetic only changes); 'hp' reported alongside. If they disagree on a flagged sector, that sector is INDETERMINATE (input-dependent).
    - The known-answer control (k1'' at s 1, <= 1e-12 rel) is unchanged.
      - derived from: the k1' s >= 1 registered tolerance; the smoke's u-level agreement is not used to tighten it.
  - **Cost from the smoke:** n 8 = 7.3 s per s at 300 bits, so n 12 is about 1 min and n 16 about 4 min (x n^5). n 16 is affordable and is included in k1''.
- **Pre-gate amendment 2 (the k1'' plant scale; PRE3, before any gate value):**
  - At 100 c u Lam_abs_1 the predicted ratio is 9.04 (G4_K1pp_pre3_x100.out, kept), below the registered firing threshold of 10. The plant could not have passed even with working code, which is the pre-check's purpose.
  - The scale is now 1000 c u Lam_abs_1.
    - predicted impact/ratio: printed in G4_K1pp_pre3.out (linear in the scale, so about 90). Thresholds unchanged: >= 10 and >= 0.5 x predicted.

### Record: launch guard installed (fleet launch rule, Bridge 2026-11-30)
- tools/guarded_launch.sh refuses to start unless HEAD == the named hash, and the run files plus every top-level code file in scripts/ and tools/ are tracked and clean. It logs OK / REFUSED to tools/launch_guard.log, then execs. Self-test tools/guarded_launch_selftest.sh: 9/9, 8 of them must-refuse.
- Written here, not copied: I do not open sister working trees.
- **My own slip of the same kind tonight:** the k1'' run (34acf66) was chained after the commit with "; (time ...)". The commit succeeded, so it ran on committed code, but by luck of the chain, not by a guard.
- **Found while installing:** scripts/exp102_g1r3.py, the runner of the RECORDED G1 run 3 (A4e), was never committed. It is committed now, unchanged from disk (mtime 2026-11-29 16:32). Its result commits did not carry it. A reproducibility gap, mine.
- All new launches go through the guard. The running n = 32 K0 waiting launcher (pid 25624) is NOT edited while it runs.

### Record: k1'' (G4_K1pp.out; 2026-11-30 06:25 IST). ALL PASS -> K1 ACCEPTED per the Bridge's ruling (c)
- Known-answer: n 12, s 1, FFT == HP original route, max 1.7e-15 rel (tol 1e-12).
- **Gate:** at s 0.25, max gap / derived bound = 5.8e-3 (n 12) and 3.1e-3 (n 16). So the FFT matvec sits about 170-320x inside its derived bound against the independent original formula at 300 bits.
- Plant: fired at ratio 90.38 = its prediction (90.38).
- **The CTRL2 k1' s 0.25 FAIL stays recorded verbatim.** It is now MEASURED to be the float64 dense reference's own floor (background cancellation): FFT vs HP 5.8e-3 x bound, float64 dense vs FFT 4.8-5.9 x bound.
- Descriptive, the residue-input floor (production float64 contour residues vs HP residues, on dB): 1.9e-12 rel (s 0.25) and 3.4e-13 rel (s 1) at n 12. This is an input floor of the production operator, shared by every float64 route. Its impact on G4 (2e-4) is negligible; stated, not propagated.
- Wall: n 12 at about 74 s per s; n 16 at 382 s (300 bits).
- **Scope (Bridge):** because the float64 residues are taken as DATA, k1'' checks the FFT and dense algebra DOWNSTREAM of the residues, not the residues themselves. The residues' correctness rests on the t0 contour checks (A6.4 and the radius sweeps).
- **K1 status:** accepted. Carried forward:
  - the s 3 k2 gate uses the derived 2 floor + tail with a seeded ARPACK start (post-result, Bridge);
  - k6 symmetry is cleared;
  - production self-check: m 32 -> 64 on 3 sectors at L64 and L128.

### Record: HP sign test (G4_hpsign.out, G4_hpsign_scan.out; 2026-11-30 06:34 IST). READING: ARTIFACT
- Known-answer: n 12, s 1, HP F == float64 dense F to 1.8e-13 rel (tol 1e-10): PASS.
- **Flagged (s, k):** (7, 0), (7, 1), (7, 11), (8, 0). In every one, Re det(I + X_k) is certified POSITIVE at 300 AND 600 bits, with the HP-residue variant the same. So the reading is **ARTIFACT**.
- **ALL sectors** (descriptive) are positive. det(I + X_k) is 3.2e-30 to 9.0e-28 at s 7 and 1.6e-36 to 1.7e-34 at s 8; the balls are 1e-88 or tighter at 300 bits.
- So det(I + X) is positive but exponentially small. It falls about x 2e-6 per unit s (s 7 -> 8), about e^{-4 pi}. Float64 cannot resolve it (u ||X|| about 2.3e-12), so its SIGN and log|det| are noise there.
- **Correction to W1 (2026-11-30, G4 prep):** W1's "genuine negative-det sectors of the FULL g at s >= 7.7 (n 16)" were float64 ARTIFACTS, not real crossings.
  - Verified at n 12 (s 7 and 8, every flagged sector, 300 / 600 bits, both residue inputs).
  - At n 16 this is by extension, unverified by HP. The float64 scan there shows the same min|1 + lambda| (1e-16 to 2e-22) far below u ||X||.
- **Consequence for s_max:** there are no real crossings to stay below (on this evidence). The binding limit is float64 RESOLUTION: per-sector log|det| error about u ||X|| / min|1 + lambda|, about 1e-6 at s 3, about 1e-3 at s 4 (extrapolated), O(1) by s about 5.
  - So s_max follows the precision horizon. Beyond it, either a weight bound or HP evaluation (HP n 12 costs about 90 s per s at 300 bits).

### Record: G1 run 3 runner identity (Bridge follow-up), 2026-11-30 06:40 IST
- No script hash or mtime is recorded in G1 run 3's logs or JSON. The mtimes are consistent: exp102_g1r3.py was last modified 2026-11-29 16:32:57, and the run's outputs were written 16:43-16:46 (result commit 63efdba 16:46).
- **Rerun through the launch guard at 2b48fed** (tools/launch_guard.log: 3 OK lines, 06:24:54 / 06:32:17 / 06:40:18; 1 process, 1 BLAS thread, nice 10). The originals were moved to exp081d_results/exp102/g1r3_orig_20261129/ with SHA256_orig.txt.
- **n_0_66.json, n_66_120.json and G1r3.json are BITWISE IDENTICAL** to the originals. C[Tr M] = 14.548157507589325, e 5.495e-6 -> FAIL as before (this was the G1 run 3 FAIL later resolved by A4h(e)).
- Grade: VERIFIED that the committed runner reproduces the recorded G1 run 3 outputs bit for bit. That is stronger than a matching mtime, though strictly it shows equivalence of output, not identity of the file.

### Record: G4-K root scans (G4K_rootscan.out, G4K_rootverify.out; A6.1). L 48 W 4 EXCLUDED
- PTorus L 48 / 64 / 96 / 128 at W 2 / 4. Controls: must-fire T12W4 fires (sector 0, 0.5527); clean T12W2 clean.
- L 64 / 96 / 128 are clean at both W. L 48 W 2 is clean.
- **L 48 W 4:** a paired sector-0 candidate at s 1.7037. The 50-digit |K| test gives ratio 9.17 (genuine control 9.36, no-root control 0.95), |K| 6.7e10. A GENUINE on-line pole, so L 48 W 4 is EXCLUDED, and with it the W pair at n 48.
- Gate-meaning option (iii) becomes n 64 / 96 / 128. L 64 / 128 repeat A6.2 unchanged.

### G4-K.3 s_max and the float-floor error bar, registered before any G4-K production value (2026-11-30 06:52 IST)
- **Design probe (descriptive, seen before this registration; G4K_smax_probe.out; L 64, sectors 0 / 1 / 16):**
  - Per sector, F at s 3 / 6 / 9 / 12: W2 -4.3e3 / -4.5e3 / -5.0e3 / -4.7e3 (saturated); W4 -1.6e6 / -2.9e13 / -2.2e17 / -2.4e17.
  - The C-weighted node size w F_0 Ny: W2 -2.2e-2 / -1.5e-10 / -1e-18 / -7e-27; W4 -8.4 / -1.0 / -5.0e-5 / -3.5e-13.
  - **At W4 the region s 3-9 carries O(1) weight**, so s_max CANNOT follow the precision horizon (3-4). The float-floor error is suppressed by the weight instead.
  - m 32 -> 64 drift: W2 about 1e-6 at s 3 and O(1) at s >= 6; W4 2-4e-3 at s 3 and about 1e2 at s >= 9 (on F about 2e17, i.e. 1e-15 rel). At W4 s >= 9, min|1 + lambda| is about 26: no near -1 eigenvalue there. Instead, every |lambda| <= u ||X|| (about 15) is noise.
  - ARPACK used 66-305 matvecs per sector (more at large s).
- **s_max (fixed now):** the A4d extended C-line SEG_EXT with A4d's tail rule (exp102_core.cline_adaptive), per (L, W), at the G4 cpts. Panels are added until the last panel's |contribution| <= tol x |running total|.
  - derived from: A4d's registered tail rule, used unchanged for C[Tr M] in G1 / G2. Its tol of 1e-9 is 1/2000 of the 2e-6 budget below.
  - **Correction (mine, before commit):** cline_adaptive always computes ALL of SEG_EXT (panels to s 28) and only EXTENDS beyond it. So s_max >= 28 by construction, and every row has 10 panels (240 nodes at cpts 24). The probe says the weight is negligible beyond about 6 (W2) and about 16 (W4).
  - A truncated line (W2 to 9, W4 to 16, with the A4d remainder bound) would cut about 30-60% of the nodes. That is a COST OPTION for Sumit, NOT registered.
- **Float-floor error bar (per node and sector, over its m Ritz values):** E_k = Sum_j e_j, with e_j = u ||X|| / |1 + lambda_j| when that is <= 0.1, else e_j = |ln(u ||X||)| + 20 s.
  - derived from: first-order eigenvalue perturbation under backward error u ||X|| (D3: Ritz and dense agree to about u ||X||) in the linear regime. In the log regime, a cap: the computed |1 + lambda| is O(u ||X||), so its log is within |ln(u ||X||)|, and the true |log|1 + lambda|| is <= 20 s, twice the HP n 12 observation |log det(I + X_k)| <= 10.3 s at s 7 / 8 (unverified at other geometries; weight-suppressed).
  - ||X|| is proxied by max|lambda| from Ritz. Dense calibration (n 16 / 24) is about 1. Stated, unverified at L 64 / 128.
- **Pass criterion (per W):** E_float = 1/2 Sum_nodes w Sum_k E_k, plus the tail-rule remainder, <= 2e-6 |R2(W)|.
  - derived from: 1% of the A4d decision bound (2e-4 rel). The dk amplification caveat (W2 notes) stands.
- **Production self-check (k3-type):** m 32 -> 64 on sectors 0 / 1 / Ny/4 at s 3 / 6 / 9 (and the last panel's node), at L 64 and L 128, both W. |F64 - F32| <= E_k(64) + E_k(32).
  - derived from: two computations, each under the E_k model above.
- **Seeded ARPACK start vector** (v0 = vrand of the node), as ruled post-CTRL2.

## G4-K packet for Sumit (via the Bridge), 2026-11-30 06:53 IST. Prep only; nothing launched
- **Where G4 stands:**
  - The windowed G4 was not launchable (W1 / W2: window error and window-defect negative dets).
  - The full-torus Krylov route replaces it:
    - K0: about 12 eigenvalues per sector, flat in n;
    - K1: ACCEPTED (k1'' vs the original formula at 300 bits);
    - k6 symmetry: halves the cost;
    - HP sign test: no real det crossings (ARTIFACT);
    - root scans: L 64 / 96 / 128 clean, L 48 W4 excluded;
    - s_max: the A4d line and tail rule (W4's weight is O(1) to s about 9).
- **Re-cost (measured node times at 66 matvecs, x 1.7 for large-s matvec counts, x 33/64 for the k <-> Ny - k halving; single-process hours, both W):**

  | Line, cpts | L64 | L96 | L128 | (i) 64 + 128, 3 procs | (iii) + 96, 3 procs |
  |---|---|---|---|---|---|
  | A4d (240 / 240), cpts 24 | 21 h | 125 h | 440 h | 6.4 d | 8.1 d |
  | Truncated (W2 to 9, W4 to 16), cpts 24 | 14 h | 82 h | 290 h | 4.2 d | 5.4 d |
  | A4d, cpts 12 | | | | 3.2 d | 4.1 d |
  | Truncated, cpts 12 | | | | 2.1 d | 2.7 d |

  - L 96 node times are interpolated (exponents 4.2 / 4.4 from L 64 -> 128); L128 W4 is about 75% of every option.
  - The 24 -> 48 doubling on the L 64 row adds about 1-2 d of single-process time (about 0.4-0.6 d on 3 processes).
  - 3 processes need load < 8. With 2 processes, multiply by 1.5.
  - RAM <= 0.7 GiB per process. Mac only, no cloud need; the Air stays reserved.
- **Decisions for Sumit:**
  - **(1) Gate meaning (no window, so no R-ladder):**
    - (i) n 64 -> 128 with the 0.05 / 0.25 bands, no "shrinking" clause;
    - (ii) dyadic 64 / 128 / 256: L256 is about 20x L128, out of reach;
    - (iii) n 64 / 96 / 128 with an A3-style ratio rule, now root-clean.
    - **Recommend (iii):** three points give the shrinking test, for about +1.2 d.
  - **(2) The line:** A4d unchanged vs truncated (W2 to 9, W4 to 16, with the A4d remainder bound per row). The probe's weighted node size at s 12 W4 is 3.5e-13. Recommend truncated (-35%).
  - **(3) cpts:** 24 with the 48 doubling on L 64 (Bridge rule) vs 12 with a 24 doubling. Recommend 24.
  - **Recommended configuration:** (iii) + truncated + cpts 24 = about 5.4 d on 3 processes, plus about 0.4 d of doubling, i.e. about 8.7 d on 2 processes. That is over 3 days, so it is Sumit's call.
  - **A common first step under any choice:** the L 64 row (both W, truncated, cpts 24, about 14 h). It is in every option and gives a 25% check-in on real node times. Over 12 h, so the Bridge's word.
- **Value-gate items:**
  - **Why it matters:** G4 is the last gate. With G1-G3 in, PROCEED makes dk(2, 4) at k = 1 the first IR-convergent full O(N^0) number in this formulation (A1.5 PASS). PARK means the derivation or the far-field claim is wrong.
  - **Outside view:** this programme's long estimates have slipped 2-5x. Today's node times are measured but at s <= 3 and 3 sectors per node; the large-s matvec factor (1.7) comes from 3 sectors at L 64.
  - **Premortem, most likely first:**
    - (1) L128 W4 node time > 1.5x the projection (matvec counts up to 305 at large s);
    - (2) the R2 n-sequence is non-monotone (INCONCLUSIVE);
    - (3) the float-floor model's ||X|| proxy is off at L128 (weight-suppressed; the self-check catches it);
    - (4) **R2 = 1/2 C[g - Tr M] uses Fable's sum rule C[Tr M] = -2 Term B.** It is verified matrix-level only on the Dirichlet box B0W4 (7.5e-11). G2 W4 at L64 is a narrow PASS of a DIFFERENT identity (A_trace + Term B vs t0 + T_sad - Y_A), not robust to the t0 residue radius.
      - **No K control can catch a sum-rule failure.** Every K control checks g - Tr M against itself (FFT vs dense vs HP) and never compares it with Term B.
      - **What WOULD catch it, cheaply:** compute BOTH sides on the production torus. C[Tr M] is exact through A8's first-order tau tensors (no Krylov); Term B is A8's TB_node on the same line. The residual |1/2 C[Tr M] / Ny + Term B| directly tests the step at L 64 W2 / W4. Equivalently, it is the difference between R2 = Term B + 1/2 C[g] and R2 = 1/2 C[g - Tr M].
      - The dense n 12 / 16 W4 check suggested is NOT available: both tori have genuine on-line poles (A6: T12W4 sector 0 at 0.5527; n 16 W4, A6.3).
      - **Registered as control SR (G4-K.4)** and run BEFORE the L64 row: about 1 h, 1 process. Both R2 forms are recorded in production.
      - **UPDATE: VERIFIED by the clean SRc gate (G4-K.4b):** 1/2 C[Tr M] + Term B = 0 to 9.3e-10 (W2) and 2.25e-10 (W4) at L64, cpts 24, converged inner; the plant fired at 1.00 x its prediction. L96 / L128 run SRc before their rows.
    - (5) RAM: safe.
  - **Pause (never kill)** at:
    - any control FAIL (production self-check, the E_float criterion);
    - a non-finite F;
    - ARPACK non-convergence;
    - node times > 1.5x the projection at the 25% check-in.
    - Stop date: launch + 1.5 x the projected wall.
  - **25% check-in:** node times against the projection, per-panel R2 parts, the self-check and E_float, after 25% of the first row's nodes.
- **Open, carried:**
  - n = 32 K0 is waiting for memory (pid 25624).
  - The ||X|| proxy calibration at L 64 / 128.
  - The residues are data (their correctness rests on the t0 contour checks).
  - The dk amplification caveat on the 2e-6 budget.

### G4-K.4 Control SR: Fable's sum rule on the production torus, registered before running (2026-11-30 06:56 IST; Bridge request on premortem item 4)
- **Object:**
  - TrM(beta) = Sum_k Tr(B1_k^-1 dB_k), exact on the periodic L x L torus through A8's LR tau tensors (exp102_g2w.LR). No Krylov, no window.
  - Main term: (1/Ny) Sum_nodes 2ww Sum_{cp,cq} tau(cp, cq, K1 = K_cp(a1), K2 = K_cq(a2), const = False). The G0 o G0 constant cancels B1 analytically.
  - Pole tails: (1/Ny) Sum_cp Sum_j 4 f_j Sum_cq [tau(R1 = Rp_j, K2 = K_cq(beta - i s_j)) - tau(R1 = Rm_j, K2 = K_cq(beta + i s_j))].
  - Same nodes, weights and production residues as sigma3d inner.
- **SR0 (known answer):** LR TrM == dense Sum_k Re Tr X_k at n 12 W2, s 1 and 3, <= 1e-12 rel.
  - derived from: the k1' s >= 1 registered tolerance (the trace is linear in dB; FFT vs dense at s >= 1 <= 5.6e-13).
- **SR (gate):** at L 64, W2 and W4, e_SR = |1/2 C[TrM / Ny] + C[TB_node]| / |C[TB_node]| <= 1e-8 at cpts 24 AND 48. Both C-lines use exp102_core.cline_adaptive (SEG_EXT, A4d tail rule), as A8 did for Term B.
  - derived from: the A1.3 identity tolerance (a numerics floor). G1's matrix-level sum rule met 7.5e-11 at B0W4 after the cpts doubling; A8's Term B cpts 24 -> 48 drift is 2.5e-10 rel at L64 W4.
  - If SR FAILS at W4: STOP, the L64 row does not launch, report. R2 would then rest on Term B + 1/2 C[g] only, and the sum-rule question reopens at the periodic torus.
- **SR plant (must fire):** C[TB_node] x (1 + 1e-5) at W4 cpts 24. e_SR must be >= 1e2 x tol and within x2 of the prediction.
  - predicted impact/ratio: e_planted is about 1e-5 when the unplanted e_SR << 1e-5, so a ratio of 1e3 to tol. Exact by construction: the plant scales one side.
  - Pre-run fix: at 1e-6 the prediction would have equalled the firing threshold.
- **Cost:** TrM_node about 2-5 s per s at L64 (80 nodes x 33^2 class-pair contractions). cline_adaptive at cpts 24 + 48 is about 720 nodes, so about 1 h on 1 process (measured on the n 12 control first).

### G4-K.5 The L64 production row: value gate, written before launch (2026-11-30 06:59 IST; Bridge GO on its word)
- **What:** scripts/exp102_g4k_row.py RUN 64 W <seg> at cpts 24, 1 process, through the launch guard.
  - W2 on the truncated line (0, 0.5, 1.5, 3, 6, 9), 120 nodes, then W4 on (0, 0.5, 1.5, 3, 6, 9, 12, 16), 168 nodes.
  - One JSON per node. The nodes are the first panels of SEG_EXT, so the row extends to the A4d line by adding panels; nothing is redone.
  - Both R2 forms are recorded (1/2 C[g - Tr M], and Term B + 1/2 C[g]). The G4-K.3 floor E_k and the self-check run per node; ARPACK v0 is seeded.
- **Why it matters:** the L64 row is in every G4-K option. It measures the real node times that the 5-9 d decision rests on, and gives the first full-torus R2 at production size.
- **Projection:** 1.24 min per node at W2 and 4.07 min at W4, so about 2.5 h + 11.4 h = about 14 h.
- **25% check-in at about 3.5 h:** node times against projection, RSS, ARPACK failures, self-check ratios. Report to the Bridge.
- **Pause, never kill:** the runner writes PAUSE_<L>_<W>.txt and exits at a node boundary on a self-check FAIL, a non-finite F, or an ARPACK failure. At the check-in, a node-time ratio > 1.5x pauses the row (between nodes, resumable).
- **Stop date (pause-only):** launch + 21 h.
- **Pre-condition:** control SR (G4-K.4) PASSES at L64. If it fails, the row does not launch.
- **Reading at the end (READ):** both R2 forms per W, their difference (the sum-rule residual on this line), and the G4-K.3 criterion E_float + remainder <= 2e-6 |R2| (the remainder proxy is the last panel, as A4d's error bar). Descriptive until Sumit fixes the gate meaning.
  - derived from: G4-K.3 (1% of the A4d decision bound 2e-4).

### Record: control SR at L64 (G4K_SR_L64.out/.json, G4K_SR_diag.out; 2026-11-30 07:58 IST). FAILED AS REGISTERED -> STOP; the row NOT launched
- **As registered:** e_SR = 0.984 at W2 and W4, cpts 24 and 48 (all FAIL). The plant also FAILED (e 0.984, not about 1e-5).
- **POST-RESULT diagnosis (1), the normalisation, my bug:** -C[TB] / (1/2 C[TrM/Ny]) = 64.000000 (W2) and 64.000719 (W4), and Ny = 64.
  - TrM_node returns the UNnormalised Sum_k Tr X_k (SR0 verified that against dense). A8's TB_node is already per Ny. So the registered comparison's "/Ny" was one too many; the right form is 1/2 C[TrM] + C[TB] = 0.
  - Without it: W2 at 4.99e-11 (closes), W4 at 1.12e-5 (does NOT close; stable cpts 24 -> 48).
- **POST-RESULT diagnosis (2), W4 is the inner quadrature:**
  - TrM with the ORIGINAL straight-path inner (npt 40, every s) against production's converged inner_path (h 0.125 to s 12, as G1 run 3 / A4e) differs at L64 W4 by 2.0e-7 / 5.3e-5 / 4.0e-5 / 1.1e-3 rel at s 1.5 / 3 / 6 / 9.
  - With the converged path, **1/2 C[TrM] = +33.00065351187 vs -C[TB] = +33.00065351928: 2.25e-10 at W4** (cpts 24, s_max 28; 36 min).
  - **So Fable's sum rule HOLDS on the production torus at L64, W2 (5e-11) and W4 (2.3e-10).** Grade: verified post-result, with the normalisation corrected and the converged inner.
- **Consequence for the K route (a defect found BEFORE production):** KT.set_beta used the same npt-40 straight path at every s, so the Krylov F at W4, s >= 1.5, carried 5e-5 to 1e-3 rel quadrature error.
  - K0 / K1 never saw it: every K control compared against a dense inner on the SAME npt-40 path, so each checked consistency, not quadrature convergence. A check that could not fire for this defect; mine.
  - Fix (G4-K.6): the production nodes (original npt 40 for s < 1.5, inner_path beyond), plus a matvec control against dense inner_path.
- The L64 row stays unlaunched until G4-K.6 passes and the Bridge rules.

### G4-K.6 Converged inner path in the K route, registered before running
- KT.set_beta(beta, path=True) takes its (a1, a2, ww) nodes from exp102_core.inner_path's legs: Gauss sub-panels of length <= h, 10 points, h 0.125 for s <= 12 and 0.5 beyond. Below s 1.5 it keeps the original npt 40, exactly as G1 run 3. The pole tails are unchanged.
- TrM in the row uses the same nodes (the diagnostic's TrM_conv).
- **k1p (gate):** at n 12, W2 and W4, s 3 and 6, all sectors, 3 vrand v: FFT X_k v (path) == dense X_k v built from exp102_core.inner_path(dense PTorus, h 0.125, 10) - B1, <= 1e-12 rel.
  - derived from: the k1' s >= 1 registered tolerance (FFT vs dense <= 5.6e-13 there). n 12 W4's on-line pole (s 0.5527) does not enter a matvec at s 3 / 6.
- **k1p plant (must fire):** drop the class pair with the largest Tq contribution at n 12 W4, s 3, k 1, v0.
  - predicted impact/ratio: |Delta X v| / (1e-12 |X v|), from the FFT alone, printed before the gate in the same run. It must be >= 1e2.
- **Path-vs-npt40 effect (descriptive):** |F(path) - F(npt 40)| / |F| at L64 W4, s 3, sector 0.

### Record: k1p (G4K_k1p.out, G4K_k1p_diag.out; 2026-11-30 08:00 IST). W4 FAILED as registered -> STOP; cause located
- **As registered:**
  - W2 PASS (1.6e-13 at s 3 and 6).
  - **W4 FAIL: 1.7e-10 (s 3) and 1.3e-8 (s 6) against 1e-12.** This is the FIRST W4 matvec test of any K control: K1, k1', k1'' and K0 all ran at W2. A coverage gap of mine; the 1e-12 was derived from W2 evidence only.
  - The plant fired at 2.4e11, equal to its prediction.
  - Descriptive: L64 W4 s 3 sector 0, F(npt 40) vs F(path) differs by 2.9e-6 rel.
- **POST-RESULT diagnosis:**
  - M (the cut block) differs between dense pinv and the FFT kernel by 6e-16 to 1.6e-15.
  - Over the path nodes, K_dense vs K_fft differs by up to 9.7e-11, at a = 0.25 + 2.77i (class 1), where cond(C^-1 + M) = 2.5e6.
  - **DECISIVE:** the dense reference rebuilt from the FFT kernel's G0 / A / M (same residues) matches the FFT matvec to 3.3e-15 / 2.7e-15 at s 3 / 6.
  - So the W4 gap is INPUT sensitivity: float64 rounding of M, amplified by K's conditioning on the inner_path legs. It is shared by every float64 route (production dense included). No FFT / Krylov defect.
  - Grade: verified (decisive test).
- **Consequence:** the W4 production operator carries an input floor of about 1e-10 (s 3) to 1e-8 (s 6) relative on X. The G4-K.3 error bar has NO term for it.
  - Proposal (for the Bridge): E_input per row, measured by re-running a few nodes with M perturbed by random relative 2u, and added to the 2e-6 |R2| criterion.
  - Rough size: 1e-8 x a weighted |F| of order 1 at W4 s 3-6, i.e. about 1e-8, against 2e-6 |R2|. Comfortable if R2 is O(1) (estimate, unverified).

### Record: Bridge rulings on SR / k1p (2026-11-30 08:03 IST)
- **(a) k1p ACCEPTED** on the decisive test. The W4 FAIL stays verbatim, labelled "input floor: float64 M rounding x cond(C^-1 + M) about 2.5e6".
  - Scope: k1p verifies the arithmetic DOWNSTREAM of M, not M's own rounding; that part is E_input's (G4-K.7).
- (b) E_input is registered below. (c) SR is re-registered and re-run CLEANLY (G4-K.4b); the post-result closures (5e-11 / 2.25e-10) are a diagnosis, and the clean run is the gate. (d) The L64 row follows after the clean SR passes, on the Bridge's word.
- **Mechanism:** reg_lint now requires a "Control coverage" table in every PRODUCTION registration. Any blank / "-" cell needs a "gap:" line. Self-test 9/9.
- **Descriptive (G4K_rootscan_smallW4.out, G4K_sector0_W4_roots.out):** every small W4 torus has a sector-0 on-line root, at s 0.55 / 0.82 / 1.00 / 1.11 / 1.19 for L 12-28, then 1.26 (L32) and 1.70 (L48).
  - Between L48 and L56 the root pair passes through z = 0 / infinity and becomes POSITIVE real (z about 1e-4 to 3e-4 for L 56-128): an ordinary boundary pole at Re a = 0, handled by the production pole tails.
  - So L 64 / 96 / 128 W4 are genuinely free of on-line poles.
  - Small W4 tori are excluded for C-line objects, but NODE-level checks there are fine at s away from their pole. That makes the W4 gap fillable (k2w below).

### G4-K.4b Clean SR + W4 node-level controls, registered before running (controls before the L64 row; Bridge rulings c, coverage)
- **SRc (gate):** at L64, W2 and W4, cpts 24: e = |1/2 C[TrM] + C[TB_node]| / |C[TB_node]| <= 1e-8.
  - TrM = Sum_k Tr(B1_k^-1 dB_k) unnormalised (SR0-verified against dense), on production's converged inner (TrM_conv: npt 40 below s 1.5, inner_path h 0.125 / 0.5 beyond). TB_node is A8's. Both C-lines use cline_adaptive (SEG_EXT, A4d tail rule).
  - derived from: the A1.3 identity tolerance (numerics floor). The post-result closures are NOT used to tighten it.
  - **SRc plant (must fire):** C[TB_node] x (1 + 1e-5) at W4. e must be >= 1e2 x tol and within x2 of the prediction.
    - predicted impact/ratio: e = 1e-5 by construction (one side scaled), ratio 1e3 to tol.
- **k2w / k3w / k6w (W4 node-level; fill the coverage gap):** dense n 16 and n 24, W4, built from the FFT kernel's G0 / A / M with production residues (the k1p decisive construction) on production's inner nodes, at s 0.25 / 2 / 3. These sit >= 0.57 from the sector-0 on-line roots (0.82 / 1.11).
  - **k2w:** |F_Krylov(m 32, path, seeded v0) - F_dense(slogdet - Re Tr X)| <= 2 Sum_k E_k + 2 tail_32 (absolute).
    - derived from: G4-K.3's per-Ritz-value E_k model (dense eigenvalues) plus the dense plain tail beyond m 32 (K1 k4).
  - **k3w:** |F(m 64) - F(m 32)| <= E(64) + E(32), per (n, s).
    - derived from: G4-K.3, two computations.
  - **k6w:** dense |(X_k - X_{Ny-k}) v| <= 2 x the k1' bound (c u |y_abs| + 10 u |Xv|) for every k, v0, at s 2.
    - derived from: G4-K.2b k6 (two independently assembled dense sums).
  - **k2w plant (must fire):** every Tq x (1 + 1e-6) at the (n, s) of largest predicted |dF / F| with eps_lin <= 1e-2 (k5' rule). k2w must fire at >= 1e2 x its tol, within x2 of the prediction.
    - derived from: the k5' rule (G4-K.2b pre-run amendment): the second-order term is about eps_lin / 2, so eps_lin <= 1e-2 keeps the prediction to about 0.5%.
    - predicted impact/ratio: dF = 1e-6 Sum Re[lambda / (1 + lambda) - lambda] from the dense eigenvalues, printed before the gate in the same run.
- **Cost:** SRc about 40 min (W4 path about 36 min), k2w about 15 min. 1 process, through the guard.

### G4-K.7 E_input (Bridge ruling b), registered before running
- **Node choice by rule, per row (L, W, line):** for each C-line node s, kappa(s) = max over that node's production inner nodes (npt 40 below s 1.5, inner_path beyond) and over the sector classes of cond(C(e^{2 pi i a})^-1 + M_c). Take the 3 nodes with the largest kappa, plus (W4) the node nearest s 9.
- **Perturbation:** every class's M_c -> M_c o (1 + 2u xi), with xi symmetric, entries uniform on [-1, 1], seeded per (node, draw); 3 draws per node.
  - The residues and poles are held fixed (they are data; their floor is separate, k1'' scope). Lam, Tq and F (all classes, m 32, seeded v0) are recomputed.
- rho = max over nodes and draws of |F_pert - F| / |F| (F summed over sectors with multiplicity). E_input = rho x 1/2 Sum_nodes w |F(s)| / Ny (scaled to the row).
  - derived from: u x cond x |K| sensitivity: delta K / K about cond(C^-1 + M) x delta M / M with delta M / M = 2u, carried into F at the node of largest cond and scaled by the row's weighted |F|.
- **Prediction (stated before running):** E_input about 1e-8 absolute on R2 at W4, far smaller at W2. From k1p: cond about 2.5e6, delta X / X about 1e-10 to 1.3e-8 at s 3 / 6, times a weighted row |F| of O(1).
- **Row criterion (replaces G4-K.3's):** E_float + E_input + remainder <= 2e-6 |R2|.
  - derived from: G4-K.3 (1% of the A4d decision bound 2e-4).
- Runs after the row through the guard (scripts/exp102_g4k_row.py EINPUT). Cost about 13 x node time: about 17 min at W2, about 70 min at W4.

### G4-K.5b The L64 production row v2 (replaces G4-K.5's runner details; same value gate), registered before running
- **Changes from G4-K.5:**
  - the production converged inner path in KT.set_beta and TrM (G4-K.6);
  - E_input in the criterion (G4-K.7);
  - pre-condition: SRc and k2w / k3w / k6w (G4-K.4b) PASS.
- **Unchanged:** the truncated line, cpts 24, 1 process, the guard, pause rules, the 25% check-in at about 3.5 h, stop date launch + 21 h. Projection about 14-15 h (the path set_beta adds about 10-20 s per node).
- **Control coverage** (controls x production configurations):

| control | L64 W2 | L64 W4 | L96 W2 / W4 | L128 W2 / W4 |
|---|---|---|---|---|
| root scan (A6.1) | clean | clean | clean | clean |
| matvec vs dense / HP (k1', k1'', k1p) | n12 / 16 PASS | k1p n12 (input floor; accepted) | n-independent unit check | n-independent unit check |
| Krylov F vs dense (k2 / k2w) | n16 / 24 PASS | k2w n16 / 24 (G4-K.4b) | n-independent unit check | n-independent unit check |
| m 32 -> 64 (k3' / k3w / in-row self-check) | n16 / 24 + in-row | k3w + in-row | in-row | in-row |
| symmetry k <-> Ny - k (k6 / k6w) | n16 / 24 PASS | k6w n16 / 24 | n-independent | n-independent |
| plants (k1' / k5' / k1p / k2w; predicted impact/ratio: as registered in each) | PASS (1.00 x prediction) | k1p plant PASS; k2w plant | unit | unit |
| sum rule (SR / SRc) | SRc | SRc | - | - |
| E_float / E_input | in-row | in-row | in-row | in-row |
| HP sign / precision horizon | n12 HP (W2) | - | - | - |
| K0 census (m flat in n) | n16-28 | - | - | - |

- gap: **sum rule at L96 / L128.** Not run yet. SRc is registered to run before each of those rows (about 40 min at L64, scaling about L^4).
- gap: **HP sign test at W4.** Every dense W4 torus up to L28 has a sector-0 on-line root, and the HP original route at n 12 W4 would straddle it. At W4 s >= 9 there are no near -1 eigenvalues (min|1 + lambda| about 26, smax probe), and the floor there is weight-suppressed (E_k's log cap).
- gap: **K0 census at W4.** The dense small W4 tori carry on-line roots that would confound a C-line-free census less than a C-line object would, but the census was registered at W2 only. At W4, k3w plus the in-row m 32 -> 64 self-check bound the truncation instead.

### Record: KW4 (G4K_KW4.out) and the W4 truncation census (G4K_w4census.out), 2026-11-30 08:19 IST. Registered FAILS -> STOP for the W4 row
- **PASS:**
  - k2w at all 6 (n 16 / 24 x s 0.25 / 2 / 3); its tolerance includes the dense tail.
  - k6w at n 16 / 24 (<= 1.5e-4 of its bound).
- **FAIL:**
  - **k3w at all 6:** |F64 - F32| = 2.8e-6 to 1.35 absolute, against an E-only tolerance of 1e-13 to 2e-2.
  - **k2w plant:** 2.00 observed against 0.185 predicted. It was measured against DENSE, so the unplanted truncation gap (about 2) swamped it.
- **My slip (plant):** PRE printed the plant's ratio to tol as 0.043, i.e. it could NOT fire by design, and I did not stop on it.
  - The mechanism gap: reg_lint checks that a predicted ratio is STATED, not that it clears the firing threshold.
  - Proposed: the runner refuses to evaluate a gate whose own PRE ratio is below its threshold.
- **Cause (census, descriptive):**
  - At W4 the eigenvalue tail is POWER-LAW: the max-sector plain tail / |F| falls only about 10-15x from m 32 to 256. For example, n 24 s 2: 1.6e-6 (m 32), 8.6e-7 (64), 3.9e-7 (128), 1.1e-7 (256); n 16 s 0.25: 9.1e-6 to 9.2e-8 (m 192).
  - W2 is EXPONENTIAL: 4e-15 to 5e-17 at m 32.
  - So K0's "about 12 eigenvalues per sector, flat in n" is a W2 fact (W2-only census: a coverage gap, now filled), and **m 32 leaves about 1e-6 relative truncation error at W4**: the same order as the 2e-6 |R2| budget, and one-signed.
- **SRc** was REFUSED by the guard at 08:09:45 (a dirty code file after my edit). It was relaunched at 08:18:37 on 07ffc7e with ctrl4b unchanged.
- **Options for the W4 tail (to the Bridge; none run):**
  - (A) Raise m. m 128 still leaves about 4e-7 rel and costs about 4x (ncv 257): the L64 W4 row becomes about 45 h, and L128 W4 out of reach.
  - (B) A deflated stochastic closure: Tr(X22^2), with X22 = P X P and P = I - QQ^H from ARPACK's partial Schur vectors (an exact deflation of the dominant invariant subspace for non-normal X), by Hutchinson probes.
    - Cost about +100-200 matvecs per sector; the error bar is statistical.
    - Validated against dense at n 16 / 24 W4 before use.
  - (C) Exact Tr X^2 from the low-rank Gram matrices V_r^T B1^-1 V_r'. Deterministic, but about Ny^2 (2W)^4 N flops per sector, i.e. about 20 min per node at L64 W4 (estimate) and much worse at L128.
  - (D) First, a cheap probe: m 32 / 64 / 128 on 3 sectors at L64 W4 (Krylov only) to see whether the tail at L64 resembles n 16 / 24.
  - **My recommendation: (D) then (B).**
  - W2 is unaffected: the W2 rows can run as registered.

### Record: SRc (G4K_SRc.out/.json; finished 2026-11-30 09:14 IST). ALL PASS
- W2: 1/2 C[Tr M] = +6.151705619161 vs C[TB] = -6.151705613462, e 9.26e-10. W4: +33.00065351187 vs -33.00065351928, e 2.25e-10. Both at cpts 24, s_max 28, converged inner.
- Plant: e 1.00e-5, equal to its prediction.
- **Fable's sum rule C[Tr M] = -2 Term B is VERIFIED on the production torus at L64 W2 and W4** (a clean registered gate; the earlier post-result closures agree).
- Side note: W2 with the converged path (9.3e-10) is slightly looser than the npt-40 original (5e-11); both are far inside 1e-8.

## G4-K packet UPDATE for Sumit (via the Bridge and Neon), 2026-11-30 09:14 IST
- **Sum rule:** verified at L64 W2 / W4 by the clean SRc (above). Premortem (4) is updated in place. L96 / L128: SRc runs before each row (registered).
- **Error bar:** E_float + E_input + remainder <= 2e-6 |R2| (G4-K.7). E_input is measured per row by an M-perturbation rule (3 max-cond nodes, plus s 9 at W4; 3 draws). Prediction about 1e-8 at W4.
- **Control coverage table:** in G4-K.5b. Gaps stated: the sum rule at L96 / L128 (runs before those rows), the HP sign test at W4, and the K0 census at W4, which is now done descriptively and gives the finding below.
- **NEW FINDING, changes the cost and the design at W4:**
  - The W4 eigenvalue tail is power-law. m 32 leaves about 1e-6 relative truncation error, the order of the whole budget (KW4 k3w FAIL; census).
  - W2 is unaffected. The W4 rows need a tail treatment before production: options (A) larger m (about 4x cost, still about 4e-7), (B) a deflated stochastic Tr(X22^2) closure (recommended, about +100-200 matvecs per sector, validated against dense), (C) an exact low-rank Tr X^2 (deterministic, expensive). First a cheap L64 W4 m-probe.
  - **Until then, the cost table's W4 entries are a LOWER bound.**
- **Process:** the L64 W2 row could start now as registered (about 2.5 h), and the W4 row after the tail design. The Bridge decides.

### Record: L64 W2 row LAUNCHED 2026-11-30 09:15:12 IST (Bridge GO ii; G4-K.5b as registered, W2 only)
- The guard logged OK at head d8b4f2e. pid 13426: RUN 64 2 on the line (0, 0.5, 1.5, 3, 6, 9), cpts 24, 120 nodes, converged path, seeded v0. 1 process, nice 10, 1 BLAS thread. Load 3.8, free 5.4 GiB.
- G4-K.5b's W4 pre-conditions (k3w, the k2w plant) FAILED and do not bear on W2, which the Bridge ruled explicitly.
- Projection: 1.24 min per node, so about 2.5 h. 25% check-in at about 40 min (30 nodes): node times, RSS, ARPACK, self-checks. Pause-only stop date: 2026-12-01 06:15.
- EINPUT 64 2 follows through the guard, then READ.

### Mechanism: PRE-ratio refusal (Bridge ruling iii), 2026-11-30 09:16 IST
- tools/pregate.py require(name, predicted_ratio, threshold): logs OK / REFUSED to tools/pregate.log. On REFUSED (ratio below threshold, or not finite) it exits 4 BEFORE the gate is computed.
- Self-test 5/5: the KW4 0.043 case and the k1'' x100 case (9.04 < 10) both REFUSE; NaN REFUSES; 1e3 and at-threshold both run.
- Every new runner with a gate or plant calls it after its PRE phase.

### G4-K.8 Probe (D): the W4 tail at L64, registered before running (descriptive; decides between A / B / C)
- **What:** L64 W4, sectors 0 / 1 / 16, s 0.25 / 2 / 3 / 6. KT on the converged path, seeded v0; F(m) for m 32 / 64 / 128.
  - d1 = |F(64) - F(32)| / |F|; d2 = |F(128) - F(64)| / |F|; r = d2 / d1.
  - Tail estimate at m 32: T32 about d1 / (1 - r) for r < 1 (geometric-in-doubling model).
- **Per-node target:** truncation <= 1e-8 relative of F.
  - derived from: 1/200 of the 2e-6 |R2| budget. That leaves room for a cancellation factor Sum w |F| / |Sum w F| of up to about 20 at W4 (unmeasured; the L64 W2 row will give the W2 value), plus E_float and E_input.
- **Decision rule (fixed now; worst sector and s):**
  - **(A) larger m** if T(m*) <= 1e-8 for some m* <= 128 (extrapolated by r), i.e. at most 4x the cost.
  - **(B) the deflated stochastic closure** if r >= 0.4 (slow, as at n 16 / 24) or m* > 128.
    - derived from: r = 0.4 per doubling keeps T(128) >= 0.16 T(32), so (A) cannot reach 1e-8 from T(32) about 1e-6 within 4x.
  - **(C)** only if (B)'s validation fails.
- **Cost:** about 3 x 4 x (5 + 10 + 25 s) plus set_beta, about 10 min. Runs after the W2 row (1 process). Descriptive with a fixed decision rule; no deliberate perturbation, so pregate does not apply.

### G4-K.9 (B) prototype: deflated stochastic tail closure at W4, registered before any code runs (2026-11-30 09:17 IST; Bridge GO i)
- **Deflation:**
  - ARPACK returns the m = 32 dominant Ritz pairs (seeded v0). Q = an orthonormal basis of their span (QR of the Ritz vectors). That span is an invariant subspace, so Q is a partial-Schur basis, and P = I - Q Q^H.
  - Then X22 = Q_perp^H X Q_perp carries exactly the remaining eigenvalues (non-normal X included), and Tr(X22^2) = Tr((P X P)^2).
- **Hutchinson:** p = 64 real Rademacher probes z per sector (seeded per (L, W, s, k, i)). Per probe: w = P X P z (1 matvec); est2 = z^T (P X P) w (1 more matvec); frob = |w|^2. Cost: 2 matvecs and 4 projections per probe.
- **Closure:** F_k^B = F_k(m) - 1/2 Re mean(est2).
- **Per-sector error bar:** E_tail,k = 3 sigma_k + B3_k, where sigma_k = std(est2) / sqrt(p) / 2 and B3_k = |lambda_m| / (3 (1 - |lambda_m|)) x mean(frob).
  - derived from:
    - the CLT for the Hutchinson mean, at 3 sigma (99.7% two-sided);
    - the Taylor remainder |log|1 + lambda| - Re lambda + 1/2 Re lambda^2| <= |lambda|^3 / (3 (1 - |lambda|)) for |lambda| < 1;
    - Sum_tail |lambda|^2 <= ||X22||_F^2 (Schur), which mean(frob) estimates;
    - every tail |lambda| <= |lambda_m| (the m largest are kept).
  - **Refusal:** if |lambda_m| >= 0.5 at a node, (B) is invalid there and the runner refuses that node.
- **How it enters the criterion (Bridge):** E_tail = 1/2 Sum_nodes w Sum_k m_k E_tail,k / Ny, a LINEAR sum of per-sector 3 sigma bars (conservative; not root-sum-square). The row criterion becomes E_float + E_input + E_tail + remainder <= 2e-6 |R2|.
  - derived from: G4-K.3 / G4-K.7 (1% of the A4d decision bound).
- **Validation gate (B1):** dense n 16 / 24 W4 (kernel inputs, production inner; G4-K.4b construction), s 0.25 / 2 / 3 (away from the sector-0 roots), every class.
  - The exact tail T_k = Sum_{j > 32} [log|1 + lambda_j| - Re lambda_j] (dense eigenvalues, sorted by |lambda|). The gate is |T_k - (-1/2 Re est2_k)| <= E_tail,k + 2 floor_k for EVERY sector.
  - floor_k = Sum_{j > 32} u ||X|| / |1 + lambda_j| (the G4-K.3 linear-regime E model over the tail).
  - derived from: the error bar above plus the dense reference's floor (two computations). Since 3 sigma is a 99.7% bar per sector, a single exceedance in 2 x 3 x 9-13 sectors is possible by chance; the gate still reads FAIL and goes to the Bridge.
- **Plant B1p (must fire):** drop the 1/2, i.e. use -Re est2.
  - predicted impact/ratio: |1/2 Re est2| / (E_tail + 2 floor) per sector, computed from the estimator alone BEFORE the dense comparison; the max over sectors is taken.
  - tools/pregate.require(ratio, 10): the runner REFUSES if it is below 10. It must fire (exceed its bound) in the predicted sector.
- **Cost (measured in B1):** matvecs per sector, so the W4 row cost becomes (ARPACK + 128) / ARPACK of the m 32 row.
- **Pre-run amendment to G4-K.9 (after a SMOKE only: n 12 W4, s 2, sector 1, not a registered grid point; disclosed):**
  - Smoke: T = -6.21e-2, quadratic closure -6.53e-2, |d| 3.1e-3 against E_tail 1.56e-2 (3 sigma 6.9e-3, B3 8.8e-3; |lambda_m| 0.089; 228 matvecs).
  - The cubic Taylor bound DOMINATES the bar. So the closure is extended to CUBIC order.
  - Per probe: w = P X P z, y = P X P w, y3 = P X P y (3 matvecs); est2 = z^T y, est3 = z^T y3, frob = |w|^2.
  - The closure is F_k^B = F_k(m) + mean(c_i), with c_i = -1/2 Re est2_i + 1/3 Re est3_i. sigma_k = std(c_i) / sqrt(p). B4_k = |lambda_m|^2 / (4 (1 - |lambda_m|)) x mean(frob). E_tail,k = 3 sigma_k + B4_k.
    - derived from: as G4-K.9, with the remainder |log(1 + x) - x + x^2/2 - x^3/3| <= |x|^4 / (4 (1 - |x|)).
  - The validation gate, plant rule (predicted impact/ratio: as registered for B1p, pregate threshold 10) and criterion entry are unchanged in form, with E_tail as now defined.
  - Descriptive, added: E_tail / |F_k| per sector (how far the bar sits from the 1e-8 per-node target of G4-K.8), and the closure's reduction factor.

### Record: Sumit's ruling on s_cut / contour radius (relayed by the Bridge, 2026-11-30 11:11 IST)
- **NO public correction:** no printed headline changes.
- **For future production:** s_cut = inf on the installed path, and contour radius >= 1e-4. Both are labelled POST-REGISTRATION method changes, with the plain construction's instability above s 3 stated.
- **At the next write-up update:**
  - a one-line methods note;
  - fix the 4th-decimal entries in report.md and the audit note (e.g. 1.9440 -> 1.9439), citing the table commits 1666cda / 05722ee / 8fcf85d.
  - Not done now; parked in TODO.md.

### Record: the L64 W2 row and its chain (G4K_row_L64_W2*.out, G4K_probeD.out, G4K_B1.out; finished 11:15 IST)
- **Row:** 120 nodes, 98.5 min (0.59-0.86x projection), RSS 0.13 GiB. No pause or ARPACK failure. Self-checks at s 3 / 6 / 9 and the last node are <= 0.003 of tolerance.
- **READ as first run (G4K_row_L64_W2_read.out, kept): my normalisation bug AGAIN.** READ divided F and TrM by Ny but not TB_node, the same slip as the registered SR. Its printed "sum-rule residual 6.06" is that bug.
  - POST-RESULT fix: READ now uses unnormalised sums throughout, and AUTO-FLAGS |R2a - R2b| / |R2a| > 1e-8 (the SRc tol). That flag would have caught the slip at once.
  - Corrected (G4K_row_L64_W2_read_corrected.out):
    - **R2(L64, W2) = 1/2 C[g - Tr M] = -9.863328006414** (per Ny: -0.1541145001002) on the truncated line, cpts 24;
    - Term B + 1/2 C[g] = -9.863328000715: the forms agree to 5.8e-10;
    - E_float 1.75e-10 (1.8e-11 rel); last panel 7.1e-12; cancellation factor 1.00.
- **E_input (G4-K.7, as registered): rho = 1.78e-4, so E_input = 1.76e-3 = 1.8e-4 rel, and the criterion FAILS as registered (1.78e-4 against 2e-6).**
  - POST-RESULT diagnosis: the max-kappa nodes are s 5.61 / 5.73 / 5.91 (kappa 4.5e3), where w is about 1e-15 and F's near -1 eigenvalue is in the float-floor regime, so |dF| / |F| reaches about 1e-4. Their weighted contributions w |dF| are 1e-15 to 1.4e-14.
  - The rule "max relative sensitivity x the whole row's weighted |F|" transfers a weight-negligible node's floor-regime sensitivity to the small-s nodes that carry the weight. The rule is the problem: a design flaw of mine within the Bridge's spec.
  - Proposed for the Bridge: choose nodes by predicted IMPACT, w(s) |F(s)| x kappa(s) (the plants-by-impact analogue), and set E_input = Sum over panels of (max sampled rho in the panel) x the panel's 1/2 Sum w |F|.
- **Probe D (G4-K.8):** at L64 W4, sectors 0 / 1 / 16, s 0.25 / 2 / 3 / 6: d1 = 4e-15 to 7.6e-10, d2 <= 4e-14, r <= 0.01.
  - **DECISION by the rule: (A) with m* = 32.** The current m 32 suffices at L64 W4 (T32 <= 7.6e-10 < 1e-8).
  - The power-law tail at n 16 / 24 is a small-torus effect: every small W4 torus carries a sector-0 on-line root nearby. L128 W4 needs its own probe D before its row.
- **B1 (G4-K.9, cubic):** ALL 66 sectors PASS. PRE ratio 50.08 > 10, so pregate OK; the B1p plant fired at 1.5e-7 against a 3.0e-9 bound, i.e. 50x as predicted. Closure gain: median 76x (min 5x). Cost 292-364 matvecs per sector.
  - (B) is VALIDATED but NOT needed at L64 W4. It stays available for L128 if probe D says so.
- **So:** the L64 W4 row can run as registered (m 32), at a measured W2 pace of about 0.65x projection, i.e. about 7.5 h. The packet's W4 cost is no longer a lower bound at L64.

### Record: Bridge rulings on the W2 row (2026-11-30 11:20 IST)
- **(a) E_input:** the registered G4-K.7 rule's FAIL (1.8e-4 against 2e-6) stays VERBATIM. Reason: the max relative sensitivity at floor-regime nodes (weight about 1e-15) was transferred onto the weight-carrying nodes. The impact-weighted rule is ADOPTED, labelled POST-RESULT (G4-K.7b).
- (b) GO for the L64 W4 row as registered (m 32), through the guard. (c) GO for the L128 probe D as prep, alongside if load and RAM allow.
- **Mechanism (normalisation, its 2nd appearance):** scripts/exp102_sums.py, a shared helper that is unnormalised by construction (Fsum / R2_forms / sum_rule_flag / per_Ny). READ imports it. Self-test 2/2, including the flag firing on a /Ny slip. READ through the helper reproduces the corrected W2 numbers exactly.

### G4-K.7b E_input, the impact-weighted rule (POST-RESULT, Bridge ruling a), registered before its first run
- **Per panel of the row's line:** sample the ONE node with the largest w(s) |F(s)| kappa(s) (kappa as G4-K.7). Run 3 draws of M_c -> M_c o (1 + 2u xi), with xi symmetric uniform [-1, 1] and seeds fixed per (L, W, panel, draw); rho_panel = the max |dF| / |F| over the draws.
- **E_input = Sum_panels rho_panel x (1/2 Sum_{panel} w |F|).**
  - derived from: u x cond x |K| sensitivity (G4-K.7), now applied panel by panel, so a node's relative sensitivity only scales the weighted |F| of its own panel. The node choice follows the by-impact placement rule.
- **Criterion unchanged:** E_float + E_input + remainder <= 2e-6 |R2|.
  - derived from: G4-K.3 (1% of the A4d decision bound). It can still FAIL; if so it is reported, not reshaped (Bridge).
- **Prediction (before running):** W2 about 1e-12 to 1e-10 rel; W4 about 1e-9 to 1e-8 rel.
  - derived from: kappa about 4.5e3 (W2) and about 2.5e6 (W4) x 2u, times the near -1 amplification at mid-s; an order-of-magnitude statement. Small-s panels carry the weight but have small kappa; large-s panels carry kappa but little weight.
- Runs: EINPUT2 64 2 now (alongside the W4 row), EINPUT2 64 4 after it.

### G4-K.8b Probe (D) at L128 W4 (prep, Bridge ruling c), registered before running
- As G4-K.8 at L128: sectors 0 / 1 / 32, s 0.25 / 2 / 3 / 6, m 32 / 64 / 128, and the SAME fixed A / B / C decision rule. The per-node target is 1e-8 rel.
  - derived from: G4-K.8.
- Cost: about 25x L64's per-sector time; about 1 h (measured in the run). Runs after EINPUT2 64 2, alongside the W4 row.

### Record: L64 W4 row value gate (Bridge ruling b)
- RUN 64 4 on (0, 0.5, 1.5, 3, 6, 9, 12, 16), cpts 24, 168 nodes, m 32, through the guard.
- Projection 4.07 min per node, about 11.4 h; at W2's measured 0.65x, about 7.5 h.
- 25% check-in at about 1.9 h (node times, RSS, ARPACK, self-checks).
- PAUSE (never kill) on a control FAIL, a non-finite F, an ARPACK failure, or > 1.5x node times. Stop date = launch + 11 h.
- **LAUNCHED 2026-11-30 11:20:53 IST:** the L64 W4 row, pid 52866, guard OK at 98ae22c. Alongside it, chain2 (pid 52992): EINPUT2 64 2 (11:20:57, guard OK), then READ 64 2, then the L128 probe D. 2 processes; load 2.9, free 5.5 GiB. The pause-only stop date is 2026-11-30 22:20.
- **Office-hours rule (Bridge, 11:25):** a new Mac launch only if the 1-min load + its cores <= 7.5; otherwise queue it. No stacking exceptions, no multi-core launches.
  - tools/load_wait.sh CORES -- cmd: a waiting launcher (300 s re-check, no kill, no timeout). Tested: it waits when over the limit and launches when under.
  - chain2's unlaunched tail (READ 64 2, then the L128 probe D) launched WITHOUT a load check, so I stopped only its launcher shell (pid 52992, verified; no compute in it). The running EINPUT2 (53004) and the W4 row (52866) were not touched; both continue.
  - chain3 replaces the tail: wait for 53004, then load_wait -> guard -> READ 64 2, then load_wait -> guard -> the L128 probe D; wait for 52866, then load_wait -> guard -> EINPUT2 64 4, then READ 64 4.

### Record: W2 E_input (G4-K.7b) and READ; the L128 probe D argument bug (2026-11-30 13:17 IST)
- **EINPUT2 64 2:** per-panel rho is 1.7e-15 / 2.2e-14 / 1.1e-13 / 1.1e-10 / 1.4e-4, at nodes s 0.41 / 1.27 / 1.69 / 3.09 / 6.09 (each the max w|F| kappa of its panel).
  - E_input = 3.2e-13 abs (3.3e-14 rel). My stated prediction (1e-12 to 1e-10 rel) was about 30x too HIGH.
- **READ 64 2 (shared helper):**
  - R2 = -9.863328006414, the forms agree to 5.8e-10, cancellation factor 1.00;
  - E_float 1.75e-10, E_input 3.2e-13, last panel 7.1e-12;
  - **criterion E_float + E_input + remainder <= 2e-6 |R2|: 1.85e-11 -> PASS.**
- **The L128 probe D did NOT run at L128 (my bug).** probeD rewrote sys.argv as [argv0, "NONE"] + args and then parsed sys.argv[1] ("NONE"), so it fell back to L64.
  - Its output (renamed G4K_probeD_L128_ACTUALLY_L64_argbug.out) is an accidental REPEAT of the L64 probe: identical to the printed digits, DECISION (A) m* 32 again.
  - Fixed: the parse now reads the original arguments (checked: '128' -> 128). The L128 probe D is relaunched through load_wait and the guard.
- **L64 W4 row 25% check-in (13:15):** 42 of 168 nodes in 112.5 min, at 0.59-0.82x projection. RSS 0.25 GiB; no PAUSE or ARPACK failure. The first self-check is at s 3. Projected end about 19:30, within the 22:20 stop date.
- **Mechanism (Bridge, after the argv silent null):** tools/runcfg.py check(requested, parsed, label) prints the configuration AS PARSED and refuses (exit 5, tools/runcfg.log) before any compute if a requested key or the label's L / W differs from it.
  - Self-test 5/5, including today's case ('128' requested, 64 parsed) and an L128 label over parsed L64.
  - The runner-level test (probeD, label L128, no argument) REFUSED, rc 5.
  - probeD carries it now. exp102_g4k_row.py gets it once the running W4 row has exited (never edit a running script). New runners import it.
  - My 30x-high E_input prediction at W2 is recorded as a miss (above).
  - The queued L128 load_wait (pid 13167, still waiting, no compute) and chain4 (pid 13367, waiting on the W4 row) were stopped by PID so the code could change; they are relaunched on the new hash.

### Record: probe D at L128 W4 (G4K_probeD_L128.out; config echo "L=128 W=4 ... sectors '0/1/32'"; finished 2026-11-30 15:00 IST)
- Sectors 0 / 1 / 32, s 0.25 / 2 / 3 / 6: d1 = 9e-16 to 1.1e-9, d2 <= 6e-14, r <= 0.04, so T32 <= 1.1e-9.
- **DECISION (G4-K.8 rule): (A) with m* = 32.** m 32 suffices at L128 W4 as at L64. The (B) closure is validated (B1) and held in reserve, not needed.
- Timing: about 1450-1550 s per s for 3 sectors x (m 32 + 64 + 128), about 25x L64's probe, consistent with the L128 / L64 node-time ratio (about 18-22x) plus the m 128 runs.
- **Consequence for the packet:** the W4 cost entries are no longer a lower bound. Every row runs at m 32 (no closure overhead), at the measured pace (W2 0.6-0.86x, W4 about 0.7x of the packet projections).
- **Fleet (19:07):** OFFICE DONE; the Mac core rule is lifted (the guards, RAM floor, pause-only and value gates still apply). Sumit may need the Mac about 22:00, so I prefer single-core launches for anything running then. The Air hold stands.

### Record: the blind prediction problem statement (notes/PREDICTION_PROBLEM_dkappa.md; Bridge / Sumit side request, 2026-11-30 21:20 IST)
- A one-page statement for Neon: the quantity (delta kappa and the k = 1 pair estimator, R_D = delta kappa / kappa_free), what is known (citations checked at source today via ar5iv / arXiv HTML, with verbatim vs extraction marked), and the hit criteria.
- **WITHHELD from the doc (blinding; recorded here only):**
  - every EXP-102 value (the L64 W2 R2, W4 row values, E terms, Term B, Tr M, t0, T_sad, Y, A_trace, G3 values);
  - every earlier project value of delta kappa or R_D, including the PUBLIC ones in README.md / STATUS.md / report.md (convention-A R_D for k = 1-3; the EXP-100 delta kappa(2, 4) box values; kappa_lat / kappa_free ratios);
  - the tuning and geometry sets beyond the definition (box sizes, c, cpts, s-lines);
  - the sign of any partial result.
  - The doc also does not point to the repo.
- **Blinding caveat:** older, IR-unconverged project values ARE public in README / STATUS. A reader who finds the repo could see them. They are not the G4 number, but they could anchor a prediction. The Bridge should keep Neon off the repo for this test.
- Citation checks today (three fetch agents):
  - verbatim: CH07 eqs. 41 / 43 / 44, WWS17 eq. 24, BMW15 eq. 4, Petkou eq. 6.7, Tarnopolsky eq. 1.8 + fn. 1;
  - extraction only: CH09 Table 2, WWS17 eq. 39;
  - from references.md (2026-09-04): BWK16.
  - Corrections the agents found to my working recollection: Tarnopolsky's journal ref is PRD 96, 025017 (not 95, 085011), and the title begins "On".
- **Neon's 60-pass prediction READ at 2026-11-30 21:49 IST** (Bridge request to grade; TheBridge/fleet/reads/neon_cuspis_deltakappa_60pass_2026-11-30.md). No G4 reading had been computed yet. All remaining G4 readings follow REGISTERED rules (gate meaning still Sumit's), so the read cannot steer a choice. Table rows are graded only once the final (2,4) k = 1 value exists.

### Record: grades of Neon's 60-pass prediction, derivations only (2026-11-30 21:53 IST; to the Bridge, NOT to Neon). Table rows deferred
- **Table rows (sign / magnitude / bounds):** NOT graded yet. The final (2, 4) k = 1 value waits on:
  - (i) the L64 W4 row (running) and the assembly dk = -(S(2) - S(4)) / (1/4) with S = A + R2 at L64 (A from the G3 machinery at cpts 24);
  - (ii) Sumit's gate-meaning choice and the L96 / L128 rows (the n-ladder that gives the IR limit and its error bar);
  - (iii) the 24 -> 48 doubling. Graded per the problem doc's section 3 when (i)-(iii) land.
  - The continuum rows are "continuum only, not testable at k = 1" unless an allowance is given; Neon gave the k = 1 rows separately.
- **(1) "The saddle-shift cancels identically by n = 1 criticality; delta kappa comes purely from B_n[0]": SCHEME-DEPENDENT. WRONG for the lattice formulation; right only where Sigma~(0) = 0 (e.g. dim-reg).**
  - Criticality (phi massless at O(1/N)) makes the lambda tadpole cancel the phi self-energy at zero momentum, NOT vanish. So the bracket [1/2 Tr(B1^-1 dB1/dlambda) - 1/2 dg_c^-1] equals a Sigma~(0)-type constant.
  - On our lattice: Gate 0(b) verified (1/2 T_sad - Y)/Sum d == -2 Lambda bitwise, with Lambda = Sigma~1(0)/4 = 1.673 at L64 (A8). The saddle-shift piece 1/2 T_sad - Y_A is about +306 at L64 W2. It cancels against the matching part of the beta = 0 sector t0 (about -304), leaving O(1) (the G2 identity, verified).
  - The physical sum is scheme-independent; the split is not. Already contained in our framework (A1.2 Term A with Sigma - Sigma(0); Gate 0(b)).
  - SR / SRc (1/2 C[Tr M] + Term B = 0) is a different identity (the det's linear term vs Qdot). It neither supports nor refutes (1).
- **(2) Endpoints R_D(2+) = -1 and R_D(4 - eps) = -c2 eps^2; R_CT(4 - eps) = -(5/12) eps^2: UNTESTABLE here** (d = 3 only).
  - R_CT(4 - eps) = -(5/12) eps^2 is consistent with the large-N limit of the standard 4 - eps C_T result, but NOT verified at source by me today.
  - R_D(2+) = -1 (N - 1 Goldstones) is plausible, not checked.
  - The "O(eps) trace vanishes after mass renormalization" step is unverified.
  - Neon's arithmetic checks out: R_CT = -40/(9 pi^2) = -0.4503 (Petkou eq. 6.7), and R_F = -zeta(3)/(8 pi^2) / F_s = -0.2386 (Tarnopolsky).
- **(3) kappa / C_T = 4.18 (scalar), 3.80 (Dirac), 3.71 (AdS4): RIGHT, already known.** Our EXP-001 table (report.md, from CH07 / CH09 / BM15) gives 4.179 / 3.8005 / 3.709 (Einstein = pi^2 Gamma(3/4)^4 / 6). Our band is 13% including cubic gravity (3.672); Neon says about 11%.
  - The step "R_D = R_CT + delta(kappa / C_T) / (kappa / C_T)_free, about -0.48" is a HEURISTIC, not a derivation: kappa / C_T is not universal [report.md: FLP16].
- **(4) The q_y-reduced B1~(r; q) = e^{-|q| r} / (32 pi r): RIGHT as mathematics,** in Neon's normalisation B1 = G^2 / 2 (ours is 2 G^2).
  - "No 1/(2 ln(1/t)) cusp": a HEURISTIC, UNTESTABLE. lambda is a non-local generalised free field, and no c-function for it is established. delta kappa is also not just a Gaussian-field entropy of B (see 1).
- **(5) The lattice artifact:** checked on our own lattice (grade_neon_C0_L64.out; the same cubic Laplacian; our B1 = 4 x Neon's).
  - **Watson G(0) about 0.252731: RIGHT** (our L64 torus 0.249203, the finite-L zero-mode-excluded offset).
  - **BZ average = B1(0) = G(0)^2 / 2: RIGHT** (exact on our lattice).
  - **Corner = G(0)/12: RIGHT, exact on our lattice. New to me.**
  - **C0 about +0.008 "across the entire BZ": PARTLY.** Positive and of that size in the UV half (our +0.015 to +0.053 at |p| >= 1.4, i.e. about +0.004 to +0.013 in Neon's normalisation), but NOT constant: anisotropic, about 2x spread between axis and diagonal. At small p our finite torus is IR / zero-mode dominated (negative).
  - "Suppresses |delta kappa| by 15-25% at k = 1": UNTESTABLE without the k-ladder.
- **New to me and worth a check:**
  - the exact corner identity (verified);
  - the framing of the lattice bubble as continuum + a positive contact term (an omega = 1 irrelevant-operator correction). That is a candidate to TEST on the k-ladder if k >= 1.5 runs happen, and as an Lambda-type UV-constant view of the scheme split in (1).
  - Nothing in it changes a registered EXP-102 reading.
- **Bridge (21:54): the L64 W4 row's pause-only stop date is EXTENDED from 22:20 to 23:00 IST.** If the row is not done by 23:00: SIGSTOP pid 52866 and report the node count (no self-extension). The lesson is accepted: L96 / L128 projections model the per-node time by s-panel from this row's measured times, in their derived-from line.
- **Neon's 100-pass prediction READ at 2026-11-30 22:26 IST** (Bridge request; a different account, same doc). The G4 readings remain rule-fixed; table rows are deferred to the final (2,4) value, as for the 60-pass.

### Record: grades of Neon's 100-pass prediction and the 60 vs 100 comparison (2026-11-30 22:27 IST; to the Bridge, NOT to Neon). Table rows deferred, as for the 60-pass
- **Table rows:** deferred to the final (2, 4) k = 1 value (same dependencies as the 60-pass). The two runs will be graded side by side.
- **(1) The replica-Fourier "proof" of the sign: WRONG as a proof; parts are right.**
  - Right: the Z_n Parseval / convolution identity for B_n = G_n o G_n (the replica analogue of our y-sector conv_into).
  - Gap 1: a POINTWISE kernel inequality (B~_n^(0) < B_1 entrywise) does not order the operators or their log dets.
  - Gap 2: "Delta s^(0)(t) > 0 at both ends" does not fix the sign of the integral of Delta s over t.
  - Gap 3: the c-function representation for the non-local lambda field is assumed, not established.
  - The sign itself is graded in the table row when the value lands.
- **(2) The saddle-shift cancellation "identically site by site" + xi-independence: REPEATS the 60-pass scheme-dependence error, now asserted more strongly.**
  - On our lattice the bracket is a UNIFORM NONZERO constant: Gate 0(b), Lambda = Sigma~1(0)/4 = 1.673 at L64, uniform to 4.9e-15 at n 12.
  - It vanishes only in a scheme with Sigma~(0) = 0. The criticality condition makes the lambda tadpole cancel the phi self-energy at zero momentum; it does not set it to zero.
  - The new xi-independence corollary rests on that step: UNTESTABLE here (our lattice is minimal, xi = 0).
  - The conformal-scalar non-minimal-coupling subtlety for Renyi / EE contact terms is a literature topic [LLPS15, in references.md, metadata only; not re-read today]. The claim is not established.
- **(3) The S^3 eigenvalue route: RESULT RIGHT and ALREADY KNOWN.** -1/2 Sum n^2 ln n = 1/2 zeta'(-2) = -zeta(3)/(8 pi^2) is correct arithmetic and matches Tarnopolsky's O(N^0) term (verified today). The eigenvalue / degeneracy derivation is standard; I did not verify it at source.
  - **kappa / c_T = 0.0397 / 0.0361 / 0.0352 are the SAME as the 60-pass 4.18 / 3.80 / 3.71 in another normalisation:** kappa / (C_T / C_T,s), with C_T,s = 3/(32 pi^2). Exactly: 4.179 / 3.8005 / 3.709 x 0.00950 = 0.0397 / 0.0361 / 0.0352. Right, already known (EXP-001 table).
  - "kappa / F varies about 3x" is not checked.
- **(4) Concavity softening below -0.50: the naive bound is RIGHT as arithmetic; the softening is a HEURISTIC; UNTESTABLE now.**
  - If B_n = c K_n^{-1/2} exactly, 1/2 Tr ln B = -1/4 Tr ln K, so R = -1/2.
  - The consistency with |R_F| = 0.239 and |R_CT| = 0.450 (both below 0.5; both verified values) is suggestive, not a proof. The table rows will test R_D > -0.5.
- **(5) The k = 1 lattice artifact:**
  - The omega = 1 (lambda^2, Delta = 4) -> 1/W^2 structure: plausible, standard large-N counting; untestable at one k.
  - **The 3/4 leverage: RIGHT** (the estimator gives delta kappa - (3/4) c2).
  - **C_lat about +0.015 to +0.022 (normalisation B = G o G, B~ = 1/(8|p|)): CONSISTENT with our lattice check in the UV half.** Ours is +0.015 to +0.053 in B = 2 G^2, i.e. +0.008 to +0.027 in its normalisation. The same caveat applies: NOT a constant (anisotropic, about 2x), and IR / torus-dominated at small p.
  - **The corner G(0)/6 = 0.042: RIGHT,** the same identity as the 60-pass G(0)/12 (B = G^2 / 2) and our G(0)/3 (B = 2 G^2). Our L64 gives 0.0415; with Watson's G(0), 0.0421.
  - "Free scalar leading lattice correction O(1/W^3)" and "alpha_eff 0.81": not checked; heuristic.
- **60 vs 100:**
  - **Better:** reproduces a known O(N^0) result (S^3 -> -zeta(3)/(8 pi^2)) by its own route; derives the (2, 4) 3/4 leverage correctly; explicit omega = 1 -> 1/W^2 structure; normalisations of kappa / c_T and the corner identity internally consistent with the 60-pass; somewhat narrower intervals.
  - **Same:** the central physics error (the saddle-shift bracket "vanishes"), the C_T-anchored sign / magnitude reasoning, no closed form.
  - **Worse:**
    - a new invalid "proof" of the sign, carried at 95% / 92%;
    - the saddle-shift error is now stated "site by site", with a new corollary (xi-independence) built on it;
    - confidence rose (k = 1 sign 88 -> 92%, magnitude 65 -> 75%) without new verifiable support. Calibration got worse.
  - **One line: depth helped on peripheral, checkable arithmetic and hurt on the central claim.** The core error persisted and propagated into new, more confident claims. Net: no improvement on what matters; a judgement, not a measurement.

### Record: the L64 W4 row DONE (G4K_row_L64_W4.out), 2026-11-30 22:30:44 IST
- 168 of 168 nodes, inside the extended 23:00 stop date. Wall 669 min (11.2 h).
- Node-time ratio: mean about 1.0x, max 1.69x at large s, where matvecs run up to 304. RSS peak 0.43 GiB. No PAUSE, no ARPACK failure.
- Self-checks (|F64 - F32| / tol) at s 3 / 6 / 9 / 16: <= 0.057 / 0.0 / 0.019 / 0.007. All pass.
- The row runner now carries runcfg (its own runner-level must-refuse: a W4 label over parsed W2 is REFUSED). EINPUT2 64 4 and READ 64 4 follow through load_wait + the guard.

## G4-K packet COST UPDATE (2026-11-30 22:31 IST; G4K_costtable.out). Replaces the earlier projection table
- **Measured (L64, cpts 24, truncated line, m 32, k6 halving, 1 process):** W2 1.64 h, W4 11.16 h.
  - Per-panel mean node times: W2 0.74-0.89 min; W4 2.75 / 2.77 / 3.89 / 3.17 / 4.90 / 5.40 / 5.02 min on [0,.5] / [.5,1.5] / [1.5,3] / [3,6] / [6,9] / [9,12] / [12,16].
- **Projection to L96 / L128:** L64's measured per-panel node times x an L-scaling of node time.
  - derived from: (a) the s = 1 node probe L64 -> L128 (exponents W2 4.19, W4 4.44: the UPPER estimate); (b) probe D's measured L128 / L64 per-s time ratio of about 11 (the LOWER estimate for W4); per-panel structure from this row (Bridge lesson).

  | Row (pair, single-process) | Upper (a) | Lower (b) |
  |---|---|---|
  | L96 | 76.5 h | 52 h |
  | L128 | 272 h | 141 h |

  - Lower (b) is exact arithmetic: exponent log2(11) = 3.46, so L96 = 12.8 h x 4.07 and L128 = 12.8 h x 11.

- **Totals remaining (L64 done), wall time:**

  | Option | Upper (a), 1 / 2 / 3 processes | Lower (b), 1 / 2 / 3 processes |
  |---|---|---|
  | (i) 64 -> 128 | 11.4 / 5.7 / 3.8 d | 5.9 / 2.9 / 2.0 d |
  | (iii) 64 / 96 / 128 | 14.5 / 7.3 / 4.8 d | 8.0 / 4.0 / 2.7 d |

  - The 24 -> 48 doubling on L64 adds about 25 h single (both W, at cpts 48 about 2x).
  - RAM <= 0.7 GiB per process at L128. Rows split by nodes across processes (independent, checkpointed).
- **The W4 entries are no longer a lower bound:** probe D at L64 and L128 says m 32 suffices.
- **First thing a launch would measure:** L128 W4 node times per panel at the 25% check-in, to choose between (a) and (b).
- **Neon's LOOPED prediction (account 2, Python allowed) READ at 2026-11-30 23:27 IST** (Bridge request). The G4 readings remain rule-fixed; table rows are deferred.

### Record: grades of Neon's LOOPED run (account 2, Python allowed), 2026-11-30 23:28 IST, to the Bridge, NOT to Neon
- **(1) Controls and machinery:**
  - Watson G(0) = 0.252731009858663: RIGHT. Its finite-L law G_L = W/2 - 0.225785/L predicts our measured L64 value EXACTLY (0.249203; grade_neon_C0_L64.out).
  - F_s and delta F = -zeta(3)/(8 pi^2): RIGHT (Tarnopolsky, verified today).
  - The free kappa_1 Peschel values 0.040420 (2,4) / 0.040028 (4,8) and the free Renyi kappa_n(2,4): plausible, NOT checked by me (we never computed lattice free Renyi strips).
  - The Z_n block-diagonalisation: RIGHT in structure (our y-sector convolution is the same Parseval structure; its L = 4 brute-force check is its own).
  - **The counterterm delta(1/g_c)_true = -(2/V) Sum G~^2 [Sigma(k) - Sigma(0)]: RIGHT, and it IS our Gate 0(a) c formula** in a different B normalisation. Its L = 12 / 64 values -0.05323 / -0.09919 agree with ours (G0.out c(12) = -0.0532253; A8 cA(64) = -0.0991860). Its L -> infinity value -0.1153 is an extrapolation, not equal to our stored c(384) = -0.11411.
  - **The saddle treatment AGREES with our Gate 0(b) structure:** the linear response's IR-finite piece cancels the counterterm, leaving -Sigma(0) Sum delta G_n, which pairs with the mass shift inside 1/2 Tr log B_n[0]. That is our uniform Lambda = Sigma~1(0)/4 pairing against the t0 (beta = 0) sector. Same scheme content, different bookkeeping.
  - Its KILLED items match our record: "bare bubble without the saddle" gives O(L) growth (our EXP-101 IR growth of the separate pieces); the naive counterterm's -Sigma(0) IR piece (our Sigma - Sigma(0) subtraction).
- **(2) The n = 2 Renyi number:** our production code is n -> 1 (C-line) only. It has inner(n, beta) for the replica blocks, but its saddle is LINEAR response (T_sad); integer n = 2 needs the NONLINEAR saddle.
  - What it would take: a dense n = 2 replica solver on our PTorus slices (W2 / W4, L 8..32).
    - (a) Newton on the gap equation G_2[lambda](r, r) = G_1(0, 0), with a diagonal lambda(x, t) potential plus the twist (dense per y-sector; Woodbury no longer suffices);
    - (b) the Z_2 blocks B^(0) = 1/2 (G_0 o G_0 + G_1/2 o G_1/2) and B^(1/2) = G_0 o G_1/2, with no path integral at integer n;
    - (c) F_2 = 1/2 Sum log det B - counterterm x Sum lambda - 2 F_1;
    - (d) the W pair and the L-extrapolation, in our zero-mode-excluded scheme (its Scheme 1-like).
  - Cost: code about 3-4 h; compute below 1 h up to L 24, about 1-2 h at L 32 (peak about 3 GiB, n^5 dense; L 48 dense about 23 GiB, out of reach without a structured route).
  - It would be a genuine two-implementation check of the counterterm + saddle structure, NOT of our C-line n -> 1 continuation.
- **(3) The 60 / 100 premise error: FIXED by the looped run.** It keeps the saddle shift, and its attack waves killed both the "bare bubble" premise and the naive counterterm, i.e. exactly the 60 / 100-pass error. The attack waves did their job.
- **(4) Table rows:** deferred, beside the 60 / 100 rows.
  - Note: its k = 1 interval [-1.05, -0.35] is an n -> 1 extrapolation from n = 2..5, and it says so, having killed naive 1/n and Pade extrapolation on the free control.
- **(5) New and correct for me:**
  - the explicit n-dependence of R_D(n) (|R_D| grows as n decreases), with a physical mechanism (the nonlinear saddle gaps the strip at larger n). We never computed Renyi; it is plausible and NOT verified by me.
  - the three-scheme bracketing as an IR-systematics method (worth adopting for any n = 2 cross-check);
  - the clean statement that even the free Renyi kappa_2(2,4) sits about 32% below kappa_2(12,24), a strong k = 1 lattice-artifact warning for Renyi (n -> 1 is much milder: about 2%).
  - Not new: the counterterm form (our Gate 0(a) came from an earlier Neon read), the Watson / S^3 controls.
- **(6) Leak check:** I searched all notes / *.md / EXP-102 outputs and TheBridge/fleet for its intermediate numbers (-0.1153, -0.09919, -0.08553, -0.05323, 0.225785, its G_L values, its kappa values, its n = 2 table). There are NO exact string matches outside its own file, except two substring false positives ("0.1153" inside "0.11539" in report.md; "0.0085" inside "-0.008514").
  - Its L = 12 / 64 counterterm values AGREE with our G0.out / A8 values to its 4 significant figures, as any correct computation of the same deterministic lattice sum must.
  - Caveat: the counterterm FORMULA originated with Neon in an earlier referee read (Gate 0(a) "Neon's delta(1/g_c)"), so the form is not independent; only the computed numbers can be.
  - I cannot see the referee packets themselves; the Bridge should check whether c(12) / cA(64) / G0 numbers were ever relayed.

### G4-K.5c The L128 production rows on the Air, registered before running (2026-11-30 23:42 IST; Bridge approval in principle; final go after this is read)
- **What:** SRc at L128 (W2, W4; G4-K.4b, unchanged: tol 1e-8, plant C[TB] x (1 + 1e-5)), then the L128 rows W2 + W4.
  - derived from: the G4-K.4b registration (the A1.3 identity tolerance); predicted impact/ratio: e = 1e-5 by construction, ratio 1e3 to tol (G4-K.4b).
  - The rows: truncated line (W2 to s 9, W4 to s 16), cpts 24, m 32 (probe D at L128: (A) m* 32), the converged inner path, seeded v0, per-node self-checks at s 3 / 6 / 9 / last, E_float / E_input (G4-K.7b) / READ (shared sums helper).
  - Runner exp102_g4k_row.py with --part i/4 (interleaved node subsets) and a cooperative STOP_REQUESTED file (exit at the next node boundary: a pause; nodes are checkpointed). runcfg echoes and asserts L, W, the line, cpts, m and the part.
- **Order (Bridge):**
  - (1) chain5 done;
  - (2) code (SRC L / W args, --part, STOP) committed;
  - (3) this registration;
  - (4) the commit, deploy list and memory plan to the Bridge, then the go;
  - (5) SRc on the Air only after ansatz's B2-7 lanes have ENDED (PIDs gone, not just the time);
  - (6) SRc PASS, then the rows. If SRc FAILS: report, no rows.
- **Resources (measured on the Mac, G4K_mem128_W4.out):** one L128 W4 process peaks at 0.76 GiB RSS.
  - 4 row processes = 3.0 GiB, 3.65 GiB with 20%, inside the Air's about 5 GiB. memory_pressure is checked at launch.
  - SRc: 2 processes (W2, W4), <= 0.8 GiB each.
- **Value gate (Bridge, in full; the run is over 12 h):**
  - **Pilot on the Air under REAL concurrency:** all 4 row processes start together. The projection is rebuilt from their first 2 completed nodes each, at the Air's throttled pace, NOT from the Mac's 69 min per node.
    - If that pilot projection (with the L64 per-panel profile) puts the UPPER case past the Thu 3 Dec 23:59 hand-back, I say so and the Bridge decides (checkpoints make running on safe).
  - **Outside view (our previous projections against actual):**
    - the W2 prep: 52 min projected, 51.5 min actual;
    - the L64 W2 row: 2.5 h projected, 1.64 h actual (0.66x);
    - the L64 W4 row: 11.4 h projected, 11.16 h actual (0.98x overall), but large-s nodes up to 1.69x (the flat per-node model was wrong; fixed by per-panel modelling);
    - RAM projections missed twice (G3 n512 +22%; W2 prep +18% over the margin), fixed by the max(fit, structural) + 20% rule;
    - so per-node time models are now per panel, and the Air adds an unmeasured throttling factor, hence the pilot.
    - **Bridge data point:** ansatz's B2-7 on the Air ran about 1.5x slower per cell with 7 of 8 cores busy than single-lane. Applied to the central 200-225 h single-process: x 1.5 / 4 processes = 75-84 h wall, OVER the Bridge's 72 h limit (the lower bracket of 141 h gives about 53 h).
    - **Mitigations offered BEFORE launch (Bridge's choice):**
      - (a) run W4 (the long row; about 75% of the cost) on the Air and W2 (about 25-30 h single) on the Mac at 1 core;
      - (b) 5 Air processes if memory allows (5 x 0.76 x 1.2 = 4.6 GiB, tight);
      - (c) run as is, and let the pilot pace decide at the 2-node mark;
      - (d) anything past the 72 h / hand-back pauses and resumes on the Mac (checkpointed).
  - **Premortem, most likely first:**
    - (1) Air throttling under 4 sustained cores makes nodes 1.5-2x slower than the Mac; the hand-back then interrupts.
    - (2) SRc fails at L128 (e.g. the residue-input floor or the inner path at larger L); no rows.
    - (3) Large-s ARPACK at L128 needs more matvecs than at L64 (up to 300+), lengthening the last panels.
    - (4) Memory pressure with tabula's leg plus 4 processes.
    - (5) A deploy mismatch (content / mode): the guard and runcfg refuse.
- **Stop rules:**
  - The pause-only stop date is Thu 3 Dec 23:59 IST (the hand-back): STOP_REQUESTED is written at 23:30 so every process exits at its next node boundary; any process still running at 23:59 is reported.
  - The 25% check-in comes after about 25% of each process's nodes: pilot-vs-actual pace, RSS, self-checks, ARPACK, Air load / thermal.
  - Pause (STOP file) on any control FAIL, non-finite F or ARPACK failure. Total wall must stay under about 72 h (Bridge); longer goes to Sumit.
- **Resume plan:** the node JSONs (g4k_row/L128_W*/node_*.json) are copied back to the Mac (rsync, checksums verified). The same runner at the same commit resumes, skipping existing nodes. The Mac's guards and core rules apply then.
- **Control coverage** (this run):

| control | L128 W2 | L128 W4 |
|---|---|---|
| root scan (A6.1) | clean (G4K_rootscan) | clean (G4K_rootscan) |
| sum rule SRc (G4-K.4b) | runs first (gate) | runs first (gate) |
| m 32 sufficiency (probe D) | covered by W4 (W2 tail exponential, K0) | probe D L128: (A) m* 32 |
| matvec vs dense / HP (k1', k1'', k1p) | n-independent unit check | n-independent unit check |
| in-row self-check m 32 -> 64 | s 3 / 6 / 9 / last | s 3 / 6 / 9 / last |
| E_float / E_input (G4-K.7b) | per row | per row |
| sum-rule consistency in READ (helper flag) | per row | per row |
| runcfg config assert | every process | every process |

- The plants are unchanged from their registrations; predicted impact/ratio: as registered in G4-K.4b (SRc plant ratio 1e3) and G4-K.2b / G4-K.6.
- **Bridge (23:42):** leak check (b) found no hits for -0.0532253 / -0.0991860 / -0.11411 / 0.249203 in any Bridge prompt file or transcript (the earliest scratchpads are gone). The n = 2 cross-check is APPROVED IN PRINCIPLE, sequenced AFTER the L128 launch, as a separate script, registered first (procedure, three-scheme bracketing, L range, an agreement rule derived from both error bars, the controls; stated NOT blind).

### G4-R2 The n = 2 Renyi cross-check against Neon's looped run, registered before any code (2026-11-30 23:43 IST; Bridge approval in principle; after the L128 launch)
- **NOT BLIND:** I have seen Neon's numbers (delta kappa_2(2,4) = -0.0085 +/- 0.0020; its per-L table). The protection is this pre-registered procedure and agreement rule.
- **Purpose:** a two-implementation check of the O(N^0) counterterm + saddle structure at integer n = 2. It does NOT check our C-line n -> 1 continuation.
- **Separate script** (scripts/exp102_renyi2.py). It does not touch the row runner.
- **Procedure:**
  - The L x L x L torus as our PTorus dense slices ((x, t) periodic, Ny = L y-sectors). Strip W = 2, 4 on the middle t-link, as production.
  - The Z_2 replica blocks: a in {0, 1/2} (twist z = +1, -1 on the cut links).
  - **Nonlinear saddle:** lambda(x, t) (y-independent, replica-symmetric), solved by Newton on the gap equation (1/Ny) Sum_k 1/2 Sum_a G^(a)_k[lambda](r, r) = G_1(r, r), to a residual <= 1e-12 (derived from: see c3). The Jacobian is -(1/Ny) Sum_k 1/2 Sum_a G^(a)_k o G^(a)_k.
  - F_2^(0) = 1/2 Sum_k [log det B^(0)_k + log det B^(1/2)_k] at lambda*, with B^(0) = 1/2 (G^(0) o G^(0) + G^(1/2) o G^(1/2)) and B^(1/2) = G^(0) o G^(1/2) (the y-sector convolution as production). Then minus 1/2 delta(1/g_c) x n Sum lambda*, minus 2 F_1^(0).
  - S_2^(0) = -(F_2^(0) - 2 F_1^(0)) / (2 - 1), and delta kappa_2(2,4) = -(S(2) - S(4)) / (1/2 - 1/4) per unit y-length (the sign conventions are checked by control c1).
  - **Three IR / counterterm schemes, as the looped run:**
    - S1: the zero mode excluded, counterterm c(L) at the same L (our c_of_n);
    - S2: the zero mode excluded, counterterm c(infinity);
    - S3: an explicit IR mass m0^2 = 1/L^2, with no projection and a counterterm at that mass.
  - **L range:** 8, 10, 12, 16, 20, 24, and 32 if the RAM rule (max(fit, structural n^5) + 20%) projects <= 4 GiB free left.
  - **Extrapolation per scheme:** a + b/L + c/L^2 on three windows (L 8-16, 10-20, 12-24 / 12-32). The scheme value = the median window. sigma_ours = half the full spread over schemes and windows.
- **Agreement rule (fixed now):** AGREE if |dk_2(ours) - (-0.0085)| <= 2 sqrt(sigma_ours^2 + 0.0020^2); otherwise DISAGREE, reported with the per-scheme tables.
  - derived from: both error bars combined in quadrature at 2 sigma (Neon's +/- 0.0020 and our scheme / window spread).
- **Controls that can fail:**
  - **(c1) Free control:** the free Renyi kappa_2^free(2,4) at L 8-24 from the same code (the n = 2 free part F_2^free = -1/2 log det G-blocks), against Neon's per-L free table (0.098547 at L8 ... 0.036346 at L24). Agree to <= 1e-6 rel per L if the IR schemes coincide.
    - derived from: deterministic lattice sums in float64 (about 1e3 u accumulated). A mismatch is first diagnosed as a scheme / zero-mode difference before anything else.
  - **(c2) Counterterm:** the script's c(L) == our G0.out c_of_n(L) (c(12) = -0.0532253...) to 1e-12 rel.
    - derived from: the same formula in float64; G0 matched Neon's formula to 1e-10.
  - **(c3)** Newton residual <= 1e-12, with quadratic convergence printed.
    - derived from: about 1e4 u on O(0.25) diagonal entries; Neon reported 1e-12 in 5-6 iterations; quadratic convergence makes it reachable.
  - **(c4) Plant:** the counterterm x (1 + 1e-3) at L 16, S1, must move delta kappa_2 by its prediction, -1/2 x 1e-3 x c x Delta_W(n Sum lambda*), computed from lambda* before the comparison, within x2.
    - predicted impact/ratio: printed before the gate; pregate.require(ratio to the S1 L-to-L drift, >= 10).
- **Cost:** code about 3-4 h; compute < 1 h to L 24 and about 1-2 h at L 32 (dense; peak about 3 GiB). 1 process, through the guard and load_wait.
- **G4-K.5c PLAN (Bridge-approved option a, 23:50):** L128 W4 on the Air with 4 processes (--part i/4); L128 W2 on the Mac with 1 core, in parallel, through the launch guard and the Mac's load checks.
  - The Air pilot (2 nodes per process, all 4 up) decides the Air projection; 1.5x (measured at 7 of 8 cores) is only a prior. If the pilot projects the W4 run past 72 h: report before continuing past the pilot (it goes to Sumit).
  - (d) holds on both machines: STOP-file pause, checkpointed resume.
  - SRc L128 (W2, W4) still gates both rows.
- **Sumit (relayed by the Bridge, 2026-12-01 00:07 IST):** 72 vs 84 h is fine, so the 72 h cap is lifted for L128 (up to about 84 h). Split (a) is kept (faster, and the Air part stays inside the Thu 3 Dec 23:59 hand-back). If the Air pilot projects past about 84 h or past the hand-back: REPORT with the projection and CONTINUE (no stop at the pilot); unfinished nodes pause and resume on the Mac under (d).
- **Sumit's standing Mac rule (via the Bridge, 2026-12-01 00:12):** every Mac launch leaves >= 2 of 10 cores free at all times (fleet <= 8 cores), with load checked at launch (uptime + ps). My Mac launches go through tools/load_wait.sh (limit 7.5 <= 8). The L128 W2 Mac process (1 core) launches only through it; if it would break the margin, I ask the Bridge first.
- **CORRECTION (Bridge, 00:13, Sumit's word):** the 2-free-core rule applies only during daytime office work, after Sumit says so (relayed). Until then, including overnight, all 10 Mac cores are available, under the usual load and memory checks; ask before any long full-load stretch. My 1-core launches stay behind load_wait (7.5) regardless.

### Record: L64 W4 E_input (G4-K.7b) and READ (2026-12-01 00:22 IST)
- **EINPUT2 64 4:** per-panel rho runs from 7e-11 to 9e-8; E_input = 6.17e-8 abs (1.7e-9 rel). My prediction (about 1e-9 to 1e-8 rel) holds.
- **READ (shared helper; guard OK at ade9a1a):**
  - **R2(L64, W4) = 1/2 C[g - Tr M] = -37.14905634187** (per Ny -0.5804540053), on the truncated line, cpts 24;
  - Term B + 1/2 C[g] = -37.14905634928, so the forms agree to 2.0e-10;
  - E_float 3.0e-6, E_input 6.2e-8, last panel 7.8e-15, cancellation 1.00;
  - **criterion 8.24e-8 of |R2| against 2e-6: PASS.**
- **My slip:** chain5's READ was REFUSED by the guard (HEAD ade9a1a != 2827c2d) because I committed the L128 memory-probe runner while chain5 was running, after saying I would hold commits. The guard did its job; READ was re-run through the guard at ade9a1a.
- **Both L64 rows are complete and pass their error criteria.**
- **G4-K.5c code (applied after chain5; no running process uses these scripts):**
  - SRC takes [L] [W] with runcfg (smoke: L12 W2 SRc PASS 4.5e-11);
  - the row RUN takes --part i/n (interleaved) and a STOP_REQUESTED file (smoke: --part 1/3 did 8 of 24 nodes; STOP paused before any node).

### Record: L128 launch state (2026-12-01 00:25 IST; Bridge GO a + b)
- **SRc L128 on the Mac:** W2 pid 39705 and W4 pid 39838; guard OK at 9b2b728, 00:24:01 / 00:24:04; load 4.5.
- **Air deploy:** git bundle of main, scp, clone into ~/Github/fleet-air/corner_function_9b2b728, checkout 9b2b728 (clean). **12 of 12 files verified identical in sha256 + mode** against the Mac list. venv ~/Github/fleet-air/.venv (numpy 2.4.3 / scipy 1.17.1); CUSPIS env count 0; memory 71% free at 00:24.
- **Guard and output:** the clean-tree check covers only top-level scripts/*.py|*.sh and tools/*.py|*.sh. Node JSONs (scripts/exp081d_results/...) are ignored, so the 4 launches are order-independent.
- **Air launcher ~/Github/fleet-air/l128_w4_launch.sh (outside the repo):**
  - refuses if CUSPIS_* is set;
  - waits for 0 ansatz-air-b2fix processes on two checks 300 s apart (read-only ps; 12 at 00:25);
  - waits for the marker SRC_PASSED_9b2b728 (written by me only after SRc PASSES);
  - requires memory_pressure free >= 50%;
  - then 4 x guarded_launch.sh 9b2b728 RUN 128 4 ... --part i/4.
- **The Mac W2 row** launches after SRc passes, through load_wait + the guard.

### Record: SRc at L128 (G4K_SRc_L128_W2/W4.out) and the L128 launches, 2026-12-01 02:56 IST
- **SRc L128: PASS.**
  - W2: e = 7.78e-9 (1/2 C[Tr M] = +12.59770430883, C[TB] = -12.59770440685; 6008 s).
  - W4: e = 4.40e-9 (+67.61646856621 / -67.61646826877; 8631 s).
  - Plant e = 1.00e-5 (= prediction).
  - Watch item: the W2 residual grew from 9.3e-10 (L64) to 7.8e-9 (L128), close to the 1e-8 tolerance. It passed as registered. A likely source is the residue-input / quadrature floor growing with L (unverified); it is weight-relevant for an L256 extension, if ever.
- **Launches (all guard OK at 9b2b728; config echoes match):**
  - Air W4 parts 0-3: pids 92888 / 92994 / 93100 / 93204 at 02:55:14-20 (B2-7 cleared on two checks; memory_pressure free 71%; SRC_PASSED marker written by me after the PASS).
  - Mac W2: pid 83031 at 02:56:11 (load_wait: load 3.7).
- Pilot = the first 2 completed nodes per Air process; then the projection is reported (and the run continues, per Sumit). 25% check-in after about 25% of each process's nodes.

### Gate-parity check (Bridge rule after tabula §215b; 2026-12-01 03:52 IST): every target gate also runs in each control, or is listed target-only with a reason
- **(1) Row self-check |F64 - F32| <= E(64) + E(32) (G4-K.5b / 5c; targets L64 / L128):**
  - Its control k3w (dense n 16 / 24 W4, G4-K.4b) ran under the SAME rule (same Ek code) and FAILED (the small-torus power-law tail; recorded).
  - The targets pass because their tail is tiny, but that is certified by a DIFFERENT gate: probe D (T32 <= 1e-8 rel, G4-K.8 / 8b) at L64 and L128.
  - Parity statement: on L64 / L128 the self-check holds; it is supported by probe D, not by k3w. On small W4 tori the self-check rule FAILS, so it is NOT a geometry-independent certificate.
  - A tail term is not added post hoc (no reshaping). The pair (probe D + self-check) is the certificate at each production L, and probe D must run at every new L before its rows (it did for L64 and L128).
- **(2) The criterion E_float + E_input + remainder <= 2e-6 |R2| (G4-K.3 / 7 / 7b): TARGET-ONLY.**
  - Reason: it is an error budget on the C-line-integrated production R2; the controls (k1-k6, k2w / k3w / k6w, SRc) are node-level or identity-level and have no R2 to budget.
  - Its component models (Ek, E_input) were exercised in controls: Ek in k3w / k2w, the E_input perturbation in the EINPUT smoke.
- **(3) G4-R2 (n = 2), AMENDED before any code:**
  - The free control (c1) now also runs the TARGET's pipeline and rule: the same three-window a + b/L + c/L^2 extrapolation and scheme handling on our free kappa_2(2,4), and the same agreement rule against Neon's free extrapolated value 0.016535, i.e. |ours - 0.016535| <= 2 sqrt(sigma_ours^2 + sigma_N^2).
    - derived from: the target rule (G4-R2), applied verbatim. sigma_N is not given by Neon for the free value, so sigma_N = 0 here, which makes it the stricter case.
  - The per-L 1e-6 comparison stays as an additional diagnostic.
  - If the free control FAILS the target rule while the per-L values agree, the extrapolation itself is suspect and the target reading is not trusted.
- **Unaffected (parity holds):**
  - the SRc tolerance (1e-8) and the READ sum-rule flag (1e-8, the same helper / threshold);
  - the runcfg / guard / pregate mechanisms (the same code everywhere);
  - the k1' / k1'' / k1p matvec gates (the controls ARE the gates).

### Record: the Air PILOT for L128 W4 (2026-12-01 07:57 IST; 2 nodes per process, all 4 up)
- **Air node time:** 140.3-142.5 min per node, all 8 pilot nodes (panel [0, 0.5]); RSS 0.57-0.61 GiB; Air load 4.9-5.5; memory 42% free.
  - The Mac-equivalent for this panel is about 49 min (L64 measured 2.75 min x the measured L64 -> L128 ratio of about 17.8). **The Air is about 2.9x slower per core under 4-way load**, worse than the 1.5x prior (ansatz's B2-7).
- **Projection:** L64's per-panel profile puts the mean node at about 1.45x the first panel, so about 205 min. 42 nodes per process gives **about 143 h (about 6.0 d) per process.**
  - This is FAR past the Thu 3 Dec 23:59 hand-back (about 69 h after launch) and past about 84 h.
  - By the hand-back, about 20 of 42 nodes per process (the small-s half) will be done.
- **Mac W2:** 10.8-11.1 min per node in panel [0, 0.5] (8.9x the L64-based flat projection); the row about 25 h (L64 1.64 h x the measured 15x); ends about Wed 04:00.
- **Per Sumit: REPORTED, and the run CONTINUES.**
- Options to the Bridge:
  - (A) As is: the Air does the small-s half by the hand-back; the rest resumes on the Mac (about 120 h Mac single, about 30 h on 4) -> about Sat.
  - (B) Mac W4 processes NOW, taking nodes from the TOP of the s-grid downward (needs a small --reverse runner option; a new commit for the Mac only, with the Air unchanged at 9b2b728). Air node JSONs are synced to the Mac before each Mac node, and the runner skips existing nodes. With 3 Mac processes the combined rate is about 0.052 nodes/min, so W4 ends about 54 h after launch (about Thu 09:00), BEFORE the hand-back. Duplication is limited to the meeting point.
  - (C) Move W4 entirely to the Mac (5 processes, about 40 h); the Air's finished nodes are kept.
  - Recommendation: (B).

### G4-K.5d Amendment to G4-K.5c (Bridge approval of option B), registered before the --reverse code (2026-12-01 07:58 IST)
- **Outside view, added:** the Air pilot measured about 2.9x the Mac per core under 4-way load (140-142 min per node in panel [0, 0.5] against a Mac-equivalent of about 49 min). The ansatz-based 1.5x prior did not transfer.
- **Two-sided split for L128 W4:**
  - the Air keeps its 4 processes, UNTOUCHED at 9b2b728 (ascending, --part i/4);
  - the Mac adds 3 processes running scripts/exp102_g4k_row_v2.py, a COPY of exp102_g4k_row.py (so the running W2 row's script is never edited) with:
    - --reverse (walk the grid from the top),
    - --only S (compute a single node, for the reproducibility check),
    - --tag T (write to g4k_row/L128_W4_T);
  - the Mac processes are RUN 128 4 ... --part j/3 --reverse.
  - **The diff to the original touches ORDER and OUTPUT LOCATION ONLY:** no change to any node computation, path, tolerance or gate (the diff stat goes in the commit).
- **Merge rule (Bridge):**
  - a bidirectional rsync loop (every 10 min, node_*.json only, --ignore-existing) between the Air and the Mac L128_W4 directories, so each runner skips nodes the other has finished;
  - when both sides produce the same node, the FIRST COMPLETED copy is kept, and the other is compared and logged as an extra reproducibility point. Never averaged.
  - When the union covers all 168 nodes, STOP_REQUESTED is written on both sides.
- **Cross-machine reproducibility check (FIRST Mac W4 node; nothing is merged until it passes):** recompute an Air-finished node (s 0.0012, part 0) at the new commit with --only 0.0012 --tag repro, and compare with the Air JSON.
  - Sum_k m_k F_k: |Mac - Air| <= E_node(Mac) + E_node(Air), the two computations' per-node Ek budgets (Sum_k m_k E_k).
    - derived from: G4-K.3's per-Ritz-value float model, one budget per computation (Bridge: "within that node's E_float budget"; bitwise is not expected across chips).
  - TrM and TB: <= 1e-10 rel.
    - derived from: deterministic FFT / contraction sums of about 1e5 terms in float64 (about 1e5 u, about 1e-11), x10 for different BLAS / FFT orderings across chips.
  - If it FAILS: stop the Mac W4 processes and report.
- **New projection:** Air 4 x (1 node / about 205 min) + Mac 3 x (1 node / about 92 min at large s) is about 0.052 nodes/min. 168 nodes is about 54 h after the 02:55 launch, i.e. **about Thu 3 Dec 09:00, before the 23:59 hand-back.**
  - derived from: the Air pilot (measured) and the Mac L128 W4 time (measured 69 min at s 3) x L64's per-panel profile.
- **Mac load:** 1 (W2) + 3 (W4) = 4 of my processes (Bridge: fine overnight). If the office rule turns on, running processes continue, and no new Mac process may break the 2-core margin.
- **Control coverage (unchanged from G4-K.5c, plus the reproducibility check):**

| control | L128 W4 (Air part) | L128 W4 (Mac part) |
|---|---|---|
| SRc L128 (G4-K.4b) | PASS (7.8e-9 / 4.4e-9) | PASS (same) |
| probe D (m 32) | L128 (A) m* 32 | L128 (A) m* 32 |
| in-row self-check | s 3 / 6 / 9 / last | s 3 / 6 / 9 / last |
| cross-machine reproducibility | reference node (s 0.0012) | recompute at the new commit |
| runcfg / guard | 9b2b728 | new commit |

### Record: the cross-machine reproducibility node (G4-K.5d), 2026-12-01 09:01 IST. FAILED AS REGISTERED -> option (B) NOT started
- Node s = 0.001203195001 (L128 W4): Air (9b2b728, 140.9 min) vs Mac (38842be, 55.9 min; Mac RSS 0.92 GiB).
- **F_node:** Air -25.35813843214211, Mac -25.35813843222123, |d| = 7.91e-11 (3.1e-12 rel) against the registered E budget 3.06e-13: **FAIL.**
  - Worst sector |dF_k| is 1.8e-11 (k 0).
- **TrM** rel 3.3e-14, **TB** rel 0 (tol 1e-10): PASS.
- Per G4-K.5d: no Mac W4 processes started (none had); the merge loop NOT started; the Air continues untouched. Reported to the Bridge.
- **POST-RESULT diagnosis (an incompletely derived tolerance, mine):** the registered budget counted only the per-Ritz-value eigenvalue floor (Ek). It OMITTED input rounding: the kernels (G0, M, K) are computed independently on each chip, so they differ at the u level. That is exactly what E_input's perturbation measures.
  - At L64 W4, the same panel [0, 0.5], the measured relative input sensitivity is rho = 7.1e-11 (G4-K.7b, EINPUT2 64 4). The cross-chip difference, 3.1e-12 rel, is about 20x BELOW it: consistent with input rounding, not a defect.
  - The 3.06e-13 budget was too tight by construction; this belongs to the gate-parity / derived-tolerance lessons.
- **Proposed re-registration (needs the Bridge):** cross-machine tolerance = E_node(Mac) + E_node(Air) + 2 rho_panel |F_node|.
  - derived from: two independent computations, each with the per-Ritz floor (G4-K.3) plus input-rounding sensitivity at relative 2u (G4-K.7b).
  - rho_panel taken from L64 W4's measured panel value, or better measured at L128 by one EINPUT-style perturbation at this node first (about 3 x 56 min Mac).
  - Under it the observed 7.9e-11 would pass (2 x 7.1e-11 x 25.4 = 3.6e-9), but that is post hoc. So the Bridge rules, and a FRESH node is used for the re-check.

### G4-K.5e Amendment: the cross-machine tolerance (Bridge approval), registered BEFORE any measurement (2026-12-01 09:05 IST)
- **Reason (post-result):** the G4-K.5d reproducibility node (s 0.0012) FAILED its registered budget (7.9e-11 vs 3.06e-13), which omitted input rounding. **That node's FAIL stands and is NOT re-graded.**
- **New cross-machine tolerance:** |F_node(Mac) - F_node(Air)| <= E_node(Mac) + E_node(Air) + 2 rho_panel(L128) |F_node|.
  - derived from: two independent computations, each carrying (a) the per-Ritz-value float floor (G4-K.3 Ek) and (b) input-rounding sensitivity at relative 2u (the G4-K.7b perturbation). rho is measured at L128, NOT borrowed from L64.
  - The TrM / TB tolerance is unchanged (1e-10 rel; derived from: G4-K.5d, deterministic sums x10 for chip orderings).
- **rho_panel(L128) measurement:** mode RHO in exp102_g4k_row_v2.py at node s 0.0012 (panel [0, 0.5]). 3 draws of M_c -> M_c o (1 + 2u xi), xi symmetric uniform [-1, 1], seeds [L, W, round(s * 1e6), d, 13]. rho = max |F_d - F_0| / |F_0|.
  - F_0 is the Mac repro node's F (computed at 38842be). The RHO mode adds code but changes no node computation, so F_0 is the same deterministic Mac computation.
  - 3 parallel single-core processes, about 56 min, under load_wait.
- **Re-check on a FRESH Air-finished node** that no one has compared: s 0.0063 (Air part 1's first node), Mac recompute with --only 0.0063 --tag repro2, using the same panel's rho (both nodes are in [0, 0.5]).
  - PASS: start (B) as approved (G4-K.5d).
  - FAIL: report; (B) stays off; the Air plan (A) continues.
- The Mac W2 row continues untouched. Projected W4 end with (B): about Thu 13:00.
- **Office rule ON (Bridge, 10:17 IST):** new Mac launches leave >= 2 cores free (<= 8 busy, counting running jobs). The queued lane jobs go through load_wait (load + 1 <= 7.5): compliant. **Option (B), if the re-check passes:** start only as many Mac W4 processes as keep 1-min load + new <= 8 (up to 3), each through load_wait; HOLD the rest and tell the Bridge. No squeezing.

### Record: the G4-K.5e re-check PASSES, and option (B) is started (2026-12-01 12:06 IST)
- **rho_panel(L128, [0, 0.5]) = 2.571e-11** (draws 2.57e-11 / 6.61e-12 / 2.42e-11 against F_0 = the Mac repro node; 67.8-72.3 min each). L64 W4, same panel: 7.1e-11.
- **FRESH node s 0.006317861007:** |F(Mac) - F(Air)| = 1.25e-11 vs tol 1.30e-9 (E 3.1e-13 + 2 rho |F| 1.3e-9). TrM 7.0e-14, TB 0. **PASS** (comparison script 0a45164, sha256 cb51531c..., matching the Bridge log).
- **(B) STARTED, sized to the office rule (load + new <= 8):**
  - the merge loop (first sync: union 12 of 168, all Air);
  - 3 Mac processes RUN 128 4 ... --part j/3 --reverse (exp102_g4k_row_v2.py, guard OK at 0a45164), started 12:02:19 / 12:03:34 / 12:04:49 at loads 4.5 / 5.3 / 6.1. Load afterwards 7.0 (>= 2 cores free).
- **Rough revised projection:** Mac large-s nodes about 100-140 min (69 min at s 3, x1.5-2 at large s); Air about 141+ min, rising with s. Combined about 0.045 nodes/min, so the remaining 156 nodes take about 58 h -> about Thu 22:00, close to the 23:59 hand-back. It is pinned down at the 25% check-in; anything unfinished at the hand-back resumes on the Mac (d).

### Record: office rule OFF (Bridge, 2026-12-01 evening; noted 21:15 IST)
- New Mac launches no longer need 2 cores free; the RAM guard, the summed niced CPU check (10 cores) and staggering apply. Running jobs unchanged.
- **Measured at 21:12:** union 37/168 (no change since 20:35). Mac W4 reverse nodes at s about 15: 158-164 min each (L64 same s: about 5 min); values scale x2.00 with L (F -8.675e18 vs -4.324e18), as an extensive quantity should. That is slower than the 100-140 min used in the 12:06 projection, so the Thu 22:00 estimate is optimistic.
- **Niced CPU now:** my 4 + 2 other jobs (pids 29390, 56779) = about 6 of 10 cores; free memory 58%. There is room for 2-3 more 1-core processes.
- **No new process launched.** Adding Mac W4 processes changes the registered G4-K.5d split, so it goes to the Bridge as a proposal at the 25% check-in, with the measured pace.

### Record: L128 W4 25% check-in (2026-12-01 22:45 IST), sent to the Bridge
- **Union 42/168:** Air 32 (s 0.0012-0.727), Mac 10 (s 14.38-15.99). No duplicates, no lost nodes, 0 PAUSE.
- **Node times:** Air 140-154 min (flat over s 0-0.73); Mac 150-169 min at s 14-16. Mac W2: 65 nodes done, about 23 min each.
- **Projection (unverified, simple model of the two lanes meeting):** 45 h (flat times) to 53 h (L64 cost profile), i.e. Thu 20:00 to Fri 04:00, against the Thu 23:59 hand-back (49 h away).
- **Proposed (not launched; awaiting the Bridge's go):** G4-K.5f, two extra Mac lanes (v2 --only S, guarded chain, skip-existing) walking the middle of the grid downward. Model: 46 h (profile) / 39 h (flat).

## G4-K.5f (registered 2026-12-01 ~23:00 IST, BEFORE any launch): two extra Mac lanes for the L128 W4 row
*Bridge: approved in principle at the 25% check-in. Lanes start only on the Bridge's "start" message, after ansatz's 4-core job.*
- **Change to the G4-K.5d split:** the Air's 4 lanes (bottom-up, at 9b2b728) and the Mac's 3 reverse lanes (top-down, at 0a45164) are untouched. Two more Mac lanes, C0 and C1, are added (laneC.sh). Each walks a fixed list downward, interleaved:
  - C0: grid indices 120, 118, ..., 32 (s 9.007219170004 to 0.783103246187, 45 nodes);
  - C1: 119, 117, ..., 33 (s 8.992780829996 to 0.842478660152, 44 nodes).
  - Lists: laneC0_nodes.txt / laneC1_nodes.txt, built from the L64 W4 node files, which use the same grid (all 89 names verified to match).
- **Why index 120 (s 9.0), not the exact middle (index 95):** in the meeting model, starting at index ≥ 120 gives 38.7 h (L64-profile costs) / 36.5 h (flat costs), against 43.7-45.9 h / 39.1 h for indices 90-100. The cost rises with s, and this way the Mac, which is about 1.8-2.9x faster, takes more of the expensive top. **Unverified (model only);** re-projected at the 50% check-in with measured times.
- **Computation:** exp102_g4k_row_v2.py RUN 128 4 0 0.5 1.5 3 6 9 12 16 --only S --tag cK, one node per process. No change to any node computation, path, tolerance or gate (the same file as the 3 Mac lanes).
  - Output goes to g4k_row/L128_W4_cK. v2 os.replace()s its node file, so in a shared directory a duplicate would overwrite the first copy.
  - The lane then moves the node into the main directory with a no-overwrite rename. A temp name keeps the file invisible to the merge loop's node_*.json pattern until it is complete.
- **Per-node gates (in code; waits re-checked every 300 s, never a kill):**
  - CPU: summed niced %CPU + 100 ≤ 900 (tools/cpu_wait.sh --check, as the Bridge set it).
  - RAM: free ≥ 5.3 GiB (my 4 GiB floor + 1.3 GiB for one L128 W4 process, RSS ≤ 1.05 GiB measured).
  - Stagger: a shared launch lock (mkdir), held from the gate check until 120 s after launch.
  - Every launch goes through tools/guarded_launch.sh at the commit that carries this registration.
- **Duplicate rule (unchanged from G4-K.5d):** the first copy in the main directory is kept. A later copy stays in its own directory (L128_W4_cK, or airsync/ for the Air), and its |dTrM| and |dTB| are logged in laneCK.log. Copies are compared, never averaged.
  - Expected only where C0/C1 meet the Air's upward front. An Air node in flight is invisible to the Mac until it finishes and syncs.
  - The Mac's reverse lanes trail C0/C1 from above at a 3-vs-2 node rate. In the model they close a 38-node gap in about 117 h, so they never meet an in-flight C node during this run.
- **STOP / merge interplay:**
  - STOP_REQUESTED in the main Mac directory (written by the merge loop when the union reaches 168) ends each C lane before its next launch. A node already in flight finishes and is merged, or logged as a duplicate.
  - The Air's STOP_REQUESTED at Thu 23:30 (hand-back) is unchanged and touches only the Air.
  - The C lists reach down to index 32, the Air's front at the 25% check-in. So after the hand-back, every node the Air left undone lies on a C list (or on the Mac reverse lanes above 120) and is finished on the Mac with no new launch.
  - The merge loop (pid 30107) is unchanged; rsync errors after the hand-back are logged, and its union count stays valid.
- **A failed launch or a non-zero exit stops that lane (logged).** A crash is a bug to investigate, not a node to skip.
- **Controls (both run before any launch, outputs kept):**
  - tools/cpu_wait_selftest.sh: **5/5 PASS**. Limit 0 waits; limit 1e5 launches; a niced busy loop raises the sum (+103); an un-niced one does not (-0.5); the exit code passes through.
    - First run: 4/5 FAIL on "niced busy raises sum > 50" (+31 only). The check was wrong, not the gate: macOS ps %cpu is a decaying average, and 8 s was too short. The window became 30 s, then 5/5.
  - laneC_selftest.sh (stub python and guard, scratch directory): **15/15 PASS**. It covers skip-existing, merge from the tag directory without relaunch, launch + merge, a duplicate logged with the main copy kept (planted duplicate: main TrM 2.5000001 vs lane 2.5; predicted impact/ratio: |dTrM| = 1.000e-07 exactly, |dTB| = 0; logged 1.000e-07), no temp files left, lock released, FAIL stops the lane, STOP ends the lane, and the RAM and CPU gates each hold a launch.
- **Stop criteria:** each lane ends when its list is done, when STOP_REQUESTED appears in main, or on a failure. No time cap. 50% check-in at union ≥ 84, with a measured re-projection.
