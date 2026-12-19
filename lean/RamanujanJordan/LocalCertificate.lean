import Mathlib
import RamanujanJordan.MassStep

/-!
# Local supersolution certificates (blind draft, never compiled)

Abstract comparison principle for the class-level recursion.  A class function `u` with the LOCAL inequality
`u (δ c) + R c ≤ 2 u c` (one successor per class, no series) dominates the periodic geometric sum
`Σ_{k<L} (1/2)^(k+1) R (δ^k c) / (1 - (1/2)^L)` whenever `δ^L = id` on the invariant set `P`:

* `partial_bound`: `Σ_{k<n} (1/2)^(k+1) R(δ^k c) + (1/2)^n u(δ^n c) ≤ u c` for all `n` (induction on `n`).
* `comparison`, `supersolution`: take `n = L`; if moreover `u ≤ ρ w` then `F w ≤ ρ w`.
* `cert_mod9_step_local`: the statement of `MassStep.cert_mod9_step` re-proved from the six local equalities
  `2 (11/21) w9 c = (11/21) w9 (2c mod 9) + Rg Gf c` instead of six-term sums.

The python generator `experiments/local_supersolution_certificate.py` checks the same two local conditions, in exact
integer arithmetic, for `j = 2..11` (linear in the number of unit classes).  NOT formalized here: the link from the
tower's stationary laws to the class operator `F_j` for `j > 2` (the general-`j` analogue of `PredecessorMass.hR9`),
nor any instance with `j > 2`.
-/

namespace RamanujanJordan.LocalCertificate

open RamanujanJordan.MassStep

theorem partial_bound {K : Type*} (P : K → Prop) (δ : K → K) (R u : K → ℝ)
    (hP : ∀ c, P c → P (δ c))
    (hloc : ∀ c, P c → u (δ c) + R c ≤ 2 * u c) :
    ∀ (n : ℕ) (c : K), P c →
      (∑ k ∈ Finset.range n, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] c)) + (1 / 2 : ℝ) ^ n * u (δ^[n] c)
        ≤ u c := by
  intro n
  induction n with
  | zero =>
    intro c _
    simp
  | succ n ih =>
    intro c hc
    have h1 := ih (δ c) (hP c hc)
    have h2 := hloc c hc
    have hs : ∑ k ∈ Finset.range (n + 1), (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] c)
        = (1 / 2 : ℝ) * (∑ k ∈ Finset.range n, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] (δ c)))
          + (1 / 2 : ℝ) * R c := by
      rw [Finset.sum_range_succ', Finset.mul_sum]
      congr 1
      · apply Finset.sum_congr rfl
        intro k _
        rw [Function.iterate_succ_apply]
        ring
      · simp
    have hq : (1 / 2 : ℝ) ^ (n + 1) * u (δ^[n + 1] c)
        = (1 / 2 : ℝ) * ((1 / 2 : ℝ) ^ n * u (δ^[n] (δ c))) := by
      rw [Function.iterate_succ_apply]
      ring
    rw [hs, hq]
    linarith

theorem comparison {K : Type*} (P : K → Prop) (δ : K → K) (R u : K → ℝ) (L : ℕ)
    (hP : ∀ c, P c → P (δ c))
    (hper : ∀ c, P c → δ^[L] c = c)
    (hloc : ∀ c, P c → u (δ c) + R c ≤ 2 * u c) (c : K) (hc : P c) :
    (∑ k ∈ Finset.range L, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] c)) ≤ (1 - (1 / 2 : ℝ) ^ L) * u c := by
  have h := partial_bound P δ R u hP hloc L c hc
  rw [hper c hc] at h
  calc (∑ k ∈ Finset.range L, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] c))
      ≤ u c - (1 / 2 : ℝ) ^ L * u c := by linarith
    _ = (1 - (1 / 2 : ℝ) ^ L) * u c := by ring

theorem supersolution {K : Type*} (P : K → Prop) (δ : K → K) (R u w : K → ℝ) (ρ : ℝ) (L : ℕ)
    (hP : ∀ c, P c → P (δ c))
    (hper : ∀ c, P c → δ^[L] c = c)
    (hloc : ∀ c, P c → u (δ c) + R c ≤ 2 * u c)
    (hrate : ∀ c, P c → u c ≤ ρ * w c)
    (hL : 0 < 1 - (1 / 2 : ℝ) ^ L) (c : K) (hc : P c) :
    (∑ k ∈ Finset.range L, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] c)) / (1 - (1 / 2 : ℝ) ^ L)
      ≤ ρ * w c := by
  rw [div_le_iff₀ hL]
  calc (∑ k ∈ Finset.range L, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] c))
      ≤ (1 - (1 / 2 : ℝ) ^ L) * u c := comparison P δ R u L hP hper hloc c hc
    _ ≤ (1 - (1 / 2 : ℝ) ^ L) * (ρ * w c) := mul_le_mul_of_nonneg_left (hrate c hc) hL.le
    _ = ρ * w c * (1 - (1 / 2 : ℝ) ^ L) := by ring

/-- The six local equalities of the `j = 2` certificate (`u = (11/21) w9`). -/
theorem j2_local (c : ℕ) (hc : c < 9) :
    (11 / 21 : ℝ) * w9 (δm 9 c) + Rg Gf c ≤ 2 * ((11 / 21 : ℝ) * w9 c) := by
  interval_cases c <;> norm_num [δm, Rg, Gf, w9]

theorem δm9_lt (c : ℕ) (_ : c < 9) : δm 9 c < 9 := by
  unfold δm
  exact Nat.mod_lt _ (by norm_num)

theorem δm9_six_of_lt (c : ℕ) (hc : c < 9) : (δm 9)^[6] c = c := by
  have h := δ9_six c
  rwa [Nat.mod_eq_of_lt hc] at h

/-- `MassStep.cert_mod9_step`, re-proved from local inequalities. -/
theorem cert_mod9_step_local (c : ℕ) (hc : c < 9) :
    (∑ k ∈ Finset.range 6, (1 / 2 : ℝ) ^ (k + 1) * Rg Gf ((δm 9)^[k] c)) / (1 - (1 / 2 : ℝ) ^ 6)
      ≤ (11 / 21) * w9 c :=
  supersolution (fun c : ℕ => c < 9) (δm 9) (Rg Gf) (fun c => (11 / 21 : ℝ) * w9 c) w9 (11 / 21) 6
    δm9_lt δm9_six_of_lt j2_local (fun c _ => le_refl _) (by norm_num) c hc

end RamanujanJordan.LocalCertificate
