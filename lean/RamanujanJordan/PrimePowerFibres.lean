import Mathlib
/-! UNTESTED DRAFT (module 2 of 7). Elementary identities behind the fibre step over Z/3^a: splitting a sum over `range (m*n)` into blocks, and the
vanishing of the sum over a primitive cube root of unity. Names of Mathlib lemmas used (`Finset.sum_range_add`, `Finset.sum_range_succ`, `mul_eq_zero`) are
recalled, not checked. These are building blocks only. They do NOT yet state the fibre theorem (sum of a 3^b-periodic character over a fibre of x -> x mod 3^(a-1)). -/
namespace RamanujanJordan
theorem cube_root_sum {ζ : ℂ} (h3 : ζ ^ 3 = 1) (h1 : ζ ≠ 1) : 1 + ζ + ζ ^ 2 = 0 := by
  have h : (ζ - 1) * (1 + ζ + ζ ^ 2) = 0 := by linear_combination h3
  rcases mul_eq_zero.mp h with h' | h'
  · exact absurd (sub_eq_zero.mp h') h1
  · exact h'
theorem sum_three_powers {ζ : ℂ} (h3 : ζ ^ 3 = 1) (h1 : ζ ≠ 1) :
    ∑ t ∈ Finset.range 3, ζ ^ t = 0 := by
  have := cube_root_sum h3 h1
  simp [Finset.sum_range_succ]
  linear_combination this
theorem sum_range_mul (g : ℕ → ℂ) (m n : ℕ) :
    ∑ i ∈ Finset.range (m * n), g i = ∑ a ∈ Finset.range m, ∑ b ∈ Finset.range n, g (a * n + b) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [add_mul, one_mul, Finset.sum_range_add, ih, Finset.sum_range_succ]
end RamanujanJordan
