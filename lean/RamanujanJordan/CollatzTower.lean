import Mathlib
import RamanujanJordan.HalvingTower
import RamanujanJordan.StationaryTower

/-!
# The Collatz tower over `ZMod (3^m)` and uniqueness of stationary laws (blind draft, never compiled)

`X m = ZMod (3^m)`, `A m x = x/2`, `B m x = (3x+1)/2` (halving = multiplication by an element `h` with `2h = 1`),
reduction `ρ m = ZMod.castHom`.  Instantiates `StationaryTower.tower_unique`, so at every level there is at most
one stationary weight of total mass 1.  Existence of a stationary weight is NOT proved here.
-/

namespace RamanujanJordan.CollatzTower

open RamanujanJordan.HalvingTower

abbrev X (m : ℕ) : Type := ZMod (3 ^ m)

instance (m : ℕ) : NeZero (3 ^ m) := ⟨pow_ne_zero m (by norm_num)⟩

theorem exists_half (m : ℕ) : ∃ h : ZMod (3 ^ m), 2 * h = 1 := by
  obtain ⟨k, hk⟩ : Odd (3 ^ m) := Odd.pow (by decide)
  refine ⟨((k + 1 : ℕ) : ZMod (3 ^ m)), ?_⟩
  have e : (2 : ZMod (3 ^ m)) * ((k + 1 : ℕ) : ZMod (3 ^ m)) = ((2 * (k + 1) : ℕ) : ZMod (3 ^ m)) := by
    push_cast; ring
  have e2 : 2 * (k + 1) = 3 ^ m + 1 := by rw [hk]; ring
  rw [e, e2, Nat.cast_add, ZMod.natCast_self, zero_add, Nat.cast_one]

noncomputable def half (m : ℕ) : ZMod (3 ^ m) := Classical.choose (exists_half m)

theorem half_spec (m : ℕ) : 2 * half m = 1 := Classical.choose_spec (exists_half m)

noncomputable def A (m : ℕ) : X m ≃ X m := halveEquiv (half m) (half_spec m)

noncomputable def B (m : ℕ) (x : X m) : X m := bMap (half m) x

def ρ (m : ℕ) : X (m + 1) →+* X m := ZMod.castHom (pow_dvd_pow 3 (Nat.le_succ m)) (ZMod (3 ^ m))

theorem ρ_half (m : ℕ) : ρ m (half (m + 1)) = half m :=
  halve_hom (ρ m) (half (m + 1)) (half m) (half_spec (m + 1)) (half_spec m)

theorem ρ_natCast (m a : ℕ) : ρ m (a : X (m + 1)) = (a : X m) := map_natCast (ρ m) a

theorem ρ_val (m : ℕ) (z : X m) : ρ m ((z.val : ℕ) : X (m + 1)) = z := by
  rw [ρ_natCast]
  exact ZMod.natCast_zmod_val z

/-- Reduction identifies `y, y'` only if `3y = 3y'` one level up. -/
theorem three_mul_eq (m : ℕ) (y y' : X (m + 1)) (h : ρ m y = ρ m y') : 3 * y = 3 * y' := by
  have hy : ((y.val : ℕ) : X (m + 1)) = y := ZMod.natCast_zmod_val y
  have hy' : ((y'.val : ℕ) : X (m + 1)) = y' := ZMod.natCast_zmod_val y'
  rw [← hy, ← hy'] at h
  rw [ρ_natCast, ρ_natCast] at h
  have hmod : y.val ≡ y'.val [MOD 3 ^ m] := (ZMod.natCast_eq_natCast_iff _ _ _).mp h
  have h3 : 3 * y.val ≡ 3 * y'.val [MOD 3 * 3 ^ m] := Nat.ModEq.mul_left' 3 hmod
  rw [← pow_succ'] at h3
  have := (ZMod.natCast_eq_natCast_iff _ _ _).mpr h3
  rw [← hy, ← hy']
  simpa using this

noncomputable def β (m : ℕ) (z : X m) : X (m + 1) :=
  bMap (half (m + 1)) ((z.val : ℕ) : X (m + 1))

theorem ρ_A (m : ℕ) (y : X (m + 1)) : ρ m (A (m + 1) y) = A m (ρ m y) := by
  show ρ m (half (m + 1) * y) = half m * ρ m y
  exact hom_halve (ρ m) _ _ (ρ_half m) y

theorem ρ_B (m : ℕ) (y : X (m + 1)) : ρ m (B (m + 1) y) = B m (ρ m y) :=
  hom_bMap (ρ m) _ _ (ρ_half m) y

theorem B_factors (m : ℕ) (y : X (m + 1)) : B (m + 1) y = β m (ρ m y) := by
  unfold B β bMap
  have : 3 * y = 3 * (((ρ m y).val : ℕ) : X (m + 1)) :=
    three_mul_eq m y _ (by rw [ρ_val])
  rw [this]

/-- At every level of the Collatz tower there is at most one stationary weight of total mass 1. -/
theorem collatz_stationary_unique (m : ℕ) (p q : X m → ℝ)
    (hp : ∀ h : X m → ℝ, ∑ x, p x * ((h (A m x) + h (B m x)) / 2) = ∑ x, p x * h x)
    (hq : ∀ h : X m → ℝ, ∑ x, q x * ((h (A m x) + h (B m x)) / 2) = ∑ x, q x * h x)
    (mp : ∑ x, p x = 1) (mq : ∑ x, q x = 1) : p = q :=
  RamanujanJordan.StationaryTower.tower_unique (X := X) (fun m => ρ m) A B β ρ_A ρ_B B_factors
    (by show Subsingleton (ZMod 1); infer_instance) m p q hp hq mp mq

end RamanujanJordan.CollatzTower
