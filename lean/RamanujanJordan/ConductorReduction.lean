import Mathlib
import RamanujanJordan.PrimePowerFibres
import RamanujanJordan.ConductorSelection
/-! UNTESTED DRAFT (module 5b). One-level reduction (chapter lemma 8) for ANY function theta : N -> C of period 3^i, i >= 1:
   S_{i+1}(theta, 3 n') = 3 * S_i(theta, n')   and   S_{i+1}(theta, n) = 0 when 3 does not divide n,
where S_i(theta, n) = sum over b < 3^i with 3 not dividing b of theta(b) exp(2 pi i b n / 3^i).
Proof: write r = a * 3^i + b (a < 3, b < 3^i) via `sum_range_mul` (compiled), theta(r) = theta(b) by periodicity, the phase splits as exp(2 pi i a n/3) exp(2 pi i b n/3^(i+1)), and the a-sum is
`sum_mod_three_phase` (compiled, ConductorSelection). Hypothesis i >= 1 is essential (needs 3 | 3^i so that 3 does not divide a*3^i+b iff 3 does not divide b). Stated for plain functions, so the link to
`DirichletCharacter` (theta r = chi (r : ZMod (3^i)) is periodic) and to conductors is NOT made here. Blind, uncompiled. -/
namespace RamanujanJordan
noncomputable def Ssum (i : ℕ) (θ : ℕ → ℂ) (n : ℤ) : ℂ :=
  ∑ b ∈ Finset.range (3 ^ i), if ¬ (3 ∣ b) then
    θ b * Complex.exp (2 * Real.pi * Complex.I * ((b : ℂ) * (n : ℂ)) / (((3 ^ i : ℕ)) : ℂ)) else 0
theorem periodic_mul (θ : ℕ → ℂ) (p : ℕ) (hper : ∀ r, θ (r + p) = θ r) :
    ∀ a b : ℕ, θ (a * p + b) = θ b := by
  intro a
  induction a with
  | zero => intro b; simp
  | succ a ih =>
    intro b
    have e : (a + 1) * p + b = (a * p + b) + p := by ring
    rw [e, hper, ih]
theorem Ssum_split (i : ℕ) (hi : 1 ≤ i) (θ : ℕ → ℂ) (hper : ∀ r, θ (r + 3 ^ i) = θ r) (n : ℤ) :
    Ssum (i + 1) θ n
      = (∑ a ∈ Finset.range 3, Complex.exp (2 * Real.pi * Complex.I * ((a : ℂ) * (n : ℂ)) / ((3 : ℕ) : ℂ)))
        * ∑ b ∈ Finset.range (3 ^ i), (if ¬ (3 ∣ b) then
            θ b * Complex.exp (2 * Real.pi * Complex.I * ((b : ℂ) * (n : ℂ)) / (((3 ^ (i + 1) : ℕ)) : ℂ)) else 0) := by
  have h3 : 3 ∣ 3 ^ i := dvd_pow_self 3 (by omega)
  have h3c : (3 : ℂ) ^ i ≠ 0 := pow_ne_zero _ (by norm_num)
  have hr : Finset.range (3 ^ (i + 1)) = Finset.range (3 * 3 ^ i) := by rw [pow_succ']
  unfold Ssum
  rw [hr, sum_range_mul, Finset.sum_mul_sum]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
  by_cases hb : 3 ∣ b
  · have hab : 3 ∣ a * 3 ^ i + b := (Nat.dvd_add_right (Dvd.dvd.mul_left h3 a)).mpr hb
    rw [if_neg (not_not.mpr hab), if_neg (not_not.mpr hb), mul_zero]
  · have hab : ¬ 3 ∣ a * 3 ^ i + b := fun h => hb ((Nat.dvd_add_right (Dvd.dvd.mul_left h3 a)).mp h)
    rw [if_pos hab, if_pos hb, periodic_mul θ (3 ^ i) hper a b]
    have hexp : Complex.exp (2 * Real.pi * Complex.I * (((a * 3 ^ i + b : ℕ) : ℂ) * (n : ℂ)) / (((3 ^ (i + 1) : ℕ)) : ℂ))
        = Complex.exp (2 * Real.pi * Complex.I * ((a : ℂ) * (n : ℂ)) / ((3 : ℕ) : ℂ))
          * Complex.exp (2 * Real.pi * Complex.I * ((b : ℂ) * (n : ℂ)) / (((3 ^ (i + 1) : ℕ)) : ℂ)) := by
      rw [← Complex.exp_add]
      congr 1
      push_cast
      field_simp
      ring
    rw [hexp]
    ring
theorem Ssum_succ_of_dvd (i : ℕ) (hi : 1 ≤ i) (θ : ℕ → ℂ) (hper : ∀ r, θ (r + 3 ^ i) = θ r) (n' : ℤ) :
    Ssum (i + 1) θ (3 * n') = 3 * Ssum i θ n' := by
  have h3c : (3 : ℂ) ^ i ≠ 0 := pow_ne_zero _ (by norm_num)
  have hs := sum_mod_three_phase (3 * n')
  have hd : ((3 : ℕ) : ℤ) ∣ 3 * n' := ⟨n', by push_cast; ring⟩
  rw [Ssum_split i hi θ hper (3 * n'), hs, if_pos hd]
  unfold Ssum
  have key : ∀ b ∈ Finset.range (3 ^ i),
      (if ¬ (3 ∣ b) then θ b * Complex.exp (2 * Real.pi * Complex.I * ((b : ℂ) * ((3 * n' : ℤ) : ℂ)) / (((3 ^ (i + 1) : ℕ)) : ℂ)) else 0)
      = (if ¬ (3 ∣ b) then θ b * Complex.exp (2 * Real.pi * Complex.I * ((b : ℂ) * (n' : ℂ)) / (((3 ^ i : ℕ)) : ℂ)) else 0) := by
    intro b _
    by_cases hb : 3 ∣ b
    · rw [if_neg (not_not.mpr hb), if_neg (not_not.mpr hb)]
    · rw [if_pos hb, if_pos hb]
      have e : Complex.exp (2 * Real.pi * Complex.I * ((b : ℂ) * ((3 * n' : ℤ) : ℂ)) / (((3 ^ (i + 1) : ℕ)) : ℂ))
          = Complex.exp (2 * Real.pi * Complex.I * ((b : ℂ) * (n' : ℂ)) / (((3 ^ i : ℕ)) : ℂ)) := by
        congr 1
        push_cast
        field_simp
        ring
      rw [e]
  rw [Finset.sum_congr rfl key]
  push_cast
  ring
theorem Ssum_succ_of_not_dvd (i : ℕ) (hi : 1 ≤ i) (θ : ℕ → ℂ) (hper : ∀ r, θ (r + 3 ^ i) = θ r) (n : ℤ)
    (hn : ¬ ((3 : ℕ) : ℤ) ∣ n) : Ssum (i + 1) θ n = 0 := by
  rw [Ssum_split i hi θ hper n, sum_mod_three_phase n, if_neg hn, zero_mul]
end RamanujanJordan
