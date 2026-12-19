import Mathlib

/-!
# Ternary fibres: the three lifts of a residue (blind draft, never compiled)

Phase VIII-F, bridge module 1.  Residues mod `3^(m+1)` are `Fin (3 * 3^m)`; the lifts of `b : Fin (3^m)` are
`b + 3^m * a` for `a : Fin 3`, implemented through `finProdFinEquiv`.

* `lift_val`: value of the lift.
* `lift_mod`: the lift reduces to `b` mod `3^m`.
* `sum_lifts`: a sum over `Fin (3 * 3^m)` is the double sum over residues and lifts.
* `fibre_card`: the fibre of reduction over `b` has exactly three elements.

Only these finite-combinatorial facts; the dynamics (the maps A and B) are not touched here.
-/

namespace RamanujanJordan.TernaryFibres

/-- The lift of `b` with ternary digit `a`: value `b + 3^m * a`. -/
def lift (m : ℕ) (a : Fin 3) (b : Fin (3 ^ m)) : Fin (3 * 3 ^ m) :=
  finProdFinEquiv (a, b)

theorem lift_val (m : ℕ) (a : Fin 3) (b : Fin (3 ^ m)) :
    ((lift m a b : Fin (3 * 3 ^ m)) : ℕ) = (b : ℕ) + 3 ^ m * (a : ℕ) := rfl

theorem lift_mod (m : ℕ) (a : Fin 3) (b : Fin (3 ^ m)) :
    ((lift m a b : Fin (3 * 3 ^ m)) : ℕ) % 3 ^ m = (b : ℕ) := by
  rw [lift_val, Nat.add_mul_mod_self_left]
  exact Nat.mod_eq_of_lt b.isLt

theorem sum_lifts {M : Type*} [AddCommMonoid M] (m : ℕ) (g : Fin (3 * 3 ^ m) → M) :
    ∑ y, g y = ∑ b : Fin (3 ^ m), ∑ a : Fin 3, g (lift m a b) := by
  rw [← Equiv.sum_comp finProdFinEquiv g, Fintype.sum_prod_type_right]
  rfl

theorem fibre_card (m : ℕ) (b : Fin (3 ^ m)) :
    (Finset.univ.filter (fun y : Fin (3 * 3 ^ m) => (y : ℕ) % 3 ^ m = (b : ℕ))).card = 3 := by
  rw [Finset.card_filter, sum_lifts]
  simp [lift_mod, Fin.val_inj, Finset.sum_const, Finset.card_univ, Fintype.card_fin]

end RamanujanJordan.TernaryFibres
