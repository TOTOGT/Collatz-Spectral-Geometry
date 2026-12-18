import Mathlib
/-! UNTESTED DRAFT (Phase V). Cycle-closing equation as pure algebra.
NOT formalized here: the admissibility lemma (an integer fixed point of the composed affine map automatically has
the intermediate values integral and parities matching the word, by a 2-adic valuation argument). It is proved by hand
in the chapter only. -/
namespace PhaseV
theorem fixed_iff (D C x : ℤ) (k n : ℕ) (hD : D = 2 ^ n - 3 ^ k) :
    D * x = C ↔ (3:ℤ) ^ k * x + C = 2 ^ n * x := by
  subst hD; constructor <;> intro h <;> linarith
theorem integer_fixed_point_iff_dvd (D C : ℤ) (hD : D ≠ 0) : (∃ x : ℤ, D * x = C) ↔ D ∣ C := by
  constructor
  · rintro ⟨x, hx⟩; exact ⟨x, by linarith⟩
  · rintro ⟨x, hx⟩; exact ⟨x, by linarith⟩
end PhaseV
