import Mathlib
import RamanujanJordan.RateSandwich
import RamanujanJordan.FeketeRate

/-!
# Submultiplicativity of the stationary maximum and the existence of the exponential rate (blind draft, never compiled)

`M_a = Mmax a` is the maximum of the stationary law `piLaw a` on `ZMod (3^a)`.  Hand-derived argument (re-derived this
session; the numerical check is in the repository):

* `cond_bound`: for all `a b` and every `x : X (a+b)`, `π_{a+b}(x) ≤ M_a · π_b(x mod 3^b)`.  Induction on `b`.
  `b = 0` is `π_a ≤ M_a` (and `π_0 = 1`).  Step: put `d(x) = M_a π_{b+1}(x mod 3^{b+1}) − π_{a+b+1}(x)`.  The predecessor
  form gives `2π(x) = π(2x) + Σ_{βz = x} π_{·}(z)` at both levels; the odd-branch map `β` commutes with the reductions
  (`beta_comm`), the fibre has at most one point, and the induction hypothesis bounds the lower-level mass.  Hence
  `d(2x) ≤ 2 d(x)` for all `x`; at a minimiser `x0` of `d`, `d(x0) ≤ d(2 x0) ≤ 2 d(x0)`, so `d(x0) ≥ 0`.
* `submult`: `M_{a+b} ≤ M_a M_b`.
* `rate_limit_log`, `rate_limit`: the instantiation of `FeketeRate.fekete_rate` with the compiled window of
  `RateSandwich`: the limit `λ = lim M_n^(1/n)` exists and `1/2 ≤ λ ≤ 11/21`.

Not claimed here: the value of `λ` (`λ = 1/2` is open).
-/

namespace RamanujanJordan.Submultiplicative

open RamanujanJordan.CollatzTower RamanujanJordan.PredecessorMass RamanujanJordan.RateSandwich
  RamanujanJordan.HalvingTower

theorem eq_of_two_mul_eq (n : ℕ) (x y : X n) (h : 2 * x = 2 * y) : x = y := by
  calc x = (half n * 2) * x := by rw [mul_comm (half n) 2, half_spec, one_mul]
    _ = half n * (2 * x) := by rw [mul_assoc]
    _ = half n * (2 * y) := by rw [h]
    _ = (half n * 2) * y := by rw [mul_assoc]
    _ = y := by rw [mul_comm (half n) 2, half_spec, one_mul]

theorem hom_two {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) : f (2 : R) = (2 : S) := by
  rw [show (2 : R) = 1 + 1 by ring, map_add, map_one]
  ring

theorem hom_three {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) : f (3 : R) = (3 : S) := by
  rw [show (3 : R) = 1 + 1 + 1 by ring, map_add, map_add, map_one]
  ring

theorem beta_spec (m : ℕ) (z : X m) (zh : X (m + 1)) (h : ρ m zh = z) :
    2 * β m z = 3 * zh + 1 := by
  have h1 : 3 * zh = 3 * ((z.val : ℕ) : X (m + 1)) := by
    apply three_mul_eq
    rw [h, ρ_val]
  unfold β bMap
  rw [← mul_assoc, half_spec, one_mul]
  rw [h1]

theorem beta_comm (m n : ℕ) (φ : X (m + 1) →+* X (n + 1)) (ψ : X m →+* X n)
    (hc : ∀ y, ρ n (φ y) = ψ (ρ m y)) (z : X m) :
    φ (β m z) = β n (ψ z) := by
  apply eq_of_two_mul_eq
  have h1 := beta_spec m z ((z.val : ℕ) : X (m + 1)) (ρ_val m z)
  have h2 : 2 * φ (β m z) = 3 * φ ((z.val : ℕ) : X (m + 1)) + 1 := by
    have h4 := congrArg φ h1
    rw [map_mul, map_add, map_mul, map_one, hom_two φ, hom_three φ] at h4
    exact h4
  have h3 := beta_spec n (ψ z) (φ ((z.val : ℕ) : X (m + 1))) (by rw [hc, ρ_val])
  rw [h2, h3]

/-- Reduction `Z/3^(a+b) → Z/3^b`. -/
def red (a b : ℕ) : X (a + b) →+* X b :=
  ZMod.castHom (pow_dvd_pow 3 (Nat.le_add_left b a)) (ZMod (3 ^ b))

theorem red_compat (a b : ℕ) (y : X (a + (b + 1))) :
    ρ b (red a (b + 1) y) = red a b (ρ (a + b) y) := by
  have h := RingHom.ext_zmod ((ρ b).comp (red a (b + 1))) ((red a b).comp (ρ (a + b)))
  exact congrFun (congrArg DFunLike.coe h) y

theorem Mmax_nonneg (n : ℕ) : 0 ≤ Mmax n :=
  le_trans (piLaw_nonneg n 0) (le_Mmax n 0)

theorem Mmax_pos (n : ℕ) : 0 < Mmax n :=
  lt_of_lt_of_le (by positivity) (lower_bound n)

theorem piLaw_zero (y : X 0) : piLaw 0 y = 1 := by
  haveI : Subsingleton (X 0) := by
    show Subsingleton (ZMod 1)
    infer_instance
  have e := Fintype.sum_subsingleton (piLaw 0) (0 : X 0)
  have hm := piLaw_mass 0
  rw [Subsingleton.elim y 0]
  linarith

theorem fibre_le (a b : ℕ) (ih : ∀ y : X (a + b), piLaw (a + b) y ≤ Mmax a * piLaw b (red a b y))
    (x : X (a + b + 1)) :
    ∑ z ∈ Finset.univ.filter (fun z => β (a + b) z = x), piLaw (a + b) z
      ≤ Mmax a * ∑ z' ∈ Finset.univ.filter (fun z' => β b z' = red a (b + 1) x), piLaw b z' := by
  have hM : 0 ≤ Mmax a := Mmax_nonneg a
  have hS : 0 ≤ ∑ z' ∈ Finset.univ.filter (fun z' => β b z' = red a (b + 1) x), piLaw b z' :=
    Finset.sum_nonneg (fun z _ => piLaw_nonneg b z)
  refine fibre_sum_le (piLaw (a + b)) x _ (mul_nonneg hM hS) ?_
  intro z hz
  refine le_trans (ih z) ?_
  refine mul_le_mul_of_nonneg_left ?_ hM
  have hb : β b (red a b z) = red a (b + 1) x := by
    rw [← hz]
    exact (beta_comm (a + b) b (red a (b + 1)) (red a b) (red_compat a b) z).symm
  exact Finset.single_le_sum (f := piLaw b) (fun w _ => piLaw_nonneg b w) (by simp [hb])

theorem arith_step (M q q2 Sq p p2 Sp : ℝ) (hq : q = (q2 + Sq) / 2) (hp : p = (p2 + Sp) / 2)
    (hf : Sp ≤ M * Sq) : M * q2 - p2 ≤ 2 * (M * q - p) := by
  rw [hq, hp]
  nlinarith [hf]

theorem cond_bound (a : ℕ) : ∀ (b : ℕ) (x : X (a + b)),
    piLaw (a + b) x ≤ Mmax a * piLaw b (red a b x) := by
  intro b
  induction b with
  | zero =>
    intro x
    rw [piLaw_zero, mul_one]
    exact le_Mmax a x
  | succ b ih =>
    have key : ∀ x : X (a + b + 1),
        (Mmax a * piLaw (b + 1) (red a (b + 1) (2 * x)) - piLaw (a + b + 1) (2 * x))
          ≤ 2 * (Mmax a * piLaw (b + 1) (red a (b + 1) x) - piLaw (a + b + 1) x) := by
      intro x
      have hp := RamanujanJordan.UnrollRecursion.pred_form_of_stat (piLaw (a + b + 1))
        (A (a + b + 1)) (B (a + b + 1)) (piLaw_stat (a + b + 1)) x
      rw [pred_mass (a + b) (piLaw (a + b + 1)) (piLaw (a + b)) (piLaw_stat _) (piLaw_stat _)
        (piLaw_mass _) (piLaw_mass _) x, A_symm] at hp
      have hq := RamanujanJordan.UnrollRecursion.pred_form_of_stat (piLaw (b + 1))
        (A (b + 1)) (B (b + 1)) (piLaw_stat (b + 1)) (red a (b + 1) x)
      rw [pred_mass b (piLaw (b + 1)) (piLaw b) (piLaw_stat _) (piLaw_stat _)
        (piLaw_mass _) (piLaw_mass _) (red a (b + 1) x), A_symm] at hq
      have hf := fibre_le a b ih x
      have hred : red a (b + 1) (2 * x) = 2 * red a (b + 1) x := by
        rw [map_mul, hom_two (red a (b + 1))]
      rw [hred]
      exact arith_step _ _ _ _ _ _ _ hq hp hf
    intro x
    obtain ⟨x0, _, hx0⟩ := Finset.exists_min_image (Finset.univ : Finset (X (a + b + 1)))
      (fun y => Mmax a * piLaw (b + 1) (red a (b + 1) y) - piLaw (a + b + 1) y)
      ⟨0, Finset.mem_univ _⟩
    have h1 := key x0
    have h2 : Mmax a * piLaw (b + 1) (red a (b + 1) x0) - piLaw (a + b + 1) x0
        ≤ Mmax a * piLaw (b + 1) (red a (b + 1) (2 * x0)) - piLaw (a + b + 1) (2 * x0) :=
      hx0 (2 * x0) (Finset.mem_univ _)
    have h3 : Mmax a * piLaw (b + 1) (red a (b + 1) x0) - piLaw (a + b + 1) x0
        ≤ Mmax a * piLaw (b + 1) (red a (b + 1) x) - piLaw (a + b + 1) x :=
      hx0 x (Finset.mem_univ _)
    show piLaw (a + b + 1) x ≤ Mmax a * piLaw (b + 1) (red a (b + 1) x)
    linarith

theorem submult (a b : ℕ) : Mmax (a + b) ≤ Mmax a * Mmax b := by
  apply Mmax_le
  intro x
  calc piLaw (a + b) x ≤ Mmax a * piLaw b (red a b x) := cond_bound a b x
    _ ≤ Mmax a * Mmax b := mul_le_mul_of_nonneg_left (le_Mmax b _) (Mmax_nonneg a)

theorem rate_limit_log : ∃ l : ℝ,
    Filter.Tendsto (fun n : ℕ => Real.log (Mmax n) / n) Filter.atTop (nhds l) ∧
      -Real.log 2 ≤ l ∧ l ≤ Real.log (11 / 21) := by
  obtain ⟨l, ht, hl, _⟩ := RamanujanJordan.FeketeRate.fekete_rate Mmax Mmax_pos submult
    (fun n _ => lower_bound n)
  refine ⟨l, ht, hl, ?_⟩
  have hg : Filter.Tendsto
      (fun n : ℕ => (Real.log (22 / 63) - 2 * Real.log (11 / 21)) / n + Real.log (11 / 21))
      Filter.atTop (nhds (Real.log (11 / 21))) := by
    have := (tendsto_const_div_atTop_nhds_zero_nat
      (Real.log (22 / 63) - 2 * Real.log (11 / 21))).add_const (Real.log (11 / 21))
    simpa using this
  refine le_of_tendsto_of_tendsto ht hg ?_
  refine Filter.eventually_atTop.mpr ⟨2, fun n hn => ?_⟩
  show Real.log (Mmax n) / (n : ℝ)
    ≤ (Real.log (22 / 63) - 2 * Real.log (11 / 21)) / (n : ℝ) + Real.log (11 / 21)
  obtain ⟨k, hk⟩ : ∃ k, n = k + 2 := ⟨n - 2, by omega⟩
  have hnr : (n : ℝ) = (k : ℝ) + 2 := by rw [hk]; push_cast; ring
  have hn : (0 : ℝ) < (n : ℝ) := by rw [hnr]; positivity
  have hup := upper_bound k
  have hlog : Real.log (Mmax n) ≤ Real.log (22 / 63) + (k : ℝ) * Real.log (11 / 21) := by
    rw [hk]
    calc Real.log (Mmax (k + 2)) ≤ Real.log ((22 / 63) * (11 / 21) ^ k) :=
          Real.log_le_log (Mmax_pos _) hup
      _ = Real.log (22 / 63) + (k : ℝ) * Real.log (11 / 21) := by
          rw [Real.log_mul (by norm_num) (by positivity), Real.log_pow]
  rw [div_le_iff₀ hn]
  have h5 : ((Real.log (22 / 63) - 2 * Real.log (11 / 21)) / (n : ℝ) + Real.log (11 / 21)) * (n : ℝ)
      = Real.log (22 / 63) + (k : ℝ) * Real.log (11 / 21) := by
    rw [hnr]
    field_simp
    ring
  rw [h5]
  exact hlog

theorem rate_limit : ∃ lam : ℝ,
    Filter.Tendsto (fun n : ℕ => (Mmax n) ^ ((1 : ℝ) / n)) Filter.atTop (nhds lam) ∧
      (1 / 2 : ℝ) ≤ lam ∧ lam ≤ 11 / 21 := by
  obtain ⟨l, ht, hl, hu⟩ := rate_limit_log
  refine ⟨Real.exp l, ?_, ?_, ?_⟩
  · have h := (Real.continuous_exp.tendsto l).comp ht
    refine h.congr (fun n => ?_)
    show Real.exp (Real.log (Mmax n) / (n : ℝ)) = (Mmax n) ^ ((1 : ℝ) / n)
    rw [Real.rpow_def_of_pos (Mmax_pos n)]
    congr 1
    ring
  · calc (1 / 2 : ℝ) = Real.exp (-Real.log 2) := by
          rw [Real.exp_neg, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
          norm_num
      _ ≤ Real.exp l := Real.exp_le_exp.mpr hl
  · calc Real.exp l ≤ Real.exp (Real.log (11 / 21)) := Real.exp_le_exp.mpr hu
      _ = 11 / 21 := Real.exp_log (by norm_num)

end RamanujanJordan.Submultiplicative
