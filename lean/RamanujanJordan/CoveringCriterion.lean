import Mathlib
/-! UNTESTED DRAFT (module 8a), written blind; not compiled anywhere yet.
The abstract Cauchy-Schwarz step behind the Phase VII-C collision-energy covering test.
`norm_sum_mul_le`: ||sum a_c b_c||^2 <= (sum ||a_c||^2)(sum ||b_c||^2).
`covering_of_collision`: if 4 E_A E_B < 9 P^2 (P = L^r in the application) then ||sum a_c b_c|| < (3/2) P.
Also: `norm_sum_le_levels` (conductor-resolved bound) and `sum_sqrt_mul_sqrt_le'` (it is never worse than the aggregate bound). All of this is blind and uncompiled.
What this does NOT do: it does not define the exponential sums Sigma_m(c), does not prove the collision-count identity
E_A = 3^Q C_A(3^Q) - 3^r C_A(3^r) (character orthogonality over Z/3^Q, minus the frequencies divisible by 3^q), and does not
connect to Banthia's Theorem 6.3 main term (3/2) L^r. Those are the next obligations. -/
namespace RamanujanJordan
open Finset

theorem norm_sum_mul_le {ι : Type*} (S : Finset ι) (a b : ι → ℂ) :
    ‖∑ c ∈ S, a c * b c‖ ^ 2 ≤ (∑ c ∈ S, ‖a c‖ ^ 2) * (∑ c ∈ S, ‖b c‖ ^ 2) := by
  have h1 : ‖∑ c ∈ S, a c * b c‖ ≤ ∑ c ∈ S, ‖a c‖ * ‖b c‖ := by
    calc ‖∑ c ∈ S, a c * b c‖ ≤ ∑ c ∈ S, ‖a c * b c‖ := norm_sum_le _ _
      _ = ∑ c ∈ S, ‖a c‖ * ‖b c‖ := Finset.sum_congr rfl (fun c _ => norm_mul _ _)
  have h2 : (∑ c ∈ S, ‖a c‖ * ‖b c‖) ^ 2 ≤ (∑ c ∈ S, ‖a c‖ ^ 2) * (∑ c ∈ S, ‖b c‖ ^ 2) :=
    Finset.sum_mul_sq_le_sq_mul_sq S (fun c => ‖a c‖) (fun c => ‖b c‖)
  calc ‖∑ c ∈ S, a c * b c‖ ^ 2 ≤ (∑ c ∈ S, ‖a c‖ * ‖b c‖) ^ 2 :=
        pow_le_pow_left₀ (norm_nonneg _) h1 2
    _ ≤ _ := h2

theorem covering_of_collision {ι : Type*} (S : Finset ι) (a b : ι → ℂ) (P : ℝ) (hP : 0 ≤ P)
    (h : 4 * ((∑ c ∈ S, ‖a c‖ ^ 2) * (∑ c ∈ S, ‖b c‖ ^ 2)) < 9 * P ^ 2) :
    ‖∑ c ∈ S, a c * b c‖ < 3 / 2 * P := by
  have hcs := norm_sum_mul_le S a b
  rcases lt_or_ge ‖∑ c ∈ S, a c * b c‖ (3 / 2 * P) with hlt | hne
  · exact hlt
  have h3 : (3 / 2 * P) ^ 2 ≤ ‖∑ c ∈ S, a c * b c‖ ^ 2 :=
    pow_le_pow_left₀ (by positivity) hne 2
  nlinarith

/-- Per-level Cauchy-Schwarz in square-root form. -/
theorem norm_sum_mul_le_sqrt {ι : Type*} (S : Finset ι) (a b : ι → ℂ) :
    ‖∑ c ∈ S, a c * b c‖ ≤ Real.sqrt (∑ c ∈ S, ‖a c‖ ^ 2) * Real.sqrt (∑ c ∈ S, ‖b c‖ ^ 2) := by
  rw [← Real.sqrt_mul (Finset.sum_nonneg (fun _ _ => sq_nonneg _))]
  exact le_trans (le_abs_self _) (Real.abs_le_sqrt (norm_sum_mul_le S a b))

/-- Comparison inequality: sum_t sqrt(x_t) sqrt(y_t) <= sqrt(sum x) sqrt(sum y), for nonnegative x, y. -/
theorem sum_sqrt_mul_sqrt_le' {κ : Type*} (T : Finset κ) (x y : κ → ℝ)
    (hx : ∀ t, 0 ≤ x t) (hy : ∀ t, 0 ≤ y t) :
    ∑ t ∈ T, Real.sqrt (x t) * Real.sqrt (y t) ≤ Real.sqrt (∑ t ∈ T, x t) * Real.sqrt (∑ t ∈ T, y t) := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq T (fun t => Real.sqrt (x t)) (fun t => Real.sqrt (y t))
  have e1 : ∑ t ∈ T, Real.sqrt (x t) ^ 2 = ∑ t ∈ T, x t :=
    Finset.sum_congr rfl (fun t _ => Real.sq_sqrt (hx t))
  have e2 : ∑ t ∈ T, Real.sqrt (y t) ^ 2 = ∑ t ∈ T, y t :=
    Finset.sum_congr rfl (fun t _ => Real.sq_sqrt (hy t))
  rw [e1, e2] at h
  rw [← Real.sqrt_mul (Finset.sum_nonneg (fun t _ => hx t))]
  exact le_trans (le_abs_self _) (Real.abs_le_sqrt h)

/-- Conductor-resolved bound: group the frequencies by a level function `lvl` with values in `T`. -/
theorem norm_sum_le_levels {ι : Type*} (S : Finset ι) (lvl : ι → ℕ) (T : Finset ℕ)
    (hT : ∀ c ∈ S, lvl c ∈ T) (a b : ι → ℂ) :
    ‖∑ c ∈ S, a c * b c‖ ≤
      ∑ t ∈ T, Real.sqrt (∑ c ∈ S.filter (fun c => lvl c = t), ‖a c‖ ^ 2) *
               Real.sqrt (∑ c ∈ S.filter (fun c => lvl c = t), ‖b c‖ ^ 2) := by
  classical
  rw [← Finset.sum_fiberwise_of_maps_to hT (fun c => a c * b c)]
  refine le_trans (norm_sum_le _ _) (Finset.sum_le_sum (fun t _ => ?_))
  exact norm_sum_mul_le_sqrt _ a b

/-- Adaptive version: the factorization `z c = a t c * b t c` may use a different split `(a t, b t)` at each level `t`. -/
theorem norm_sum_le_levels_adaptive {ι : Type*} (S : Finset ι) (lvl : ι → ℕ) (T : Finset ℕ)
    (hT : ∀ c ∈ S, lvl c ∈ T) (z : ι → ℂ) (a b : ℕ → ι → ℂ)
    (hz : ∀ c ∈ S, z c = a (lvl c) c * b (lvl c) c) :
    ‖∑ c ∈ S, z c‖ ≤
      ∑ t ∈ T, Real.sqrt (∑ c ∈ S.filter (fun c => lvl c = t), ‖a t c‖ ^ 2) *
               Real.sqrt (∑ c ∈ S.filter (fun c => lvl c = t), ‖b t c‖ ^ 2) := by
  classical
  rw [← Finset.sum_fiberwise_of_maps_to hT z]
  refine le_trans (norm_sum_le _ _) (Finset.sum_le_sum (fun t _ => ?_))
  have hsum : ∑ c ∈ S.filter (fun c => lvl c = t), z c
      = ∑ c ∈ S.filter (fun c => lvl c = t), a t c * b t c := by
    refine Finset.sum_congr rfl (fun c hc => ?_)
    obtain ⟨hcS, hlt⟩ := Finset.mem_filter.mp hc
    rw [hz c hcS, hlt]
  rw [hsum]
  exact norm_sum_mul_le_sqrt _ (a t) (b t)
end RamanujanJordan
