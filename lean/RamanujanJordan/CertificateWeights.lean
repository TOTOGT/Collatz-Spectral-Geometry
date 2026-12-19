import Mathlib

/-!
# j = 2: the weights of the class-level operator, computed (blind draft, never compiled)

`wt s c` = total weight `2^-k` (k = 1..6, one full period of 2 mod 9, divided by `1 - 2^-6`, i.e. times 64/63)
of exponents `k` with `2^k s = 1 mod 3` and `((2^k s - 1)/3) = c mod 3`.  This is the definition of the
weights of `F_2` from the paper argument, written in naturals.  The theorem recomputes the six rows of
`Certificate2` from this definition, so the table there is not trusted from Python.
Not formalized: the stationary-mass induction that uses `F_2`.
-/

namespace RamanujanJordan.CertificateWeights

def wt (s c : ℕ) : ℚ :=
  (∑ i ∈ Finset.range 6,
      if (2 ^ (i + 1) * s) % 3 = 1 ∧ ((2 ^ (i + 1) * s) / 3) % 3 = c then (1 / 2 : ℚ) ^ (i + 1) else 0)
    * (64 / 63)

theorem rows_j2 :
    wt 1 1 * 11 + wt 1 2 * 22 = (11 / 21) * 8 ∧
    wt 2 1 * 11 + wt 2 2 * 22 = (11 / 21) * 16 ∧
    wt 4 1 * 11 + wt 4 2 * 22 = (11 / 21) * 11 ∧
    wt 5 1 * 11 + wt 5 2 * 22 = (11 / 21) * 4 ∧
    wt 7 1 * 11 + wt 7 2 * 22 = (11 / 21) * 2 ∧
    wt 8 1 * 11 + wt 8 2 * 22 = (11 / 21) * 22 := by
  norm_num [wt, Finset.sum_range_succ]

end RamanujanJordan.CertificateWeights
