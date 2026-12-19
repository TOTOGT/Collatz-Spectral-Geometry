import Mathlib
import RamanujanJordan.RamanujanSumPrimePower
/-! UNTESTED DRAFT (module 5, statements). The conductor selection rule (chapter step 10, lemma 8) as precise Props, plus one proved fragment: the s-sum of lemma 8, sum over s mod 3 of e(n s/3) = 3 [3 | n]
(a corollary of `full_sum_nat` at q = 3). The rule itself is NOT proved here; the Props below are STATEMENT_ONLY and are not a claim that they are true or provable in this form:
they transcribe the hand-proved statement (PROVED_INFORMAL_UNCHECKED, numerically checked for j<=5 in experiments/character_sum_selection_rule_check.py).
G_j(theta, n) = sum over units r mod 3^j of theta(r) exp(2 pi i r n / 3^j), theta a Dirichlet character mod 3^j with conductor 3^f. For f >= 1: G_j(theta,n) != 0 iff v_3(n) = j - f.
(n = 0 gives 0 for nontrivial theta; the right-hand side is false for n = 0, consistent.) For theta trivial the sum is the Ramanujan sum (RamanujanSumPrimePower). -/
namespace RamanujanJordan
theorem sum_mod_three_phase (n : ℤ) :
    ∑ s ∈ Finset.range 3, Complex.exp (2 * Real.pi * Complex.I * ((s : ℂ) * (n : ℂ)) / ((3 : ℕ) : ℂ))
      = if ((3 : ℕ) : ℤ) ∣ n then ((3 : ℕ) : ℂ) else 0 :=
  full_sum_nat (by norm_num) n
/-- The twisted Gauss-type sum G_j(theta, n). -/
noncomputable def gaussTwisted (j : ℕ) (θ : DirichletCharacter ℂ (3 ^ j)) (n : ℤ) : ℂ :=
  ∑ r ∈ (Finset.range (3 ^ j)).filter (Nat.Coprime (3 ^ j)),
    θ (r : ZMod (3 ^ j)) * Complex.exp (2 * Real.pi * Complex.I * ((r : ℂ) * (n : ℂ)) / (((3 ^ j : ℕ)) : ℂ))
/-- Statement only, not proved: conductor selection for a nontrivial conductor 3^f. -/
def ConductorSelectionStatement : Prop :=
  ∀ (j : ℕ) (θ : DirichletCharacter ℂ (3 ^ j)) (f : ℕ) (n : ℤ),
    1 ≤ j → 1 ≤ f → f ≤ j → θ.conductor = 3 ^ f →
      (gaussTwisted j θ n ≠ 0 ↔ ((3 : ℤ) ^ (j - f) ∣ n ∧ ¬ ((3 : ℤ) ^ (j - f + 1) ∣ n)))
end RamanujanJordan
