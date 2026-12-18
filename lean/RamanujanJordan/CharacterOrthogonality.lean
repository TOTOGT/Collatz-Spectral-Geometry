import Mathlib
/-! UNTESTED DRAFT (first of the seven planned Ramanujan/Jordan modules). Thin wrappers over Mathlib's multiplicative-character sums.
Both lemma names are recalled, not checked: `MulChar.sum_eq_zero_of_ne_one` and `MulChar.sum_one_eq_card_units`. If the CI run reports unknown identifiers,
that is information about Mathlib's current API, not about the mathematics. Statements only restate Mathlib; nothing here is new. -/
namespace RamanujanJordan
theorem sum_nontrivial_char_eq_zero {n : ℕ} [NeZero n] (χ : MulChar (ZMod n) ℂ) (hχ : χ ≠ 1) :
    ∑ a : ZMod n, χ a = 0 :=
  MulChar.sum_eq_zero_of_ne_one hχ
theorem sum_trivial_char_eq_card_units {n : ℕ} [NeZero n] :
    ∑ a : ZMod n, (1 : MulChar (ZMod n) ℂ) a = Fintype.card (ZMod n)ˣ :=
  MulChar.sum_one_eq_card_units
end RamanujanJordan
