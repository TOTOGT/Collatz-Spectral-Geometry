import Mathlib
/-! UNTESTED DRAFT (module 4c): the SHORT proof of |G|^2 = N for a primitive Dirichlet character chi mod N and a primitive additive character e (GPT's Fourier-inversion route, audited by Claude by hand).
S = sum_t G(t) e(-t). (i) Expanding G and using additive orthogonality (`AddChar.sum_mulShift`, e primitive): S = N chi(1) = N. (ii) The primitive shift identity (Mathlib `gaussSum_mulShift_of_isPrimitive`) gives G(t) = chi^{-1}(t) G(1),
so S = G(1) * sum_t chi^{-1}(t) e(-t) = G(1) * gaussSum chi^{-1} e^{-1} = G(1) * star G(1) by Mathlib `star_gaussSum_eq` (read in the v4.32.0 source). No unit counting, no totient.
Lemma names verified present in the source: gaussSum_mulShift_of_isPrimitive, star_gaussSum_eq, AddChar.sum_mulShift. Not verified: `AddChar.inv_apply` form and simp behaviour in the last step. -/
namespace RamanujanJordan
theorem gauss_inversion {N : ℕ} [NeZero N] (e : AddChar (ZMod N) ℂ) (he : e.IsPrimitive)
    (χ : MulChar (ZMod N) ℂ) :
    ∑ t : ZMod N, gaussSum χ (e.mulShift t) * e (-t) = (N : ℂ) := by
  have h : ∀ t : ZMod N, gaussSum χ (e.mulShift t) * e (-t) = ∑ x, χ x * e (t * (x - 1)) := by
    intro t
    simp only [gaussSum, AddChar.mulShift_apply, Finset.sum_mul]
    refine Finset.sum_congr rfl fun x _ => ?_
    have h' : e (t * (x - 1)) = e (t * x) * e (-t) := by
      rw [← AddChar.map_add_eq_mul]; congr 1; ring
    rw [h']; ring
  calc ∑ t : ZMod N, gaussSum χ (e.mulShift t) * e (-t)
      = ∑ t : ZMod N, ∑ x, χ x * e (t * (x - 1)) := Finset.sum_congr rfl fun t _ => h t
    _ = ∑ x, ∑ t : ZMod N, χ x * e (t * (x - 1)) := Finset.sum_comm
    _ = ∑ x, χ x * (if x - 1 = 0 then (N : ℂ) else 0) := by
        refine Finset.sum_congr rfl fun x _ => ?_
        rw [← Finset.mul_sum]
        congr 1
        simpa [ZMod.card] using AddChar.sum_mulShift (x - 1) he
    _ = (N : ℂ) := by simp [sub_eq_zero]
theorem gauss_norm_sq {N : ℕ} [NeZero N] (e : AddChar (ZMod N) ℂ) (he : e.IsPrimitive)
    {χ : DirichletCharacter ℂ N} (hχ : χ.IsPrimitive) :
    gaussSum χ e * star (gaussSum χ e) = (N : ℂ) := by
  have hS := gauss_inversion e he χ
  have h1 : ∑ t : ZMod N, gaussSum χ (e.mulShift t) * e (-t)
      = gaussSum χ e * ∑ t : ZMod N, χ⁻¹ t * e (-t) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [gaussSum_mulShift_of_isPrimitive e hχ t]; ring
  have h2 : ∑ t : ZMod N, χ⁻¹ t * e (-t) = star (gaussSum χ e) := by
    rw [star_gaussSum_eq]
    simp [gaussSum, AddChar.inv_apply]
  rw [h1, h2] at hS
  exact hS
end RamanujanJordan
