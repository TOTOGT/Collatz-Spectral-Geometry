import Mathlib
import RamanujanJordan.PrimePowerFibres
import RamanujanJordan.RamanujanSum
/-! UNTESTED DRAFT (module 3c). The Ramanujan sum at a prime power by subtracting the multiples of three from the complete sum (GPT's route):
  c_{3^(i+1)}(c) = 3^(i+1) [3^(i+1) | c] - 3^i [3^i | c].
Steps: (1) term = (exp(2 pi i c/q))^r; (2) complete sum over r < q is q if q | c else 0 (geometric series); (3) split range (3^(i+1)) into blocks of three (`sum_range_mul`, compiled in run 8),
units = residues with b in {1,2} in each block, so units = all - (residues 3a), and E(3a) at modulus 3^(i+1) equals the term at modulus 3^i.
Everything here is blind (not compiled). Recalled, not read in the source: Complex.exp_nat_mul, Complex.exp_int_mul_two_pi_mul_I (used in a compiled file in run 8), Complex.exp_eq_one_iff, geom_sum_eq, Nat.coprime_pow_left_iff, Nat.Prime.coprime_iff_not_dvd. -/
namespace RamanujanJordan
theorem term_eq_pow (q r : ℕ) (c : ℤ) :
    Complex.exp (2 * Real.pi * Complex.I * ((r : ℂ) * (c : ℂ)) / (q : ℂ))
      = (Complex.exp (2 * Real.pi * Complex.I * (c : ℂ) / (q : ℂ))) ^ r := by
  rw [← Complex.exp_nat_mul]; congr 1; ring
theorem full_sum_nat {q : ℕ} (hq : 0 < q) (c : ℤ) :
    ∑ r ∈ Finset.range q, Complex.exp (2 * Real.pi * Complex.I * ((r : ℂ) * (c : ℂ)) / (q : ℂ))
      = if (q : ℤ) ∣ c then (q : ℂ) else 0 := by
  have hq' : (q : ℂ) ≠ 0 := by exact_mod_cast hq.ne'
  have hpi : (2 * Real.pi * Complex.I : ℂ) ≠ 0 := by
    simp [Real.pi_ne_zero, Complex.I_ne_zero]
  rw [Finset.sum_congr rfl (fun r _ => term_eq_pow q r c)]
  have hpow : (Complex.exp (2 * Real.pi * Complex.I * (c : ℂ) / (q : ℂ))) ^ q = 1 := by
    rw [← Complex.exp_nat_mul]
    have e : (q : ℂ) * (2 * Real.pi * Complex.I * (c : ℂ) / (q : ℂ)) = (c : ℂ) * (2 * Real.pi * Complex.I) := by
      field_simp
    rw [e]; exact Complex.exp_int_mul_two_pi_mul_I c
  split_ifs with h
  · obtain ⟨k, rfl⟩ := h
    have e : 2 * Real.pi * Complex.I * (((q : ℤ) * k : ℤ) : ℂ) / (q : ℂ) = (k : ℂ) * (2 * Real.pi * Complex.I) := by
      push_cast; field_simp
    have h1 : Complex.exp (2 * Real.pi * Complex.I * (((q : ℤ) * k : ℤ) : ℂ) / (q : ℂ)) = 1 := by
      rw [e]; exact Complex.exp_int_mul_two_pi_mul_I k
    simp [h1]
  · have hne : Complex.exp (2 * Real.pi * Complex.I * (c : ℂ) / (q : ℂ)) ≠ 1 := by
      intro h1
      rw [Complex.exp_eq_one_iff] at h1
      obtain ⟨n, hn⟩ := h1
      apply h
      refine ⟨n, ?_⟩
      have h2 : (c : ℂ) = (q : ℂ) * (n : ℂ) := by
        have h3 : (c : ℂ) * (2 * Real.pi * Complex.I) = ((q : ℂ) * (n : ℂ)) * (2 * Real.pi * Complex.I) := by
          field_simp at hn
          linear_combination hn
        exact mul_right_cancel₀ hpi h3
      exact_mod_cast h2
    rw [geom_sum_eq hne, hpow]
    simp
theorem ramanujanSum_pow_succ (i : ℕ) (c : ℤ) :
    ramanujanSum (3 ^ (i + 1)) c
      = (if (((3 ^ (i + 1) : ℕ)) : ℤ) ∣ c then (((3 ^ (i + 1) : ℕ)) : ℂ) else 0)
        - (if (((3 ^ i : ℕ)) : ℤ) ∣ c then (((3 ^ i : ℕ)) : ℂ) else 0) := by
  have hm : 0 < 3 ^ i := by positivity
  have hq : 0 < 3 ^ (i + 1) := by positivity
  set E : ℕ → ℂ := fun r =>
    Complex.exp (2 * Real.pi * Complex.I * ((r : ℂ) * (c : ℂ)) / (((3 ^ (i + 1) : ℕ)) : ℂ)) with hE
  have hfull : ∑ r ∈ Finset.range (3 ^ (i + 1)), E r
      = if (((3 ^ (i + 1) : ℕ)) : ℤ) ∣ c then (((3 ^ (i + 1) : ℕ)) : ℂ) else 0 := full_sum_nat hq c
  have hfull' : ∑ r ∈ Finset.range (3 ^ i),
        Complex.exp (2 * Real.pi * Complex.I * ((r : ℂ) * (c : ℂ)) / (((3 ^ i : ℕ)) : ℂ))
      = if (((3 ^ i : ℕ)) : ℤ) ∣ c then (((3 ^ i : ℕ)) : ℂ) else 0 := full_sum_nat hm c
  have hsplit : ∀ g : ℕ → ℂ, ∑ r ∈ Finset.range (3 ^ (i + 1)), g r
      = ∑ a ∈ Finset.range (3 ^ i), ∑ b ∈ Finset.range 3, g (a * 3 + b) := by
    intro g; rw [pow_succ]; exact sum_range_mul g _ _
  have hcop : ∀ a b : ℕ, b < 3 → (Nat.Coprime (3 ^ (i + 1)) (a * 3 + b) ↔ b ≠ 0) := by
    intro a b hb
    rw [Nat.coprime_pow_left_iff (Nat.succ_pos i), Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
    constructor <;> intro h <;> omega
  have hin : ∀ a : ℕ, ∑ b ∈ Finset.range 3, (if Nat.Coprime (3 ^ (i + 1)) (a * 3 + b) then E (a * 3 + b) else 0)
      = E (a * 3 + 1) + E (a * 3 + 2) := by
    intro a
    have c0 : ¬ Nat.Coprime (3 ^ (i + 1)) (a * 3 + 0) := fun h => (hcop a 0 (by norm_num)).mp h rfl
    have c1 : Nat.Coprime (3 ^ (i + 1)) (a * 3 + 1) := (hcop a 1 (by norm_num)).mpr (by norm_num)
    have c2 : Nat.Coprime (3 ^ (i + 1)) (a * 3 + 2) := (hcop a 2 (by norm_num)).mpr (by norm_num)
    rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_one, if_neg c0, if_pos c1, if_pos c2]
    ring
  have hblock : ∀ a : ℕ, E (a * 3 + 1) + E (a * 3 + 2)
      = (∑ b ∈ Finset.range 3, E (a * 3 + b)) - E (a * 3) := by
    intro a
    rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_one]
    simp only [add_zero]
    ring
  have hE3 : ∀ a : ℕ, E (a * 3)
      = Complex.exp (2 * Real.pi * Complex.I * ((a : ℂ) * (c : ℂ)) / (((3 ^ i : ℕ)) : ℂ)) := by
    intro a
    simp only [hE]
    congr 1
    have h3 : (3 : ℂ) ^ i ≠ 0 := pow_ne_zero _ (by norm_num)
    push_cast
    field_simp
    ring
  have h1 : ramanujanSum (3 ^ (i + 1)) c
      = ∑ r ∈ Finset.range (3 ^ (i + 1)), (if Nat.Coprime (3 ^ (i + 1)) r then E r else 0) := by
    unfold ramanujanSum
    rw [Finset.sum_filter]
  rw [h1, hsplit (fun r => if Nat.Coprime (3 ^ (i + 1)) r then E r else 0)]
  rw [Finset.sum_congr rfl (fun a _ => hin a), Finset.sum_congr rfl (fun a _ => hblock a),
    Finset.sum_sub_distrib, ← hsplit E, hfull, Finset.sum_congr rfl (fun a _ => hE3 a), hfull']
end RamanujanJordan
