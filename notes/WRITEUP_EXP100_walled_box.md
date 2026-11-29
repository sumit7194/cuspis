# The O(N⁰) strip coefficient in a walled lattice box: what EXP-100 shows (2026-11-29) [model: Opus 5.5]

*A short summary for a reader in the field. The full record, with every control and number, is in report.md (EXP-100 part A, part B, step (d), the purity check and the line-2 check), with methods fixed in notes/EXP-100*_registration.md before each result. Every claim carries a grade: verified, partially verified, or unverified.*

## The object
- δκ is the O(N⁰) coefficient of the strip term in the entanglement entropy of the large-N O(N) model at criticality, in D = 3: S ⊃ −(N κ_free + δκ + O(1/N)) L/W.
- On the lattice, δκ comes from the one-loop determinant of the Hubbard–Stratonovich field on the replica geometry. It is computed in a box: Dirichlet (open) walls in x and in Euclidean time t, periodic y, and the entangling cut on the middle t-link.
- δκ is read off a pair of widths (W₁, W₂) = (2k, 4k) by the slope in 1/W. The normaliser is the continuum free value κ_free = 0.0396481 per real scalar.

## Findings (all at k = 1, widths 2 and 4, unless stated)
1. **The free normaliser in the small box is far from converged** (verified). κ_lat/κ_free = 0.43–0.46 in the box used for all earlier ratios. Along a chain that doubles every large-distance length, it rises to 0.952 (k = 1) and 0.995 (k = 2) and is still moving 1.4–1.5% per doubling. All earlier absolute R values are superseded (see the correction notice in README.md).
2. **δκ itself is not converged at large distances** (verified). One doubling of every large-distance length changes δκ(2, 4) from 0.0531 to 0.0838, which is 37% of the larger-box value. Over the same step the free strip coefficient moves 38% relative to the smaller box, while δκ moves 58%.
3. **The shift is almost entirely the coupling-counterterm piece** (verified for the values; the mechanism is from earlier work, EXP-085 to EXP-090):
   - The O(N⁰) term carries the lattice shift of the critical coupling times the box-integrated response of the saddle, Σσ̇.
   - With the box-resolved counterterm, that piece is 97% (smaller box) and 103% (larger box) of raw δκ.
   - Subtracting it removes 114% of the shift.
   - With the bulk (torus) counterterm it removes 80–87%.
4. **The physical residual is a small difference that the walled box does not determine** (verified for the values; unverified as to its limit):
   - After the box counterterm, δκ is +0.0018 then −0.0024, so it crosses zero.
   - After the bulk counterterm it is about −0.03 to −0.05, and it still moves 9–20% of its own value per doubling.
   - Neither its value nor its sign is established.
5. **The box dependence sits in both factors of the counterterm** (partially verified; one step):
   - The response-weighted counterterm rises 30% toward the bulk value.
   - The box integral of the saddle response rises 27%.
   - The response summed per y-layer does not fall with box size at this step.
6. **Machinery checks** (verified, at the stated level):
   - The coincident twist derivative, the input to the saddle response and both counterterms, satisfies the pure-state identity S(A) = S(Ā) site by site, to 1e-12.
   - A proposed identity that would make the box-counterterm-corrected sum a point-split expression does NOT hold for the code's sheet-summed term: it is off by 6–20%, depending on W.
   - Separately, a sliced run reproduces the whole run bit for bit, and runs repeat bit for bit.

## What this does and does not mean
- **It means** the walled box, at the sizes the machine can reach, cannot isolate the physical O(N⁰) strip coefficient. The raw number is dominated by a finite-volume counterterm term, and what is left over is a small, still-moving difference.
- **It does not mean** δκ is zero, negative or ill-defined. Nothing here reaches k ≥ 2 or the continuum, and nothing tests the walls' own large-N saddle, which this code does not include.
- **An argued, unverified possibility:**
  - In infinite volume the zero-momentum bubble diverges, B₁(p) ∝ 1/|p| in D = 3.
  - Then the summed saddle response vanishes, and the coupling counterterm drops out.
  - If so, the dominance in finding 3 is a finite-volume artefact, and an infinite-volume (wall-free) construction would measure δκ directly.
  - The one box doubling measured shows no sign of this yet.

## What would decide the next step
- A two-stage pilot of a wall-free construction is costed but not run; it is the go/no-go for any multi-day rebuild:
  1. The free strip coefficient in infinite volume. It must match the large-box extrapolation, κ_lat(2, 4) ≈ 0.96 κ_free (itself an inference from the chain's tail, unverified).
  2. The window convergence of the σ-side traces around the cut, with Σσ̇ → 0.

## Addendum: EXP-101, the wall-free pilots (2026-11-29)
- **The free strip coefficient in infinite volume** (verified). On an infinite lattice in x, t and y (y by momentum quadrature, the twist as an exact low-rank update), κ_lat/κ_free is:
  - 0.9605 for widths (2, 4);
  - 1.0032 for widths (4, 8).
  - Both lie inside the bands set in advance from the large-box chain, and they match its extrapolation. The infinite-volume machinery reproduces the free known answer.
- **The saddle-term piece alone does not converge with window size** (the registered outcome is verified; the reason is partially verified).
  - On a large torus (periodic x, antiperiodic t) with y infinite, the counterterm-subtracted saddle term on the width pair reduces exactly to a window sum of the coincident twist derivative.
  - That sum keeps growing with the window radius: its per-doubling change stays near 0.3–0.4, and it gets worse, not better, as the torus grows.
  - An earlier version with a short periodic y-direction was dominated by a two-dimensional artefact of the zero-momentum sector. Taking y infinite removed it.
  - An argued, unverified reason: far from the strip, the strip looks like a line, and the twist derivative falls only like W/r².
- **Caveat** (unverified either way): this tests one piece of the O(N⁰) sum, not the whole. Its large-distance growth could cancel against the other two pieces (the explicit replica derivative and the twisted-determinant integral), which were not computed. So it is NOT shown that δκ diverges in infinite volume.
- **Decision:** the registered stop was reached. Sumit chose to continue to a test of the full sum, with the counterterm.
- **Open questions:**
  1. Must each piece of the O(N⁰) sum be infrared-finite on its own, or only their sum?
  2. Is the far-field W/r² behaviour of the coincident twist derivative correct?
  3. Is the 4% free deficit at widths (2, 4) the expected lattice correction?
  4. Is an antiperiodic-in-t torus acceptable for infrared tests of these pieces, given that it prepares a mixed state?
