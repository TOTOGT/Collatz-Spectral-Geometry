import Mathlib
/-! UNTESTED DRAFT (module 4 of 7). Wrappers over Mathlib's Gauss-sum API for the modulus N = 3^d, additive character `ZMod.stdAddChar`.
Recalled, not checked: `gaussSum_mulShift`, `gaussSum_mul_gaussSum_eq_card`, `ZMod.isPrimitive_stdAddChar`, `MulChar.IsPrimitive`. The two theorems restate the facts the chapter's
Gauss-sum step uses (G(t) = conj(chi)(t) G(1) for units t, and G(chi) G(chi-bar) = chi(-1) N for primitive chi). They do not yet give |G|^2 = N or the vanishing G(t) = 0 for 3 | t. -/
namespace RamanujanJordan
theorem gauss_shift_unit {N : ℕ} [NeZero N] (χ : MulChar (ZMod N) ℂ) (a : (ZMod N)ˣ) :
    gaussSum χ (ZMod.stdAddChar.mulShift (a : ZMod N)) = χ (a⁻¹ : (ZMod N)ˣ) * gaussSum χ ZMod.stdAddChar :=
  gaussSum_mulShift ZMod.stdAddChar a
theorem gauss_mul_gauss_primitive {N : ℕ} [NeZero N] {χ : MulChar (ZMod N) ℂ} (hχ : χ.IsPrimitive) :
    gaussSum χ ZMod.stdAddChar * gaussSum χ⁻¹ ZMod.stdAddChar⁻¹ = χ (-1) * (Fintype.card (ZMod N) : ℂ) :=
  gaussSum_mul_gaussSum_eq_card hχ (ZMod.isPrimitive_stdAddChar N)
end RamanujanJordan
