# EXP-102 gate (a) DIAGNOSTIC REGISTRATION: locate the 1.7% at B0W4 (s_cut = inf) [model: Opus 5.5]
*2026-11-29. Bridge GO (about 30 min). Registered before any value of these checks. Known: gate (a) at s_cut = inf, B0W4, t0 - T0' = -14.3038 against 2 Tr(B1^-1 Qdot) = -14.5482 (gap -0.244, 1.7%).*

## Checks (each able to fail)
1. **Integer-n known answer for t0's continuation:** at B0W4 (s_cut = inf), the code's continued B_n^(0) (sigma3d.inner_beta0(n), dn off) must equal the HONEST sum (2/n) Sum_{k=0}^{n-1} G^(k/n) o G^(-k/n) at n = 1, 2, 3, to 1e-10 rel (max entry). Also reported at s_cut = 3 (production; descriptive).
   - If n = 2, 3 FAIL at s_cut = inf: the pole-tail continuation (t0's side) is wrong for this pole set (suspect i, residue accuracy, or missing confluent terms).
2. **Single-factor C-line rule:** D_line = 1/2 C[Delta^(a) + Delta^(-a)] against D_poles (s_cut = inf), on the diagonal and the off-diagonal (max rel), and T0'_line against T0'_poles.
   - If they agree to 1e-9, the bare C-line rule is exact for simple poles, so a C-line/pole mismatch can only come from the DOUBLE (confluent) poles of the product Delta o Delta (suspect ii, the Qdot side).
3. **Attribution rule (fixed now):**
   - If (1) passes and (2) passes: t0's continuation is right at integers, and the C-line is right for single factors. The 1.7% is then on the Qdot side (the confluent piece of the product): suspect ii, and the Term B formula needs a correction. To the Bridge.
   - If (1) fails at n >= 2: the 1.7% is on t0's side: suspect i. State the precision fix (the contour radius and nodes for large-s residues).
   - Any other combination: report as found.
4. **Second arm (descriptive):** gate (a) at convention-A W4P4 (gaps 4/4, hT 4, Ny 16), IF all its poles lie inside s_cut = 3. Otherwise state that none was found at k = 1.
