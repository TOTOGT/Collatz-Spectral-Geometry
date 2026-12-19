import Mathlib
import RamanujanJordan.ConductorReduction
/-! UNTESTED DRAFT (module 5c): bridge from `gaussTwisted` (units mod 3^j, character theta of conductor 3^f) to the plain-function sums `Ssum` of ConductorReduction, and the descent from level j to level f.
Written blind while CI run #17 (which first compiles ConductorReduction) is pending: if ConductorReduction fails, this module fails too.
Mathlib declarations used, all read in the v4.32.0 source: `DirichletCharacter.primitiveCharacter`, `primitiveCharacter_apply_of_isCoprime`, `conductor_dvd_level`. The primitive character lives at level `theta.conductor`
(c below), which equals 3^f only by hypothesis; the hypothesis is used only to get c | 3^f.
Pieces proved here (if they compile): B1 periodicity, B3 coprime-versus-not-3-divides, B2 `gaussTwisted j theta n = Ssum j F n` with F r = theta_*(r), B4 descent `Ssum (f+d) F n = 3^d * Ssum f F (n/3^d)` if 3^d | n, else 0.
NOT here: B5 (identify `Ssum f F n'` with Mathlib's gaussSum for theta_*), B6 (apply the compiled Gauss-sum theorems). So no magnitude or selection theorem yet. -/
namespace RamanujanJordan
theorem char_periodic {c p : ℕ} (hcp : c ∣ p) (χ : DirichletCharacter ℂ c) (r : ℕ) :
    χ (((r + p : ℕ)) : ZMod c) = χ (r : ZMod c) := by
  obtain ⟨k, hk⟩ := hcp
  have h0 : ((p : ℕ) : ZMod c) = 0 := by rw [hk, Nat.cast_mul, ZMod.natCast_self, zero_mul]
  rw [Nat.cast_add, h0, add_zero]
theorem coprime_pow_three_iff (j : ℕ) (hj : 1 ≤ j) (r : ℕ) : Nat.Coprime (3 ^ j) r ↔ ¬ 3 ∣ r := by
  rw [Nat.coprime_pow_left_iff (by omega), Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
theorem gaussTwisted_eq_Ssum (j : ℕ) (hj : 1 ≤ j) (θ : DirichletCharacter ℂ (3 ^ j)) (n : ℤ) :
    gaussTwisted j θ n
      = Ssum j (fun r => θ.primitiveCharacter (r : ZMod θ.conductor)) n := by
  unfold gaussTwisted Ssum
  rw [Finset.sum_filter]
  refine Finset.sum_congr rfl fun r _ => ?_
  by_cases h : Nat.Coprime (3 ^ j) r
  · rw [if_pos h, if_pos ((coprime_pow_three_iff j hj r).mp h)]
    have hc : IsCoprime (r : ℤ) (((3 ^ j : ℕ)) : ℤ) := Nat.isCoprime_iff_coprime.mpr h.symm
    have h2 := θ.primitiveCharacter_apply_of_isCoprime hc
    rw [Int.cast_natCast, Int.cast_natCast] at h2
    simp only [h2]
  · have h3 : 3 ∣ r := by
      by_contra hh
      exact h ((coprime_pow_three_iff j hj r).mpr hh)
    rw [if_neg h, if_neg (not_not.mpr h3)]
theorem Ssum_descend (c f : ℕ) (hf : 1 ≤ f) (hc : c ∣ 3 ^ f) (χ : DirichletCharacter ℂ c) :
    ∀ d : ℕ, ∀ n : ℤ,
      Ssum (f + d) (fun r => χ (r : ZMod c)) n
        = if (3 : ℤ) ^ d ∣ n then (3 : ℂ) ^ d * Ssum f (fun r => χ (r : ZMod c)) (n / 3 ^ d) else 0 := by
  intro d
  induction d with
  | zero => intro n; simp
  | succ d ih =>
    intro n
    have hper : ∀ r, (fun r : ℕ => χ (r : ZMod c)) (r + 3 ^ (f + d)) = (fun r : ℕ => χ (r : ZMod c)) r :=
      fun r => char_periodic (dvd_trans hc (pow_dvd_pow 3 (Nat.le_add_right f d))) χ r
    have e : f + (d + 1) = (f + d) + 1 := by omega
    rw [e]
    by_cases h3 : (3 : ℤ) ∣ n
    · obtain ⟨n', rfl⟩ := h3
      rw [Ssum_succ_of_dvd (f + d) (by omega) _ hper n', ih n']
      by_cases h : (3 : ℤ) ^ d ∣ n'
      · obtain ⟨m, rfl⟩ := h
        have e1 : (3 : ℤ) * (3 ^ d * m) = 3 ^ (d + 1) * m := by ring
        have hp : (3 : ℤ) ^ d ≠ 0 := pow_ne_zero _ (by norm_num)
        have hp' : (3 : ℤ) ^ (d + 1) ≠ 0 := pow_ne_zero _ (by norm_num)
        rw [e1, if_pos ⟨m, rfl⟩, if_pos ⟨m, rfl⟩, Int.mul_ediv_cancel_left _ hp',
          Int.mul_ediv_cancel_left _ hp]
        push_cast
        ring
      · have h' : ¬ (3 : ℤ) ^ (d + 1) ∣ 3 * n' := by
          rintro ⟨m, hm⟩
          apply h
          refine ⟨m, ?_⟩
          have : (3 : ℤ) * n' = 3 * (3 ^ d * m) := by rw [hm]; ring
          exact mul_left_cancel₀ (by norm_num : (3 : ℤ) ≠ 0) this
        rw [if_neg h, if_neg h', mul_zero]
    · have hn : ¬ ((3 : ℕ) : ℤ) ∣ n := by simpa using h3
      have h' : ¬ (3 : ℤ) ^ (d + 1) ∣ n := fun hd =>
        h3 (dvd_trans (dvd_pow_self 3 (by omega)) hd)
      rw [Ssum_succ_of_not_dvd (f + d) (by omega) _ hper n hn, if_neg h']
theorem gaussTwisted_reduce (j f : ℕ) (hf : 1 ≤ f) (hfj : f ≤ j)
    (θ : DirichletCharacter ℂ (3 ^ j)) (hc : θ.conductor = 3 ^ f) (n : ℤ) :
    gaussTwisted j θ n
      = if (3 : ℤ) ^ (j - f) ∣ n then
          (3 : ℂ) ^ (j - f) * Ssum f (fun r => θ.primitiveCharacter (r : ZMod θ.conductor)) (n / 3 ^ (j - f))
        else 0 := by
  obtain ⟨d, rfl⟩ : ∃ d, j = f + d := ⟨j - f, by omega⟩
  rw [gaussTwisted_eq_Ssum (f + d) (by omega) θ n,
    Ssum_descend θ.conductor f hf (by rw [hc]) θ.primitiveCharacter d n, Nat.add_sub_cancel_left]
end RamanujanJordan
