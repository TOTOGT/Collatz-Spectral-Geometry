import Mathlib
import RamanujanJordan.ConductorBridge
import RamanujanJordan.PrimitiveGaussSum
/-! UNTESTED DRAFT (module 5d), B5 and B6 of the conductor bridge, written blind. Depends on ConductorBridge and ConductorReduction, neither of which has yet been reported by CI.
B5: for chi a Dirichlet character at level c = 3^f (f >= 1) the plain-function sum Ssum f (r |-> chi r) n equals Mathlib's `gaussSum chi (stdAddChar.mulShift n)`:
 the sum over ZMod c is reindexed to `range c` by `Finset.sum_nbij'` (val and natCast, `ZMod.val_lt`, `ZMod.val_natCast_of_lt`, `ZMod.natCast_zmod_val`), the additive character is `ZMod.stdAddChar_coe`,
 and the terms with 3 | b vanish because chi kills non-units (`ZMod.isUnit_natCast_iff_not_dvd_pow`, `MulChar.map_nonunit`).
B6: the reduction of the twisted sum to a primitive Gauss sum: gaussTwisted j theta n = 3^(j-f) * theta_*^{-1}(n/3^(j-f)) * G(theta_*, stdAddChar) if 3^(j-f) | n, else 0 (shift identity from PrimitiveGaussSum).
Not here: the magnitude 3^(2j-f) (needs |chi(unit)| = 1 and the compiled gauss_norm_sq) and the vanishing when 3 | n/3^(j-f). Lemma names were read in the v4.32.0 source; the proofs are uncompiled. -/
namespace RamanujanJordan
theorem Ssum_eq_gauss (f : ℕ) (hf : 1 ≤ f) (χ : DirichletCharacter ℂ (3 ^ f)) (n : ℤ) :
    Ssum f (fun r => χ (r : ZMod (3 ^ f))) n
      = gaussSum χ ((ZMod.stdAddChar (N := 3 ^ f)).mulShift (n : ZMod (3 ^ f))) := by
  unfold Ssum gaussSum
  refine Finset.sum_nbij' (fun b : ℕ => (b : ZMod (3 ^ f))) (fun x : ZMod (3 ^ f) => x.val)
    (fun _ _ => Finset.mem_univ _)
    (fun x _ => Finset.mem_range.mpr (ZMod.val_lt x))
    (fun b hb => ZMod.val_natCast_of_lt (Finset.mem_range.mp hb))
    (fun x _ => ZMod.natCast_zmod_val x)
    ?_
  intro b _
  by_cases h3 : 3 ∣ b
  · have hnu : ¬ IsUnit (b : ZMod (3 ^ f)) := fun hu =>
      ((ZMod.isUnit_natCast_iff_not_dvd_pow Nat.prime_three (by omega)).mp hu) h3
    rw [if_neg (not_not.mpr h3), MulChar.map_nonunit χ hnu, zero_mul]
  · rw [if_pos h3, AddChar.mulShift_apply]
    have e1 : (n : ZMod (3 ^ f)) * (b : ZMod (3 ^ f)) = ((n * (b : ℤ) : ℤ) : ZMod (3 ^ f)) := by push_cast; ring
    rw [e1, ZMod.stdAddChar_coe]
    congr 2
    push_cast
    ring
theorem Ssum_conductor_eq_gauss (c f : ℕ) [NeZero c] (hf : 1 ≤ f) (hc : c = 3 ^ f)
    (χ : DirichletCharacter ℂ c) (n : ℤ) :
    Ssum f (fun r => χ (r : ZMod c)) n = gaussSum χ ((ZMod.stdAddChar (N := c)).mulShift (n : ZMod c)) := by
  subst hc
  exact Ssum_eq_gauss f hf χ n
theorem gaussTwisted_reduce_gauss (j f : ℕ) (hf : 1 ≤ f) (hfj : f ≤ j)
    (θ : DirichletCharacter ℂ (3 ^ j)) (hc : θ.conductor = 3 ^ f) (n : ℤ) :
    gaussTwisted j θ n
      = if (3 : ℤ) ^ (j - f) ∣ n then
          (3 : ℂ) ^ (j - f) *
            (θ.primitiveCharacter⁻¹ ((n / 3 ^ (j - f) : ℤ) : ZMod θ.conductor)
              * gaussSum θ.primitiveCharacter (ZMod.stdAddChar (N := θ.conductor)))
        else 0 := by
  haveI : NeZero θ.conductor := ⟨DirichletCharacter.conductor_ne_zero θ⟩
  rw [gaussTwisted_reduce j f hf hfj θ hc n]
  split_ifs with h
  · rw [Ssum_conductor_eq_gauss θ.conductor f hf hc θ.primitiveCharacter (n / 3 ^ (j - f)),
      gauss_shift_primitive _ (DirichletCharacter.primitiveCharacter_isPrimitive θ)]
  · rfl
end RamanujanJordan
