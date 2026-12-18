import Mathlib
/-! UNTESTED DRAFT. Not compiled. Not part of the verified gate.
Statement about the operator Q f x = f (5*x) + f (5*(3*x+c)) on ZMod 9 (5 = 2⁻¹ mod 9).
Target: for c ∈ {3,6}, with g = indicator of 0, y = Qg + g, v = indicator of "3 ∤ x":
 Q y - y = v, Q v = v, v ≠ 0.  Only concrete c are stated; the general 3 ∣ c statement is NOT claimed here. -/
namespace CollatzDraft
def Q (c : ZMod 9) (f : ZMod 9 → ℤ) : ZMod 9 → ℤ := fun x => f (5*x) + f (5*(3*x+c))
def g : ZMod 9 → ℤ := fun x => if x = 0 then 1 else 0
def v : ZMod 9 → ℤ := fun x => if (x.val % 3 = 0) then 0 else 1
def y (c : ZMod 9) : ZMod 9 → ℤ := fun x => Q c g x + g x
theorem jordan_rank2_c3 : (∀ x, Q 3 (y 3) x - y 3 x = v x) ∧ (∀ x, Q 3 v x = v x) := by
  constructor <;> intro x <;> revert x <;> decide
theorem jordan_rank2_c6 : (∀ x, Q 6 (y 6) x - y 6 x = v x) ∧ (∀ x, Q 6 v x = v x) := by
  constructor <;> intro x <;> revert x <;> decide
end CollatzDraft
