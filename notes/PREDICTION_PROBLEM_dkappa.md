# Problem statement for an outside prediction: the O(N⁰) strip coefficient δκ of the 3d O(N) model

*Written 2026-11-30 for a blind prediction test (Bridge / Sumit). It contains NO measured or partial value from this project. Citations were checked at source on 2026-11-30; how each was checked is in brackets. [model: Opus 5.5]*

## 1. The quantity

- **Theory.** The critical O(N) vector model in D = 2+1, at its Wilson–Fisher fixed point, in the 1/N expansion: N real scalars φ_a with the constraint φ² = N/g imposed by a Lagrange multiplier λ, at g = g_c.
- **κ, the strip coefficient.** The ground-state entanglement entropy of a long strip of width ℓ and length L ≫ ℓ is
  S = c · L/ε − κ · L/ℓ + …,
  with ε a UV cutoff.
  - κ is universal. It is also the small-angle limit of the corner function: a(θ) → κ/θ as θ → 0.
  - [CH07, eq. (43): S_univ ≃ −k R/L for an R × L rectangle, R ≫ L; eq. (44): k = (1/π)∫dt Σ c(t). Eq. (41) gives the 1/θ form of the corner term at small angle. Verbatim, via ar5iv.]
- **The large-N structure:** κ_WF = N κ_free + δκ + O(1/N).
  - κ_free is the strip coefficient of ONE free massless real scalar: k ≃ 0.039 [CH07, verbatim]; 0.0397 in [CH09, Table 2; extraction, not read verbatim].
  - The leading term N κ_free is established [WWS17: at order N the EE equals that of N free scalars, eq. (24) for corners; their eq. (39) for κ].
  - **δκ, the order-N⁰ term, is the target.** The natural dimensionless form is **R_D = δκ / κ_free**.
- **How this project computes it (for orientation; no values).**
  - At O(N⁰) the entropy comes from the Gaussian fluctuation of λ in the replica (n-sheeted) geometry. Schematically: the n → 1 continuation of ½ log det of the replica "bubble" kernel B_n = G_n ∘ G_n, relative to n copies of the plane, plus the shift of the λ saddle.
  - Here G_n is the free propagator on the n-sheeted space, and ∘ is the pointwise product.
  - Lattice: cubic lattice; periodic in the strip direction y (via y-Fourier sectors); the transverse (x, τ) plane on large periodic tori L × L; the zero mode excluded; the bulk counterterm for 1/g_c subtracted.
  - **Estimator:** δκ(W₁, W₂) = −[S⁽⁰⁾(W₁) − S⁽⁰⁾(W₂)] / (1/W₁ − 1/W₂) per unit y-length. The width pair cancels the area term.
  - **The number to be predicted is the pair (W₁, W₂) = (2k, 4k) at k = 1**, i.e. widths 2 and 4 lattice spacings, extrapolated to infinite tori (L → ∞).
  - It is therefore a lattice-scale estimate of δκ, not the continuum k → ∞ limit. Lattice corrections at k = 1 are not removed.

## 2. What is known (and what is not)

- **Leading order** is known: κ = N κ_free + O(N⁰) [WWS17]. WWS17 compute NO O(N⁰) term for κ, the corner, the strip or the sphere ["will be of O(N⁰)" for γ_cyl; verbatim].
- **θ → π end of the corner function.** a(θ) ≈ σ(π − θ)², with σ/C_T = π²/24 conjectured for all 3d CFTs [BMW15, eq. (4); verbatim].
  - C_T of the O(N) model is known to O(N⁰): C_T = N C_T,free (1 − 40/(9π² N) + O(1/N²)) [Petkou, eq. (6.7); verbatim].
  - So, IF the BMW15 relation holds, σ's O(N⁰) correction is −(40/9π²) × (one free scalar's σ). This fixes the θ → π end at O(N⁰). It says nothing directly about κ (the θ → 0 end), which is not known to be fixed by C_T.
- **Sphere free energy at O(N⁰):** F = N F_s − ζ(3)/(8π²) + (4/9π²)/N + … [Tarnopolsky, eq. (1.8) and footnote 1; labelled "proposals"; verbatim, arXiv HTML].
- **A corner lower bound** exists [BWK16]: a(θ) ≥ (π² C_T/3) log(1/sin(θ/2)). It grows only like log(1/θ) as θ → 0, so it does NOT bound κ.
- **An internal identity this project relies on (not literature):** the O(N⁰) twist-induced change of the λ kernel satisfies a sum rule linking its trace on the n = 1 line to the saddle-shift term. It was verified numerically in this project, and it is not needed for a prediction.
- **Not known to us:** any analytic, bootstrap, or numerical value of δκ (continuum or lattice) in the literature. If you know one, cite it.

## 3. What would count as a useful prediction, and as a hit

| Kind | Example | Hit if |
|---|---|---|
| **Sign** | δκ > 0 or < 0 | Our final value's error bar excludes 0 and agrees in sign. |
| **Order of magnitude** | R_D = δκ/κ_free in [a, b] | Our value lies in the stated interval. The interval must be no wider than a factor of 3 to count. |
| **Analytic expression** | R_D = (closed form), continuum | It agrees within our error bar plus a stated lattice allowance at k = 1 (you may give one). Otherwise: "continuum only, not testable at k = 1". |
| **Bound** | R_D ≥ … or ≤ … | It is consistent with our value, and is non-trivial (excludes ≥ half of the a-priori range you state). |

- Please state for each claim whether it is meant for the **continuum** δκ or the **k = 1 lattice estimator**. Give your confidence.
- We will grade each claim: right / wrong / already known (with the source) / untestable here.

## References (as checked 2026-11-30)
- [CH07] H. Casini, M. Huerta, *Universal terms for the entanglement entropy in 2+1 dimensions*, Nucl. Phys. B 764 (2007) 183, arXiv:hep-th/0606256.
- [CH09] H. Casini, M. Huerta, *Entanglement entropy in free quantum field theory*, J. Phys. A 42 (2009) 504007, arXiv:0905.2562.
- [WWS17] S. Whitsitt, W. Witczak-Krempa, S. Sachdev, *Entanglement entropy of the large N Wilson-Fisher conformal field theory*, Phys. Rev. B 95 (2017) 045148, arXiv:1610.06568.
- [BMW15] P. Bueno, R. C. Myers, W. Witczak-Krempa, *Universality of corner entanglement in conformal field theories*, Phys. Rev. Lett. 115 (2015) 021602, arXiv:1505.04804.
- [BWK16] P. Bueno, W. Witczak-Krempa, *Bounds on corner entanglement in quantum critical states*, Phys. Rev. B 93 (2016) 045131, arXiv:1511.04077. [Verified in this repo's references.md, full text, 2026-09-04; not re-read today.]
- [Petkou] A. Petkou, *Conserved Currents, Consistency Relations and Operator Product Expansions in the Conformally Invariant O(N) Vector Model*, Annals Phys. 249 (1996) 180, arXiv:hep-th/9410093.
- [Tarnopolsky] G. Tarnopolsky, *On Large N Expansion of the Sphere Free Energy*, Phys. Rev. D 96 (2017) 025017, arXiv:1609.09113.
