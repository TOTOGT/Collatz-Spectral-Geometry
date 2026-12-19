import Mathlib
/-! UNTESTED DRAFT (module 8a), written blind; not compiled anywhere yet.
The abstract Cauchy-Schwarz step behind the Phase VII-C collision-energy covering test.
`norm_sum_mul_le`: ||sum a_c b_c||^2 <= (sum ||a_c||^2)(sum ||b_c||^2).
`covering_of_collision`: if 4 E_A E_B < 9 P^2 (P = L^r in the application) then ||sum a_c b_c|| < (3/2) P.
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
  by_contra hne
  push_neg at hne
  have h3 : (3 / 2 * P) ^ 2 ≤ ‖∑ c ∈ S, a c * b c‖ ^ 2 :=
    pow_le_pow_left₀ (by positivity) hne 2
  nlinarith
end RamanujanJordan
