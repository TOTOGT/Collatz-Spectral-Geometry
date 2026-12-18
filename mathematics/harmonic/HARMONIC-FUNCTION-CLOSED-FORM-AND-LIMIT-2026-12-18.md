# Closed form of the harmonic function, resolution of the offset, and the limit at L = 12,000 (2026-12-18)

Provenance: the L = 12,000 values, the quadratic extrapolation claim and the characteristic polynomial 16 z^43 - 43 z^16 + 27 arrived in a pasted message. Everything below was recomputed here independently. Status: numerical-certificate computation in 60-digit arithmetic (section 2; checks residuals, not a proof), float64 recurrences (section 1), numerical conjecture for the limit law (section 3). The positive-bridge limit theorem is NOT proved. No Lean. No novelty claim. No certificate changes. Kernel-verified count 0.

## 1. Bias to L = 12,000
The scaled recurrences (A/2^L, B/2^L, C/2^L, U/2^L in float64) reproduce the exact integer tables for all L <= 1320 to 1.1e-16 (bias_float_12000.py). Values at slack class s0 = 7: L=460 0.072653896, L=1320 0.069978364, L=3986 0.068952689, L=7985 0.068691711, L=11984 0.068604283. These are the pasted numbers. Exact big-integer evaluation at L = 12,000 was not run (float64 only beyond 1320).

## 2. Closed form for the positive killed-walk harmonic function (new)
The reversed slack walk moves +27 w.p. 16/43 and -16 w.p. 27/43 and is killed at slack <= 0. A harmonic function satisfies 43 h(s) = 16 h(s+27) + 27 h(s-16) for s >= 1 with h = 0 for s <= 0. Its characteristic polynomial is 16 z^43 - 43 z^16 + 27 = 0 (multiply the recurrence ansatz z^s by z^16).
Roots (60-digit mpmath polyroots; h_exact_roots.log): 15 roots strictly inside the unit disk, 26 strictly outside, z = 1 a double root (nothing else on the unit circle). Seeking h with at most linear growth, h(s) = a s + b + sum over the 15 inside roots c_z z^s for s >= -15, and imposing h = 0 on s = -15..0 gives 16 linear conditions on 17 unknowns: the null space has dimension exactly 1 (count matches the prediction: 17 - 16). The solution is real after normalisation (|Im h(s)/h(7)| < 2e-59), satisfies the recurrence for s = 1..399 to 4e-57, and is positive: min h(s)/h(7) = 0.8134 over s <= 3000. The slowest correction decays like 0.9823^s, so h(s) = a (s + 6.78891) up to an exponentially small term (a/h(7) = 0.063963). This answers the question of which roots enter: exactly the 15 inside the disk, plus the double root at 1 (linear part), with the 16 boundary conditions h(-15..0) = 0. Positivity of the solution was verified numerically up to s = 3000, not proved for all s. That this is THE positive harmonic function (uniqueness among positive solutions) was not proved here (a Martin boundary argument would be needed).
Values h(1..12)/h(7): 0.81340, 0.82070, 0.82986, 0.84270, 0.86611, 0.99168, 1, 1.01015, 1.02366, 1.04520, 1.10490, 1.11359.

## 3. The offset is resolved
My earlier h came from an iterative scheme truncated at finite depth; its relative error against the exact closed form is 1.2e-3 for s <= 300 (and larger above), which accounts for the -1.7e-4 offset in the note of 2026-12-18. With the exact h, the a = 1 class limits (per slack class s0, weights w_m proportional to h(s0 + 43 m) (16/27)^m, term probabilities g(e) h(s + 27e - 16)/h(s)) and the quadratic-in-1/L extrapolation of the float tables over L in [3000, 12000] agree to 5.15e-8 at worst over all 43 classes (all differences about -4e-8 to -5e-8, same sign: a small systematic cubic-order or window effect, not investigated; limit_exact_h.log; the pasted message reported 2.5e-8, a different fit window may explain the difference). The s0 = 7 limit is 0.068428752. Plateau ranges of the limits: 1-5 0.06507-0.06516; 6-10 0.06841-0.06859; 11-16 0.06899-0.06935; 17-26 0.05651-0.05671; 27-32 0.05611-0.05631; 33-37 0.04927-0.04962; 38-43 0.04774-0.04847 (exact matches to the pasted table). The 1/L coefficient c1 ranges 1.25 to 2.21, again by plateau.

## 4. Plateau boundaries (observation, not derived)
Plateau starts are s0 = 1, 6, 11, 17, 27, 33, 38. All six interior starts are of the form 16 j + 1 (mod 43) or 27 j (mod 43) for j = 1, 2, 3: 17, 33, 6 and 27, 11, 38. The sharpest jump is 16 -> 17 (a final odd letter becomes admissible when s > 16). This pattern was found after seeing the data; with two families and three values of j the match is not a test. It is recorded as a lead for deriving the boundaries from the admissibility conditions of the first three reversed blocks; no derivation is given.

## 5. Not done
1. A proof of the limit law (a positive-bridge local limit theorem with lattice effects). Published local limit theorems for random walks conditioned to stay positive look applicable but their hypotheses were not checked here.
2. Uniqueness of h among positive harmonic functions; positivity of h for all s.
3. a = 2, 3 limits recomputed with the exact h (the a = 2, 3 numbers in the note of 2026-12-18 used the earlier iterative h).
4. Exact-integer (not float) evaluation at L = 12,000.
5. Derivation of the plateau boundaries; Lean formalisation of any of this.

## Correction (appended 2026-12-18, original text above unchanged)
Section 3 above attributes the whole offset to the iterative h. That was wrong: the iterative h accounts for only about 1.9e-5 of the 1.9e-4 discrepancy at s0 = 7; the rest was the linear 1/L extrapolation from L <= 1320. See HARMONIC-FUNCTION-PROBABILISTIC-FORM-AND-REDUCTION-2026-12-18.md section 5.
