import Mathlib
import RamanujanJordan.UnrollRecursion

/-!
# Class-level unrolled bound with period 6 (blind draft, never compiled)

Abstract.  `p` is a weight with `0 ≤ p ≤ 1` obeying `p x = p (d x) / 2 + r x / 2`.  A class map `κ : X → K`
intertwines `d` with a class dynamics `δ`, `δ^6 = id`, and `r x ≤ R (κ x)` with `R ≥ 0`.  Then

  `p x ≤ (Σ_{k<6} (1/2)^(k+1) R (δ^k (κ x))) / (1 - (1/2)^6)`.

No period of `d` itself is needed: unroll `6 m` steps, collapse the periodic block sum, and use `p ≤ 1` to kill the
tail `(1/2)^(6m) p(...)` as `m → ∞`.  This is the abstract skeleton of the paper's class-level operator `F_2`
(weights `(1/2)^k / (1 - 2^-6)`); the concrete instantiation to `Z/3^a`, with `R` built from the level `a`
bound, is NOT formalized here.
-/

namespace RamanujanJordan.ClassUnroll

theorem block_sum (g : ℕ → ℝ) (hg : ∀ k, g (k + 6) = (1 / 2 : ℝ) ^ 6 * g k) (m : ℕ) :
    ∑ k ∈ Finset.range (6 * m), g k
      = (∑ k ∈ Finset.range 6, g k) * (1 - ((1 / 2 : ℝ) ^ 6) ^ m) / (1 - (1 / 2 : ℝ) ^ 6) := by
  have hq : (1 - (1 / 2 : ℝ) ^ 6) ≠ 0 := by norm_num
  induction m with
  | zero => simp
  | succ m ih =>
    have e : 6 * (m + 1) = 6 + 6 * m := by ring
    rw [e, Finset.sum_range_add]
    have e2 : ∑ x ∈ Finset.range (6 * m), g (6 + x)
        = (1 / 2 : ℝ) ^ 6 * ∑ x ∈ Finset.range (6 * m), g x := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun x _ => ?_)
      rw [add_comm 6 x, hg x]
    rw [e2, ih]
    field_simp
    ring

theorem iter_class {X K : Type*} (d : X → X) (κ : X → K) (δ : K → K)
    (hκ : ∀ x, κ (d x) = δ (κ x)) : ∀ (k : ℕ) (x : X), κ (d^[k] x) = δ^[k] (κ x) := by
  intro k
  induction k with
  | zero => intro x; rfl
  | succ k ih =>
    intro x
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, ih (d x), hκ]

theorem class_unroll_bound {X K : Type*} [Fintype X] [DecidableEq X]
    (p r : X → ℝ) (d : X → X) (κ : X → K) (δ : K → K) (R : K → ℝ)
    (hp0 : ∀ x, 0 ≤ p x) (hp1 : ∀ x, p x ≤ 1)
    (hrec : ∀ x, p x = p (d x) / 2 + r x / 2)
    (hκ : ∀ x, κ (d x) = δ (κ x))
    (hper : ∀ k0, δ^[6] k0 = k0)
    (hR0 : ∀ k0, 0 ≤ R k0)
    (hr : ∀ x, r x ≤ R (κ x)) (x : X) :
    p x ≤ (∑ k ∈ Finset.range 6, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] (κ x)))
            / (1 - (1 / 2 : ℝ) ^ 6) := by
  set T : ℝ := (∑ k ∈ Finset.range 6, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] (κ x)))
            / (1 - (1 / 2 : ℝ) ^ 6) with hT
  have hq : (0 : ℝ) < 1 - (1 / 2 : ℝ) ^ 6 := by norm_num
  have hT0 : 0 ≤ T := by
    rw [hT]
    refine div_nonneg (Finset.sum_nonneg (fun k _ => mul_nonneg (by positivity) (hR0 _))) hq.le
  -- bound for every m
  have key : ∀ m : ℕ, p x ≤ T + ((1 / 2 : ℝ) ^ 6) ^ m := by
    intro m
    have h1 := RamanujanJordan.UnrollRecursion.unroll_iter p r d hrec (6 * m) x
    set g : ℕ → ℝ := fun k => (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] (κ x)) with hg
    have hgper : ∀ k, g (k + 6) = (1 / 2 : ℝ) ^ 6 * g k := by
      intro k
      simp only [hg]
      rw [Function.iterate_add_apply, hper, pow_add, pow_add]
      ring
    have hle : ∑ k ∈ Finset.range (6 * m), (1 / 2 : ℝ) ^ (k + 1) * r (d^[k] x)
        ≤ ∑ k ∈ Finset.range (6 * m), g k := by
      refine Finset.sum_le_sum (fun k _ => ?_)
      simp only [hg]
      refine mul_le_mul_of_nonneg_left ?_ (by positivity)
      have := hr (d^[k] x)
      rwa [iter_class d κ δ hκ k x] at this
    have hblock := block_sum g hgper m
    have htail : (1 / 2 : ℝ) ^ (6 * m) * p (d^[6 * m] x) ≤ ((1 / 2 : ℝ) ^ 6) ^ m := by
      rw [← pow_mul]
      calc (1 / 2 : ℝ) ^ (6 * m) * p (d^[6 * m] x) ≤ (1 / 2 : ℝ) ^ (6 * m) * 1 :=
            mul_le_mul_of_nonneg_left (hp1 _) (by positivity)
        _ = (1 / 2 : ℝ) ^ (6 * m) := mul_one _
    have hsum6 : ∑ k ∈ Finset.range 6, g k = T * (1 - (1 / 2 : ℝ) ^ 6) := by
      rw [hT]; field_simp
    have hTm : ∑ k ∈ Finset.range (6 * m), g k = T * (1 - ((1 / 2 : ℝ) ^ 6) ^ m) := by
      rw [hblock, hsum6]; field_simp
    have hpow0 : 0 ≤ ((1 / 2 : ℝ) ^ 6) ^ m := by positivity
    nlinarith [h1, hle, hTm, htail, hT0, hpow0, mul_nonneg hT0 hpow0]
  by_contra hcon
  push_neg at hcon
  have hpos : 0 < p x - T := by linarith
  obtain ⟨m, hm⟩ := exists_pow_lt_of_lt_one hpos (by norm_num : ((1 / 2 : ℝ) ^ 6) < 1)
  have := key m
  linarith

end RamanujanJordan.ClassUnroll
