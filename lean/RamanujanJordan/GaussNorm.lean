import Mathlib
/-! UNTESTED DRAFT (module 4b), Steps 1-2 of GPT's proof that |G(1)|^2 = N for primitive chi and primitive e (hand proof audited by Claude: correct; chi primitive is used only in the shift identity, e primitive only in orthogonality).
Proved here (if it compiles): sum over t of G(t) conj G(t) = N * sum over x of chi(x) conj chi(x), where G(t) = sum_x chi(x) e(t x), with conj (e z) = e (-z) derived from `AddChar.map_neg_eq_conj` (exists in Mathlib v4.32.0, Analysis/RCLike/Basic.lean, read 2026-12-18).
That hypothesis holds for every complex additive character of a finite group (values are roots of unity); it is taken as a hypothesis here because the Mathlib route (`AddChar.starComp_apply`, needs `0 < ringChar`) was not checked.
NOT written: Step 3 (use gauss_shift_primitive: G(t) = chi^{-1}(t) G(1)), the count sum_t |chi^{-1}(t)|^2 = phi(N) (needs |chi(u)| = 1 on units, zero off units), Step 4 (cancel phi(N) > 0). `PrimitiveGaussSumNorm` therefore remains a Prop only. -/
open scoped ComplexConjugate
namespace RamanujanJordan
theorem sum_gauss_mul_conj {N : ℕ} [NeZero N] (e : AddChar (ZMod N) ℂ) (he : e.IsPrimitive)
    (χ : MulChar (ZMod N) ℂ) :
    ∑ t : ZMod N, (∑ x, χ x * e (t * x)) * conj (∑ x, χ x * e (t * x))
      = (N : ℂ) * ∑ x, χ x * conj (χ x) := by
  have hc : ∀ z : ZMod N, conj (e z) = e (-z) := fun z => (AddChar.map_neg_eq_conj e z).symm
  have step : ∀ t : ZMod N, (∑ x, χ x * e (t * x)) * conj (∑ x, χ x * e (t * x))
      = ∑ x, ∑ y, χ x * conj (χ y) * e (t * (x - y)) := by
    intro t
    simp only [map_sum, map_mul, hc, Finset.sum_mul_sum]
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => ?_
    have h : e (t * (x - y)) = e (t * x) * e (-(t * y)) := by
      rw [← AddChar.map_add_eq_mul]; congr 1; ring
    rw [h]; ring
  calc ∑ t : ZMod N, (∑ x, χ x * e (t * x)) * conj (∑ x, χ x * e (t * x))
      = ∑ t : ZMod N, ∑ x, ∑ y, χ x * conj (χ y) * e (t * (x - y)) := Finset.sum_congr rfl fun t _ => step t
    _ = ∑ x, ∑ y, ∑ t : ZMod N, χ x * conj (χ y) * e (t * (x - y)) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun x _ => ?_
        rw [Finset.sum_comm]
    _ = ∑ x, ∑ y, χ x * conj (χ y) * (if x - y = 0 then (N : ℂ) else 0) := by
        refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => ?_
        rw [← Finset.mul_sum]
        congr 1
        simpa [ZMod.card] using AddChar.sum_mulShift (x - y) he
    _ = (N : ℂ) * ∑ x, χ x * conj (χ x) := by
        simp [sub_eq_zero, mul_ite, Finset.mul_sum, mul_left_comm]
        all_goals (refine Finset.sum_congr rfl fun x _ => ?_; exact mul_comm _ _)
end RamanujanJordan
