import Mathlib
/-! UNTESTED DRAFT (Phase V). Rotating a word by its first letter: letter 0: 2*C' = C; letter 1: 2*C' = 3*C + b*D.
(These two relations are checked by computation for b in {1,-1,3}, n<=14; their derivation is in the chapter, not formalized.)
Here: divisibility by D is preserved when D is coprime to 2 and 3. -/
namespace PhaseV
theorem rot0 (D C C' : ℤ) (h : 2 * C' = C) (h2 : IsCoprime D 2) : D ∣ C ↔ D ∣ C' := by
  constructor
  · intro hd; rw [← h] at hd; exact h2.dvd_of_dvd_mul_left (by simpa [mul_comm] using hd)
  · intro hd; rw [← h]; exact Dvd.dvd.mul_left hd 2
theorem rot1 (b D C C' : ℤ) (h : 2 * C' = 3 * C + b * D) (h2 : IsCoprime D 2) (h3 : IsCoprime D 3) :
    D ∣ C ↔ D ∣ C' := by
  constructor
  · intro hd
    have : D ∣ 2 * C' := by rw [h]; exact dvd_add (Dvd.dvd.mul_left hd 3) (Dvd.dvd.mul_left (dvd_refl D) b)
    exact h2.dvd_of_dvd_mul_left (by simpa [mul_comm] using this)
  · intro hd
    have h3C : D ∣ 3 * C := by
      have : 3 * C = 2 * C' - b * D := by linarith
      rw [this]; exact dvd_sub (Dvd.dvd.mul_left hd 2) (Dvd.dvd.mul_left (dvd_refl D) b)
    exact h3.dvd_of_dvd_mul_left (by simpa [mul_comm] using h3C)
end PhaseV
