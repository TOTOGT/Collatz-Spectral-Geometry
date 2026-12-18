/- UNTESTED DRAFT. No Lean toolchain was available; nothing here has been compiled. Kernel-verified count stays 0.
   Claim checked in Python only (three_adic_permutation_checks.py). Read the statements, do not trust the names.
   What it says: an affine map x |-> a*x + b over a commutative ring with a a unit is a bijection, and a composition of such maps is a bijection.
   What it does NOT say: anything about Collatz orbits, nor that 2^-1 and 3 are units in a particular ring (that is the hypothesis `h2`, `h3`). -/
import Mathlib

theorem affine_bijective {R : Type*} [CommRing R] (a b : R) (ha : IsUnit a) :
    Function.Bijective (fun x : R => a * x + b) := by
  obtain ⟨u, rfl⟩ := ha
  refine ⟨fun x y h => ?_, fun y => ⟨(↑u⁻¹ : R) * (y - b), ?_⟩⟩
  · have h' : (u : R) * x = (u : R) * y := add_right_cancel h
    exact (Units.mul_right_inj u).mp h'
  · simp [← mul_assoc]

/-- Shortcut-map branches modulo q written as affine maps with slope 2⁻¹ * 3^b.
    `i2` is an inverse of 2 in `R`; hypotheses `h3` say 3 is a unit. -/
def branch {R : Type*} [CommRing R] (i2 : R) : Bool → R → R
  | false => fun x => i2 * x
  | true  => fun x => i2 * (3 * x + 1)

theorem branch_bijective {R : Type*} [CommRing R] (i2 : R) (h2 : IsUnit i2) (h3 : IsUnit (3 : R))
    (bit : Bool) : Function.Bijective (branch i2 bit) := by
  cases bit
  · simpa [branch] using affine_bijective i2 0 h2
  · have : IsUnit (i2 * 3) := h2.mul h3
    have h := affine_bijective (i2 * 3) i2 this
    convert h using 1
    funext x; simp [branch]; ring

theorem word_bijective {R : Type*} [CommRing R] (i2 : R) (h2 : IsUnit i2) (h3 : IsUnit (3 : R))
    (w : List Bool) : Function.Bijective (w.foldl (fun f b => branch i2 b ∘ f) id) := by
  induction w using List.reverseRecOn with
  | nil => exact Function.bijective_id
  | append_singleton w b ih =>
    simp only [List.foldl_append, List.foldl_cons, List.foldl_nil]
    exact (branch_bijective i2 h2 h3 b).comp ih
