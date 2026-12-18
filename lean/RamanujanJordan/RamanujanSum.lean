import Mathlib
/-! UNTESTED DRAFT (module 3 of 7). The Ramanujan sum c_q(c) = sum over r in [0,q) coprime to q of exp(2 pi i r c / q), as a definition, with its value when q divides c.
Proved here: only the case q | c (every term is 1, so the sum is the totient). The values -3^(j-1) at j=b+1 and 0 at j>b+1 are stated as a Prop (`RamanujanSumPrimePowerValues`)
and are NOT proved here. `Nat.totient` unfolds to a filter over `range n` with `n.Coprime`, so the filter below uses `Nat.Coprime q`. -/
namespace RamanujanJordan
open Complex
noncomputable def ramanujanSum (q : ℕ) (c : ℤ) : ℂ :=
  ∑ r ∈ (Finset.range q).filter (Nat.Coprime q), Complex.exp (2 * Real.pi * Complex.I * ((r : ℂ) * (c : ℂ)) / (q : ℂ))
theorem ramanujanSum_of_dvd {q : ℕ} (hq : 0 < q) {c : ℤ} (h : (q : ℤ) ∣ c) :
    ramanujanSum q c = (Nat.totient q : ℂ) := by
  obtain ⟨k, rfl⟩ := h
  have hq' : (q : ℂ) ≠ 0 := by exact_mod_cast hq.ne'
  unfold ramanujanSum
  have key : ∀ r ∈ (Finset.range q).filter (Nat.Coprime q),
      Complex.exp (2 * Real.pi * Complex.I * ((r : ℂ) * (((q : ℤ) * k : ℤ) : ℂ)) / (q : ℂ)) = 1 := by
    intro r _
    have e : 2 * Real.pi * Complex.I * ((r : ℂ) * (((q : ℤ) * k : ℤ) : ℂ)) / (q : ℂ)
        = (((r : ℤ) * k : ℤ) : ℂ) * (2 * Real.pi * Complex.I) := by
      push_cast
      field_simp
    rw [e]
    exact Complex.exp_int_mul_two_pi_mul_I _
  rw [Finset.sum_congr rfl key]
  simp [Nat.totient]
/-- Statement only, not proved. For q = 3^j and 3^b exactly dividing c (c nonzero): the Ramanujan sum equals phi(3^j) if j <= b, -3^(j-1) if j = b+1, and 0 if j > b+1. -/
def RamanujanSumPrimePowerValues : Prop :=
  ∀ (b j : ℕ) (c : ℤ), 1 ≤ j → (3 : ℤ) ^ b ∣ c → ¬ ((3 : ℤ) ^ (b + 1) ∣ c) →
    (j ≤ b → ramanujanSum (3 ^ j) c = (Nat.totient (3 ^ j) : ℂ)) ∧
    (j = b + 1 → ramanujanSum (3 ^ j) c = -(3 : ℂ) ^ (j - 1)) ∧
    (b + 1 < j → ramanujanSum (3 ^ j) c = 0)
end RamanujanJordan
