import Mathlib
/-! UNTESTED DRAFT (module 3b). Complete additive-character sum over Z/n: sum_x e(x b) = n if b = 0 else 0, for the standard primitive additive character built from exp(2 pi i / n).
Route suggested by GPT after checking Mathlib: R_{3^j}(c) = full sum at level j minus full sum at level j-1 (multiples of 3 removed). This file proves only the full sum; the subtraction step
(units = all residues minus multiples of 3, as a reindexing) is NOT written. Lemma names recalled from reading Mathlib v4.32.0 AddCharacter.lean: `AddChar.zmodChar`, `AddChar.zmodChar_primitive_of_primitive_root`,
`AddChar.sum_mulShift`; and `Complex.isPrimitiveRoot_exp` (recalled, not read). -/
namespace RamanujanJordan
noncomputable def expChar (n : ℕ) [NeZero n] : AddChar (ZMod n) ℂ :=
  AddChar.zmodChar n (Complex.isPrimitiveRoot_exp n (NeZero.ne n)).pow_eq_one
theorem expChar_primitive (n : ℕ) [NeZero n] : (expChar n).IsPrimitive :=
  AddChar.zmodChar_primitive_of_primitive_root n (Complex.isPrimitiveRoot_exp n (NeZero.ne n))
theorem expChar_full_sum (n : ℕ) [NeZero n] (b : ZMod n) :
    ∑ x : ZMod n, expChar n (x * b) = if b = 0 then (n : ℂ) else 0 := by
  have h := AddChar.sum_mulShift (ψ := expChar n) b (expChar_primitive n)
  simpa [ZMod.card] using h
end RamanujanJordan
