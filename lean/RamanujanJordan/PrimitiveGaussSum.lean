import Mathlib
/-! UNTESTED DRAFT (module 4 of 7), rewritten 2026-12-18 after reading the pinned Mathlib v4.32.0 sources (Mathlib/NumberTheory/DirichletCharacter/GaussSum.lean).
The earlier wrapper around `gaussSum_mul_gaussSum_eq_card` was REMOVED: that lemma requires `R` to be a Field, so it does not apply to ZMod (3^d), d>1.
Used instead (root namespace, `e` explicit, checked in the source): `gaussSum_mulShift_of_isPrimitive e hχ a : gaussSum χ (e.mulShift a) = χ⁻¹ a * gaussSum χ e`.
Statements below: G(a)=chi^{-1}(a)G(1) for every a (primitive chi, any additive character e), and the vanishing G(a)=0 for non-units a (chi^{-1} a = 0). 
The norm |G(1)|^2 = N is stated as a Prop only; its proof route is `AddChar.sum_mulShift` (orthogonality for a primitive additive character) and is NOT written. -/
namespace RamanujanJordan
theorem gauss_shift_primitive {N : ℕ} [NeZero N] (e : AddChar (ZMod N) ℂ) {χ : DirichletCharacter ℂ N}
    (hχ : χ.IsPrimitive) (a : ZMod N) :
    gaussSum χ (e.mulShift a) = χ⁻¹ a * gaussSum χ e :=
  gaussSum_mulShift_of_isPrimitive e hχ a
theorem gauss_vanish_nonunit {N : ℕ} [NeZero N] (e : AddChar (ZMod N) ℂ) {χ : DirichletCharacter ℂ N}
    (hχ : χ.IsPrimitive) {a : ZMod N} (ha : ¬ IsUnit a) :
    gaussSum χ (e.mulShift a) = 0 := by
  rw [gauss_shift_primitive e hχ a, MulChar.map_nonunit _ ha, zero_mul]
/-- Statement only, not proved: for a primitive character chi mod N and a primitive additive character e, the squared norm of the Gauss sum is N. -/
def PrimitiveGaussSumNorm : Prop :=
  ∀ (N : ℕ) [NeZero N] (e : AddChar (ZMod N) ℂ) (χ : DirichletCharacter ℂ N),
    e.IsPrimitive → χ.IsPrimitive → Complex.normSq (gaussSum χ e) = N
end RamanujanJordan
