import Mathlib

/-!
# Stationary energy identity, affine conjugacy and digit preservation (blind draft, never compiled)

Three small facts behind the relayed Phase VIII argument for the Collatz transfer operator
`P f (x) = (f (x/2) + f ((3x+1)/2)) / 2` on `Z/3^a`:

1. `energy_identity`: under stationarity of `p` for the two branches `A`, `B` (abstract finite set),
   `‖f‖² - ‖(f∘A + f∘B)/2‖² = (1/4) Σ p x (f(A x) - f(B x))²`.
2. `affine_conjugacy`: in any commutative ring where `u = 1/2` and `v = 1/4` (`2u = 1`, `4v = 1`),
   `3y + u + v = 3 (y + v)`, so `T y = 3y + 1/2` becomes `z ↦ 3z` for `z = y + 1/4`.
3. `firstDigit_mul_three`: the first nonzero ternary digit is unchanged by multiplication by 3.

Also here: `mass_bound` (max-principle step giving `pi <= 2m/3`), `centered_sum`, `gap_bound`.
This file proves only these abstract facts. It does NOT construct the Collatz chain, does NOT show the
real stationary law satisfies the hypotheses of `mass_bound`, and does NOT prove that sigma_a tends to 1;
those need the stationary measure and the exceptional-set computation, which are not defined here.
-/

namespace RamanujanJordan.StationaryEnergy

variable {X : Type*} [Fintype X]

theorem energy_identity (p : X → ℝ) (A B : X → X)
    (stat : ∀ h : X → ℝ, ∑ x, p x * ((h (A x) + h (B x)) / 2) = ∑ x, p x * h x)
    (f : X → ℝ) :
    ∑ x, p x * f x ^ 2 - ∑ x, p x * ((f (A x) + f (B x)) / 2) ^ 2
      = (1 / 4) * ∑ x, p x * (f (A x) - f (B x)) ^ 2 := by
  have h : ∑ x, p x * ((f (A x) ^ 2 + f (B x) ^ 2) / 2) = ∑ x, p x * f x ^ 2 :=
    stat (fun y => f y ^ 2)
  have h1 : ∑ x, p x * ((f (A x) + f (B x)) / 2) ^ 2
      = ∑ x, p x * ((f (A x) ^ 2 + f (B x) ^ 2) / 2)
        - (1 / 4) * ∑ x, p x * (f (A x) - f (B x)) ^ 2 := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro x _
    ring
  rw [h1, h]
  ring

theorem affine_conjugacy {R : Type*} [CommRing R] (u v y : R) (hu : 2 * u = 1) (hv : 4 * v = 1) :
    3 * y + u + v = 3 * (y + v) := by
  have huv : u = 2 * v := by
    calc u = u * (4 * v) := by rw [hv, mul_one]
      _ = (2 * u) * (2 * v) := by ring
      _ = 2 * v := by rw [hu, one_mul]
  rw [huv]
  ring

/-- First nonzero ternary digit, counted from the least significant digit. -/
def firstDigit (z : ℕ) : ℕ := (z / 3 ^ (padicValNat 3 z)) % 3

theorem firstDigit_mul_three (z : ℕ) (hz : z ≠ 0) : firstDigit (3 * z) = firstDigit z := by
  have hv : padicValNat 3 (3 * z) = padicValNat 3 z + 1 := by
    rw [padicValNat.mul (by norm_num) hz, padicValNat_self]
    omega
  unfold firstDigit
  rw [hv, pow_succ, mul_comm (3 ^ padicValNat 3 z) 3, Nat.mul_div_mul_left _ _ (by norm_num : 0 < 3)]

/-- Max-principle step for the stationary mass recursion.
`d` is the doubling map, `r x` the part of the stationary mass that arrives through the `3x+1`
branch.  Hypotheses: `pi x = pi (d x) / 2 + r x / 2`, `0 <= pi`, `0 <= r <= m`, and `r` never fires
at both `x` and `d x`.  Conclusion `pi x <= 2m/3`.  Abstract: it does not construct the Collatz chain
or prove that the real stationary law satisfies these hypotheses (that uses marginal consistency,
checked on paper and numerically only). -/
theorem mass_bound [Nonempty X] (pi r : X → ℝ) (d : X → X) (m : ℝ)
    (hpi : ∀ x, 0 ≤ pi x) (hr0 : ∀ x, 0 ≤ r x) (hrm : ∀ x, r x ≤ m)
    (hrec : ∀ x, pi x = pi (d x) / 2 + r x / 2)
    (hex : ∀ x, r x ≠ 0 → r (d x) = 0) :
    ∀ x, pi x ≤ 2 * m / 3 := by
  obtain ⟨x0, _, hx0⟩ := Finset.exists_max_image Finset.univ pi Finset.univ_nonempty
  have hmax : ∀ x, pi x ≤ pi x0 := fun x => hx0 x (Finset.mem_univ x)
  have hm : 0 ≤ m := le_trans (hr0 x0) (hrm x0)
  have key : ∀ x, pi x ≤ pi x0 / 4 + m / 2 := by
    intro x
    have h1 := hrec x
    have h2 := hrec (d x)
    have h3 := hmax (d (d x))
    have h4 := hrm x
    have h5 := hrm (d x)
    have h6 := hr0 x
    by_cases hx : r x = 0
    · rw [hx] at h1
      linarith
    · have h7 := hex x hx
      rw [h7] at h2
      linarith
  have h := key x0
  intro x
  have := hmax x
  linarith

theorem centered_sum (p : X → ℝ) (hsum : ∑ x, p x = 1) (f : X → ℝ) :
    ∑ x, p x * (f x - ∑ y, p y * f y) = 0 := by
  have : ∑ x, p x * (f x - ∑ y, p y * f y)
      = ∑ x, p x * f x - (∑ x, p x) * (∑ y, p y * f y) := by
    rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl (fun x _ => by ring)
  rw [this, hsum]
  ring

/-- Contraction-gap bound: if the branch-difference energy of `f` is at most `4L` and the variance of
`f` is at least `V > 0`, then the centered function `g = f - E f` loses at most the fraction `L/V`
of its energy under the averaging operator.  Pure real-number statement over a finite weighted set. -/
theorem gap_bound (p : X → ℝ) (A B : X → X) (hp : ∀ x, 0 ≤ p x)
    (stat : ∀ h : X → ℝ, ∑ x, p x * ((h (A x) + h (B x)) / 2) = ∑ x, p x * h x)
    (f : X → ℝ) (L V : ℝ) (hV : 0 < V)
    (hVar : V ≤ ∑ x, p x * (f x - ∑ y, p y * f y) ^ 2)
    (hL : (1 / 4) * ∑ x, p x * (f (A x) - f (B x)) ^ 2 ≤ L) :
    ∑ x, p x * (f x - ∑ y, p y * f y) ^ 2
      - ∑ x, p x * (((f (A x) - ∑ y, p y * f y) + (f (B x) - ∑ y, p y * f y)) / 2) ^ 2
      ≤ (L / V) * ∑ x, p x * (f x - ∑ y, p y * f y) ^ 2 := by
  set c := ∑ y, p y * f y with hc
  have hid : ∑ x, p x * (f x - c) ^ 2
      - ∑ x, p x * (((f (A x) - c) + (f (B x) - c)) / 2) ^ 2
      = (1 / 4) * ∑ x, p x * ((f (A x) - c) - (f (B x) - c)) ^ 2 :=
    energy_identity p A B stat (fun x => f x - c)
  have hdiff : ∑ x, p x * ((f (A x) - c) - (f (B x) - c)) ^ 2
      = ∑ x, p x * (f (A x) - f (B x)) ^ 2 :=
    Finset.sum_congr rfl (fun x _ => by ring)
  rw [hdiff] at hid
  rw [hid]
  have hnn : 0 ≤ ∑ x, p x * (f (A x) - f (B x)) ^ 2 :=
    Finset.sum_nonneg (fun x _ => mul_nonneg (hp x) (sq_nonneg _))
  have hL0 : 0 ≤ L := le_trans (by linarith) hL
  have hLV : 0 ≤ L / V := div_nonneg hL0 hV.le
  have h1 : L / V * V = L := div_mul_cancel₀ L hV.ne'
  have h2 : L / V * V ≤ L / V * ∑ x, p x * (f x - c) ^ 2 :=
    mul_le_mul_of_nonneg_left hVar hLV
  linarith

end RamanujanJordan.StationaryEnergy
