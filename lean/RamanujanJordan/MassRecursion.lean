import Mathlib

/-!
# Geometric induction steps for the stationary-mass recursion (blind draft, never compiled)

Abstract real-sequence lemmas used by the Phase VIII-C argument:
`geom_upper`: if `f (a+1) <= rho * f a` for all `a >= j` and `f j <= c`, then `f (j+n) <= c * rho^n`.
`geom_lower`: if `f (a+1) >= f a / 2` for all `a >= j`, then `f (j+n) >= f j / 2^n`.

These say nothing about the Collatz chain. The statements that feed them (the class-level supersolution
`F_j w <= rho w`, and `M_{a+1} >= M_a / 2` from `pi(x) >= pi((2x-1)/3)/2`) are paper arguments plus an
integer certificate computed outside Lean; none of that is formalized here.
-/

namespace RamanujanJordan.MassRecursion

theorem geom_upper (f : ℕ → ℝ) (ρ c : ℝ) (j : ℕ) (hρ : 0 ≤ ρ) (h0 : f j ≤ c)
    (hs : ∀ a, j ≤ a → f (a + 1) ≤ ρ * f a) : ∀ n : ℕ, f (j + n) ≤ c * ρ ^ n := by
  intro n
  induction n with
  | zero => simpa using h0
  | succ n ih =>
    have h1 := hs (j + n) (Nat.le_add_right j n)
    show f (j + n + 1) ≤ c * ρ ^ (n + 1)
    calc f (j + n + 1) ≤ ρ * f (j + n) := h1
      _ ≤ ρ * (c * ρ ^ n) := mul_le_mul_of_nonneg_left ih hρ
      _ = c * ρ ^ (n + 1) := by ring

theorem geom_lower (f : ℕ → ℝ) (j : ℕ)
    (hs : ∀ a, j ≤ a → f a / 2 ≤ f (a + 1)) : ∀ n : ℕ, f j / 2 ^ n ≤ f (j + n) := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    have h1 := hs (j + n) (Nat.le_add_right j n)
    show f j / 2 ^ (n + 1) ≤ f (j + n + 1)
    have h2 : f j / 2 ^ (n + 1) = (f j / 2 ^ n) / 2 := by rw [pow_succ]; field_simp
    rw [h2]
    linarith

end RamanujanJordan.MassRecursion
