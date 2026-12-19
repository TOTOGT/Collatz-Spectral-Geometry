import Mathlib
import RamanujanJordan.ConductorGauss
import RamanujanJordan.GaussInversion
/-! UNTESTED DRAFT (module 5e), written blind while CI #19 runs. Depends on ConductorGauss and ConductorBridge, neither compiled yet.
Exact conductor magnitude for gaussTwisted j theta n with n : Z (negative n allowed; all divisibility is in Z):
if 3^(j-f) | n and not 3^(j-f+1) | n then G * star G = 3^(2j-f); otherwise G = 0. Selection rule and normSq form follow.
Hand proof: reduce_gauss gives G = 3^d * chi_*^{-1}(m) * G(chi_*), d = j-f, m = n/3^d; |G(chi_*)|^2 = 3^f (compiled gauss_norm_sq);
3 not dividing m makes m a unit mod 3^f (|chi^{-1}(m)| = 1); 3 | m makes it a nonunit (value 0). -/
namespace RamanujanJordan
theorem inv_mul_star_inv_of_isUnit {N : ℕ} (χ : MulChar (ZMod N) ℂ) (m : ZMod N) (hm : IsUnit m) :
    χ⁻¹ m * star (χ⁻¹ m) = 1 := by
  have hne : χ m ≠ 0 := by
    obtain ⟨u, rfl⟩ := hm
    exact (χ.map_unit u).ne_zero
  rw [MulChar.star_apply', inv_inv, MulChar.inv_apply_eq_inv]
  exact inv_mul_cancel₀ hne
theorem three_pow_eq_zero (f : ℕ) : ((3 : ZMod (3 ^ f)) ^ f) = 0 := by
  have := ZMod.natCast_self (3 ^ f)
  simpa using this
theorem isUnit_intCast_of_not_dvd {N f : ℕ} (hN : N = 3 ^ f) (m : ℤ) (hm : ¬ (3 : ℤ) ∣ m) :
    IsUnit ((m : ℤ) : ZMod N) := by
  subst hN
  have hc : IsCoprime (3 : ℤ) m := (Int.prime_three.irreducible.coprime_iff_not_dvd).mpr hm
  obtain ⟨a, b, hab⟩ := hc.pow_left (m := f)
  have h := congrArg (fun z : ℤ => (z : ZMod (3 ^ f))) hab
  simp only [Int.cast_add, Int.cast_mul, Int.cast_one, Int.cast_pow, Int.cast_ofNat] at h
  rw [three_pow_eq_zero, mul_zero, zero_add] at h
  exact isUnit_of_mul_eq_one ((m : ℤ) : ZMod (3 ^ f)) (b : ZMod (3 ^ f)) (by rw [mul_comm]; exact h)
theorem not_isUnit_intCast_of_dvd {N f : ℕ} (hN : N = 3 ^ f) (hf : 1 ≤ f) (m : ℤ) (hm : (3 : ℤ) ∣ m) :
    ¬ IsUnit ((m : ℤ) : ZMod N) := by
  subst hN
  intro hu
  obtain ⟨k, rfl⟩ := hm
  have h3 : IsUnit ((3 : ZMod (3 ^ f))) := by
    have : IsUnit (((3 * k : ℤ)) : ZMod (3 ^ f)) := hu
    push_cast at this
    exact isUnit_of_mul_isUnit_left this
  haveI : Fact (1 < 3 ^ f) := ⟨Nat.one_lt_pow (by omega) (by norm_num)⟩
  have h4 : IsUnit ((3 : ZMod (3 ^ f)) ^ f) := h3.pow f
  rw [three_pow_eq_zero] at h4
  exact not_isUnit_zero h4
theorem gaussTwisted_magnitude (j f : ℕ) (hf : 1 ≤ f) (hfj : f ≤ j)
    (θ : DirichletCharacter ℂ (3 ^ j)) (hc : θ.conductor = 3 ^ f) (n : ℤ) :
    (((3 : ℤ) ^ (j - f) ∣ n ∧ ¬ ((3 : ℤ) ^ (j - f + 1) ∣ n)) →
        gaussTwisted j θ n * star (gaussTwisted j θ n) = ((3 : ℂ) ^ (2 * j - f))) ∧
    (¬ ((3 : ℤ) ^ (j - f) ∣ n ∧ ¬ ((3 : ℤ) ^ (j - f + 1) ∣ n)) → gaussTwisted j θ n = 0) := by
  haveI : NeZero θ.conductor := ⟨DirichletCharacter.conductor_ne_zero θ⟩
  have hred := gaussTwisted_reduce_gauss j f hf hfj θ hc n
  have hprim := DirichletCharacter.primitiveCharacter_isPrimitive θ
  have hGn := gauss_norm_sq (ZMod.stdAddChar (N := θ.conductor))
    (ZMod.isPrimitive_stdAddChar θ.conductor) hprim
  have hpos : ((3 : ℤ) ^ (j - f)) ≠ 0 := by positivity
  constructor
  · rintro ⟨hd, hnd⟩
    obtain ⟨m, hm⟩ := id hd
    have hm3 : ¬ (3 : ℤ) ∣ m := by
      rintro ⟨k, hk⟩
      exact hnd ⟨k, by rw [pow_succ, hm, hk]; ring⟩
    have hmq : n / 3 ^ (j - f) = m := by
      rw [hm]; exact Int.mul_ediv_cancel_left _ hpos
    have hu := isUnit_intCast_of_not_dvd hc m hm3
    rw [hred, if_pos hd, hmq]
    have h1 := inv_mul_star_inv_of_isUnit θ.primitiveCharacter ((m : ℤ) : ZMod θ.conductor) hu
    have hcard : ((θ.conductor : ℕ) : ℂ) = (3 : ℂ) ^ f := by rw [hc]; push_cast; ring
    rw [hcard] at hGn
    have hs : star (3 : ℂ) = 3 := by simp
    have key : ∀ (a g : ℂ), ((3 : ℂ) ^ (j - f) * (a * g)) * star ((3 : ℂ) ^ (j - f) * (a * g))
        = ((3 : ℂ) ^ (j - f) * (3 : ℂ) ^ (j - f)) * ((a * star a) * (g * star g)) := by
      intro a g
      simp only [star_mul', star_pow, hs]
      ring
    rw [key, h1, hGn]
    have : 2 * j - f = (j - f) + (j - f) + f := by omega
    rw [this, pow_add, pow_add]
    ring
  · intro h
    by_cases hd : (3 : ℤ) ^ (j - f) ∣ n
    · have h2 : (3 : ℤ) ^ (j - f + 1) ∣ n := by
        by_contra h2
        exact h ⟨hd, h2⟩
      obtain ⟨m, hm⟩ := id hd
      obtain ⟨k, hk⟩ := h2
      have hm3 : (3 : ℤ) ∣ m := by
        refine ⟨k, ?_⟩
        apply mul_left_cancel₀ hpos
        rw [← hm, hk]; ring
      have hmq : n / 3 ^ (j - f) = m := by
        rw [hm]; exact Int.mul_ediv_cancel_left _ hpos
      have hnu := not_isUnit_intCast_of_dvd hc hf m hm3
      rw [hred, if_pos hd, hmq, MulChar.map_nonunit _ hnu]
      simp
    · rw [hred, if_neg hd]
theorem gaussTwisted_normSq (j f : ℕ) (hf : 1 ≤ f) (hfj : f ≤ j)
    (θ : DirichletCharacter ℂ (3 ^ j)) (hc : θ.conductor = 3 ^ f) (n : ℤ)
    (h : (3 : ℤ) ^ (j - f) ∣ n ∧ ¬ ((3 : ℤ) ^ (j - f + 1) ∣ n)) :
    Complex.normSq (gaussTwisted j θ n) = (3 : ℝ) ^ (2 * j - f) := by
  have := (gaussTwisted_magnitude j f hf hfj θ hc n).1 h
  rw [Complex.star_def, Complex.mul_conj] at this
  exact_mod_cast this
theorem conductor_selection_iff (j f : ℕ) (hf : 1 ≤ f) (hfj : f ≤ j)
    (θ : DirichletCharacter ℂ (3 ^ j)) (hc : θ.conductor = 3 ^ f) (n : ℤ) :
    gaussTwisted j θ n ≠ 0 ↔ ((3 : ℤ) ^ (j - f) ∣ n ∧ ¬ ((3 : ℤ) ^ (j - f + 1) ∣ n)) := by
  constructor
  · intro hne
    by_contra hcn
    exact hne ((gaussTwisted_magnitude j f hf hfj θ hc n).2 hcn)
  · intro hcn hz
    have h := (gaussTwisted_magnitude j f hf hfj θ hc n).1 hcn
    rw [hz] at h
    simp at h
end RamanujanJordan
