import Mathlib
/-! UNTESTED DRAFT (module 8b), written blind; not compiled anywhere yet.
Dual (threshold) form of the 'sum of the n smallest entries' lower bound used by the Phase VII-G ternary histogram covering test.
`sum_ge_threshold`: for S a subset of T and any real threshold theta,
   theta * |S| - sum_{t in T} max (theta - f t) 0  <=  sum_{s in S} f s.
Choosing theta = the n-th smallest value of f on T makes the left side equal to the sum of the n smallest values (checked numerically for the (4,3,96) classes), so a finite certificate needs only theta and the list of f on T, not a sorting argument.
`sum_ge_threshold_pos`: if the left side is positive then S is not empty (a covering conclusion for a single class).
What this does NOT do: it does not define the histogram H, the window sums, or the class decomposition, and it does not prove that the left side attains the sorted-prefix sum. -/
namespace RamanujanJordan
open Finset

theorem sum_ge_threshold {ι : Type*} (T S : Finset ι) (hS : S ⊆ T) (f : ι → ℝ) (θ : ℝ) :
    θ * (S.card : ℝ) - ∑ t ∈ T, max (θ - f t) 0 ≤ ∑ s ∈ S, f s := by
  have h1 : ∀ s ∈ S, θ - max (θ - f s) 0 ≤ f s := by
    intro s _
    have := le_max_left (θ - f s) 0
    linarith
  have h2 : ∑ s ∈ S, (θ - max (θ - f s) 0) ≤ ∑ s ∈ S, f s := Finset.sum_le_sum h1
  have h3 : ∑ s ∈ S, max (θ - f s) 0 ≤ ∑ t ∈ T, max (θ - f t) 0 :=
    Finset.sum_le_sum_of_subset_of_nonneg hS (fun t _ _ => le_max_right _ _)
  have h4 : ∑ s ∈ S, (θ - max (θ - f s) 0) = θ * (S.card : ℝ) - ∑ s ∈ S, max (θ - f s) 0 := by
    rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul]
    ring
  linarith

theorem sum_ge_threshold_pos {ι : Type*} (T S : Finset ι) (hS : S ⊆ T) (f : ι → ℝ) (θ : ℝ)
    (h : 0 < θ * (S.card : ℝ) - ∑ t ∈ T, max (θ - f t) 0) : 0 < ∑ s ∈ S, f s :=
  lt_of_lt_of_le h (sum_ge_threshold T S hS f θ)

/-- Partition-minimum inequality: a sum of per-component minima lower-bounds the sum of the components at every point. -/
theorem sum_inf_le_sum {ι κ : Type*} (I : Finset ι) (Z : Finset κ) (hZ : Z.Nonempty)
    (F : ι → κ → ℝ) (y : κ) (hy : y ∈ Z) :
    ∑ i ∈ I, Z.inf' hZ (F i) ≤ ∑ i ∈ I, F i y :=
  Finset.sum_le_sum (fun i _ => Finset.inf'_le (F i) hy)
end RamanujanJordan
