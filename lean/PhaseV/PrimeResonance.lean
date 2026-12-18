import Mathlib
/-! UNTESTED DRAFT (Phase V). The prime-resonance obstruction is the contrapositive of transitivity of divisibility. -/
namespace PhaseV
theorem prime_resonance_obstruction (D C : ℤ) (p : ℤ) (hpD : p ∣ D) (hpC : ¬ p ∣ C) : ¬ D ∣ C :=
  fun h => hpC (dvd_trans hpD h)
theorem prime_power_criterion (D C : ℤ) : D ∣ C → ∀ q : ℤ, q ∣ D → q ∣ C :=
  fun h q hq => dvd_trans hq h
/-- the converse used by the criterion: if every prime power exactly dividing D divides C, then D divides C;
NOT stated formally here (needs the factorisation API; TODO). -/
end PhaseV
