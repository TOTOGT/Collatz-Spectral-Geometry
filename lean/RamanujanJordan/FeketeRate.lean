import Mathlib

/-!
# Fekete step for the stationary-mass rate (blind draft, never compiled)

Abstract only. `fekete_rate`: a positive submultiplicative sequence `M` with `M n >= (1/2)^n` has a limit
`l = lim log (M n) / n`, with `-log 2 <= l <= log (M n) / n` for every `n >= 1` (false at `n = 0`: the quotient is `0` there, while e.g. `M n = 2^n` has `l = log 2 > 0`).
`weighted_sum_le`: a nonnegative-weight sum of values bounded by `m` is at most `m` times the total weight
(the shape of the step `pi_{a+b}(x) = sum_y K_b(x,y) pi_a(y) <= M_a * sum_y K_b(x,y)`).

NOT formalized here: that the stationary maxima `M_a` of the Collatz chain are submultiplicative
(paper argument: the b-fold unrolling kernel has total weight pi_b(x mod 3^b)), nor the lower bound
`M_a >= (4/3) 2^-a`; those need the chain and its stationary law.
-/

namespace RamanujanJordan.FeketeRate

theorem weighted_sum_le {Y : Type*} [Fintype Y] (K g : Y → ℝ) (m : ℝ)
    (hK : ∀ y, 0 ≤ K y) (hg : ∀ y, g y ≤ m) :
    ∑ y, K y * g y ≤ m * ∑ y, K y := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun y _ => by nlinarith [mul_le_mul_of_nonneg_left (hg y) (hK y)])

theorem fekete_rate (M : ℕ → ℝ) (hpos : ∀ n, 0 < M n)
    (hsub : ∀ m n, M (m + n) ≤ M m * M n)
    (hlow : ∀ n, 1 ≤ n → (1 / 2 : ℝ) ^ n ≤ M n) :
    ∃ l : ℝ, Filter.Tendsto (fun n : ℕ => Real.log (M n) / n) Filter.atTop (nhds l) ∧
      -Real.log 2 ≤ l ∧ ∀ n : ℕ, 1 ≤ n → l ≤ Real.log (M n) / n := by
  have hu : Subadditive (fun n => Real.log (M n)) := by
    intro m n
    calc Real.log (M (m + n)) ≤ Real.log (M m * M n) :=
          Real.log_le_log (hpos _) (hsub m n)
      _ = Real.log (M m) + Real.log (M n) := Real.log_mul (hpos m).ne' (hpos n).ne'
  have hlog2 : (0 : ℝ) ≤ Real.log 2 := (Real.log_pos (by norm_num)).le
  have hlb : ∀ n : ℕ, -Real.log 2 ≤ Real.log (M n) / n := by
    intro n
    rcases Nat.eq_zero_or_pos n with h | h
    · subst h
      simpa using hlog2
    · have h1 : Real.log ((1 / 2 : ℝ) ^ n) ≤ Real.log (M n) :=
        Real.log_le_log (by positivity) (hlow n h)
      have h2 : Real.log ((1 / 2 : ℝ) ^ n) = -((n : ℝ) * Real.log 2) := by
        rw [Real.log_pow, one_div, Real.log_inv]
        ring
      have hn : (0 : ℝ) < n := by exact_mod_cast h
      rw [le_div_iff₀ hn]
      linarith
  have hbdd : BddBelow (Set.range fun n : ℕ => Real.log (M n) / n) :=
    ⟨-Real.log 2, by rintro _ ⟨n, rfl⟩; exact hlb n⟩
  have ht := hu.tendsto_lim hbdd
  exact ⟨hu.lim, ht, ge_of_tendsto' ht hlb, fun n hn => hu.lim_le_div hbdd (by omega)⟩

end RamanujanJordan.FeketeRate
