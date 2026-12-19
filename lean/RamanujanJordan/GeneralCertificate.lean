import Mathlib
import RamanujanJordan.PredecessorMass
import RamanujanJordan.StationaryMassBound
import RamanujanJordan.LocalCertificate
import RamanujanJordan.RateSandwich
import RamanujanJordan.Submultiplicative

/-!
# General-`j` link: local certificates bound the stationary maximum (blind draft, never compiled)

Generalises the `j = 2` argument (`PredecessorMass.hR9`, `MassStep.cert_mod9_step`, `StationaryMassBound`) to classes mod `3^(i+1)`
(`j = i + 1`), period `L = 2 * 3^i = φ(3^(i+1))`, predecessor class read mod `3^i`.

* `class_unroll_bound_L`, `mass_step_L`: the period-6 lemmas with an arbitrary period `L`.
* `Gn`, `Rw`: the class operator data (maximum over the three lifts mod `3^(i+1)`; the predecessor class `(2c-1)/3 mod 3^i`).
* `hRj`: the predecessor-fibre sum is at most `t * Rw (x mod 3^(i+1))` when the lower level obeys `q z ≤ t * Gn (z mod 3^i)`.
* `support_units`: the stationary weight vanishes on multiples of 3 (class closed under doubling, no odd-branch predecessor).
* `engine`: from a local certificate `(w, u, ρ)` (`u (2c) + Rw c ≤ 2 u c`, `u ≤ ρ w`, `w ≥ 1` on units) the induction
  `π_{i+1+n} x ≤ C ρ^n w (x mod 3^(i+1))`.
* `Mmax_bound`, `lam_le_of_bound`, `rate_limit_of_nat_certificate`: `M_{i+1+n} ≤ W ρ^n`, hence `λ ≤ ρ`.

What this establishes, if it compiles: for integer vectors satisfying the finite inequalities, `M_a` decays at rate `ρ` and the Fekete limit
`λ ≤ ρ`.  What it does NOT establish: that any particular vector satisfies the inequalities (that is the per-`j` data modules), `λ = 1/2`,
or anything about a single Collatz orbit.  Independent review: none.  No `native_decide`.
-/

namespace RamanujanJordan.GeneralCertificate

open RamanujanJordan.CollatzTower RamanujanJordan.MassStep RamanujanJordan.PredecessorMass
open RamanujanJordan.RateSandwich

/-! ### Period-`L` unrolling -/

theorem class_unroll_bound_L {X K : Type*} [Fintype X] [DecidableEq X]
    (L : ℕ) (hL : 0 < 1 - (1 / 2 : ℝ) ^ L)
    (p r : X → ℝ) (d : X → X) (κ : X → K) (δ : K → K) (R : K → ℝ)
    (hrec : ∀ x, p x = p (d x) / 2 + r x / 2)
    (hκ : ∀ x, κ (d x) = δ (κ x))
    (hper : ∀ x, δ^[L] (κ x) = κ x)
    (hr : ∀ x, r x ≤ R (κ x)) (x : X) :
    p x ≤ (∑ k ∈ Finset.range L, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] (κ x)))
            / (1 - (1 / 2 : ℝ) ^ L) := by
  classical
  obtain ⟨y, hy, hmax⟩ := Finset.exists_max_image (Finset.univ.filter (fun z => κ z = κ x)) p
    ⟨x, by simp⟩
  have hyc : κ y = κ x := (Finset.mem_filter.mp hy).2
  have h1 := RamanujanJordan.UnrollRecursion.unroll_iter p r d hrec L y
  have hle : ∑ k ∈ Finset.range L, (1 / 2 : ℝ) ^ (k + 1) * r (d^[k] y)
      ≤ ∑ k ∈ Finset.range L, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] (κ x)) := by
    refine Finset.sum_le_sum (fun k _ => ?_)
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    have := hr (d^[k] y)
    rwa [RamanujanJordan.ClassUnroll.iter_class d κ δ hκ k y, hyc] at this
  have hcls : κ (d^[L] y) = κ x := by
    rw [RamanujanJordan.ClassUnroll.iter_class d κ δ hκ L y, hyc]
    exact hper x
  have htail : p (d^[L] y) ≤ p y :=
    hmax _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hcls⟩)
  have hpx : p x ≤ p y := hmax x (Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl⟩)
  rw [le_div_iff₀ hL]
  have h2 : (1 / 2 : ℝ) ^ L * p (d^[L] y) ≤ (1 / 2 : ℝ) ^ L * p y :=
    mul_le_mul_of_nonneg_left htail (by positivity)
  have h3 : p y * (1 - (1 / 2 : ℝ) ^ L)
      ≤ ∑ k ∈ Finset.range L, (1 / 2 : ℝ) ^ (k + 1) * R (δ^[k] (κ x)) := by
    nlinarith [h1, hle, h2]
  nlinarith [h3, hpx, hL]

theorem mass_step_L (m M L : ℕ) (hL : 0 < 1 - (1 / 2 : ℝ) ^ L) (hM : M ∣ 3 ^ (m + 1))
    (p : X (m + 1) → ℝ) (q : X m → ℝ)
    (hp : ∀ h : X (m + 1) → ℝ,
      ∑ x, p x * ((h (A (m + 1) x) + h (B (m + 1) x)) / 2) = ∑ x, p x * h x)
    (hq : ∀ h : X m → ℝ, ∑ x, q x * ((h (A m x) + h (B m x)) / 2) = ∑ x, q x * h x)
    (mp : ∑ x, p x = 1) (mq : ∑ x, q x = 1) (R : ℕ → ℝ)
    (hR : ∀ x : X (m + 1), ∑ z ∈ Finset.univ.filter (fun z => β m z = x), q z ≤ R (x.val % M))
    (hper : ∀ x : X (m + 1), (δm M)^[L] (x.val % M) = x.val % M) (x : X (m + 1)) :
    p x ≤ (∑ k ∈ Finset.range L, (1 / 2 : ℝ) ^ (k + 1) * R ((δm M)^[k] (x.val % M)))
            / (1 - (1 / 2 : ℝ) ^ L) := by
  refine class_unroll_bound_L L hL p
    (fun y => ∑ w ∈ Finset.univ.filter (fun w => B (m + 1) w = y), p w)
    (fun y => 2 * y) (fun y => y.val % M) (δm M) R ?_ ?_ hper ?_ x
  · intro y
    have := RamanujanJordan.UnrollRecursion.pred_form_of_stat p (A (m + 1)) (B (m + 1)) hp y
    rw [A_symm] at this
    show p y = p (2 * y) / 2 + (∑ w ∈ Finset.univ.filter (fun w => B (m + 1) w = y), p w) / 2
    linarith
  · intro y
    show (2 * y).val % M = (2 * (y.val % M)) % M
    have e1 : (2 * y : X (m + 1)) = ((2 * y.val : ℕ) : X (m + 1)) := by
      push_cast
      rw [ZMod.natCast_zmod_val]
    rw [e1]
    first
      | rw [ZMod.val_natCast]
      | rw [ZMod.val_nat_cast]
    rw [Nat.mod_mod_of_dvd _ hM]
    first
      | rw [Nat.mul_mod_mod]
      | simp [Nat.mul_mod]
  · intro y
    show (∑ w ∈ Finset.univ.filter (fun w => B (m + 1) w = y), p w) ≤ R (y.val % M)
    rw [pred_mass m p q hp hq mp mq y]
    exact hR y

/-! ### Class data for general `j = i + 1` -/

/-- maximum of `w` over the three lifts `e, e + 3^i, e + 2 * 3^i` of a class `e` mod `3^i` to a class mod `3^(i+1)`. -/
noncomputable def Gn (i : ℕ) (w : ℕ → ℝ) (e : ℕ) : ℝ :=
  max (max (w e) (w (e + 3 ^ i))) (w (e + 2 * 3 ^ i))

/-- the class operator's source term: the predecessor class is `(2c - 1)/3 mod 3^i` when `2c ≡ 1 (mod 3)`. -/
noncomputable def Rw (i : ℕ) (w : ℕ → ℝ) (c : ℕ) : ℝ :=
  if (2 * c) % 3 = 1 then Gn i w (((2 * c - 1) / 3) % 3 ^ i) else 0

def GnN (i : ℕ) (w : ℕ → ℕ) (e : ℕ) : ℕ :=
  max (max (w e) (w (e + 3 ^ i))) (w (e + 2 * 3 ^ i))

def RwN (i : ℕ) (w : ℕ → ℕ) (c : ℕ) : ℕ :=
  if (2 * c) % 3 = 1 then GnN i w (((2 * c - 1) / 3) % 3 ^ i) else 0

theorem Rw_cast (i : ℕ) (w : ℕ → ℕ) (c : ℕ) :
    Rw i (fun c => (w c : ℝ)) c = (RwN i w c : ℝ) := by
  unfold Rw RwN Gn GnN
  split_ifs <;> simp [Nat.cast_max]

theorem w_le_Gn (i : ℕ) (w : ℕ → ℝ) (z : ℕ) :
    w (z % 3 ^ (i + 1)) ≤ Gn i w (z % 3 ^ i) := by
  have hN : 0 < 3 ^ i := by positivity
  have hdvd : 3 ^ i ∣ 3 ^ (i + 1) := pow_dvd_pow 3 (Nat.le_succ i)
  have hMN : 3 ^ (i + 1) = 3 * 3 ^ i := by ring
  have hrlt : z % 3 ^ (i + 1) < 3 * 3 ^ i := by
    have := Nat.mod_lt z (show 0 < 3 ^ (i + 1) by positivity)
    omega
  have he : (z % 3 ^ (i + 1)) % 3 ^ i = z % 3 ^ i := Nat.mod_mod_of_dvd z hdvd
  have hdm := Nat.div_add_mod (z % 3 ^ (i + 1)) (3 ^ i)
  obtain ⟨s, hs⟩ : ∃ s, (z % 3 ^ (i + 1)) / 3 ^ i = s := ⟨_, rfl⟩
  have hs3 : s < 3 := by
    rw [← hs, Nat.div_lt_iff_lt_mul hN]
    omega
  rw [hs, he] at hdm
  unfold Gn
  interval_cases s
  · have : z % 3 ^ (i + 1) = z % 3 ^ i := by omega
    rw [this]
    exact le_trans (le_max_left _ _) (le_max_left _ _)
  · have : z % 3 ^ (i + 1) = z % 3 ^ i + 3 ^ i := by omega
    rw [this]
    exact le_trans (le_max_right _ _) (le_max_left _ _)
  · have : z % 3 ^ (i + 1) = z % 3 ^ i + 2 * 3 ^ i := by omega
    rw [this]
    exact le_max_right _ _

theorem Gn_nonneg (i : ℕ) (w : ℕ → ℝ) (hw0 : ∀ c, c < 3 ^ (i + 1) → 0 ≤ w c) (e : ℕ)
    (he : e < 3 ^ i) : 0 ≤ Gn i w e := by
  have hMN : 3 ^ (i + 1) = 3 * 3 ^ i := by ring
  unfold Gn
  have h0 : 0 ≤ w e := hw0 e (by omega)
  exact le_trans h0 (le_trans (le_max_left _ _) (le_max_left _ _))

theorem Rw_nonneg (i : ℕ) (w : ℕ → ℝ) (hw0 : ∀ c, c < 3 ^ (i + 1) → 0 ≤ w c) (c : ℕ) :
    0 ≤ Rw i w c := by
  unfold Rw
  split_ifs
  · exact Gn_nonneg i w hw0 _ (Nat.mod_lt _ (by positivity))
  · exact le_refl _

/-! ### Predecessor classes and the fibre bound -/

theorem pred_class_gen (N x v : ℕ) (rel : (2 * x) % (3 * N) = (3 * v + 1) % (3 * N)) :
    (2 * (x % (3 * N))) % 3 = 1 ∧ ((2 * (x % (3 * N)) - 1) / 3) % N = v % N := by
  have h1 : 2 * (x % (3 * N)) ≡ 3 * v + 1 [MOD 3 * N] :=
    (Nat.ModEq.mul_left 2 (Nat.mod_modEq x (3 * N))).trans
      (show 2 * x ≡ 3 * v + 1 [MOD 3 * N] from rel)
  have h3 : 2 * (x % (3 * N)) ≡ 3 * v + 1 [MOD 3] := Nat.ModEq.of_dvd ⟨N, rfl⟩ h1
  have hmod3 : (2 * (x % (3 * N))) % 3 = 1 := by
    unfold Nat.ModEq at h3
    omega
  refine ⟨hmod3, ?_⟩
  have hq' : 3 * ((2 * (x % (3 * N)) - 1) / 3) + 1 = 2 * (x % (3 * N)) := by omega
  have h4 : 3 * ((2 * (x % (3 * N)) - 1) / 3) + 1 ≡ 3 * v + 1 [MOD 3 * N] := by
    rw [hq']
    exact h1
  have h5 := Nat.ModEq.add_right_cancel' 1 h4
  have h6 : (2 * (x % (3 * N)) - 1) / 3 ≡ v [MOD N] :=
    Nat.ModEq.mul_left_cancel' (by norm_num) h5
  exact h6

theorem hRj (i m : ℕ) (hm : i + 1 ≤ m) (q : X m → ℝ) (w : ℕ → ℝ) (t : ℝ) (ht : 0 ≤ t)
    (hw0 : ∀ c, c < 3 ^ (i + 1) → 0 ≤ w c)
    (hq : ∀ z : X m, q z ≤ t * Gn i w (z.val % 3 ^ i)) (x : X (m + 1)) :
    ∑ z ∈ Finset.univ.filter (fun z => β m z = x), q z ≤ t * Rw i w (x.val % 3 ^ (i + 1)) := by
  have hM : 3 ^ (i + 1) ∣ 3 ^ (m + 1) := pow_dvd_pow 3 (by omega)
  refine fibre_sum_le q x _ (mul_nonneg ht (Rw_nonneg i w hw0 _)) (fun z hz => ?_)
  have rel := pred_rel m (3 ^ (i + 1)) hM z x hz
  have hMN : 3 ^ (i + 1) = 3 * 3 ^ i := by ring
  rw [hMN] at rel
  obtain ⟨hm3, hv⟩ := pred_class_gen (3 ^ i) x.val z.val rel
  have hb := hq z
  rw [hMN]
  unfold Rw
  rw [if_pos hm3, hv]
  exact hb

theorem hR_units (m : ℕ) (q : X m → ℝ) (hq1 : ∀ z, q z ≤ 1) (x : X (m + 1)) :
    ∑ z ∈ Finset.univ.filter (fun z => β m z = x), q z ≤ R0 (x.val % 3) := by
  refine fibre_sum_le q x _ (by unfold R0; split_ifs <;> norm_num) (fun z hz => ?_)
  have rel := pred_rel m 3 (dvd_pow_self 3 (Nat.succ_ne_zero m)) z x hz
  have hx : x.val % 3 = 2 := by omega
  unfold R0
  rw [if_pos hx]
  exact hq1 z

theorem period_two_pow (i c : ℕ) (hc : c < 3 ^ (i + 1)) :
    (δm (3 ^ (i + 1)))^[2 * 3 ^ i] c = c := by
  rw [δm_iter (3 ^ (i + 1)) (2 * 3 ^ i) c hc]
  have hcop : Nat.Coprime 2 (3 ^ (i + 1)) := by
    apply Nat.Coprime.pow_right
    norm_num
  have h := Nat.ModEq.pow_totient hcop
  have ht : Nat.totient (3 ^ (i + 1)) = 2 * 3 ^ i := by
    rw [Nat.totient_prime_pow_succ Nat.prime_three]
    omega
  rw [ht] at h
  have h2 : 2 ^ (2 * 3 ^ i) * c ≡ 1 * c [MOD 3 ^ (i + 1)] := Nat.ModEq.mul_right c h
  rw [one_mul] at h2
  unfold Nat.ModEq at h2
  rw [h2]
  exact Nat.mod_eq_of_lt hc

theorem one_sub_pos (L : ℕ) (hL : L ≠ 0) : 0 < 1 - (1 / 2 : ℝ) ^ L := by
  have := pow_le_of_le_one (show (0 : ℝ) ≤ 1 / 2 by norm_num) (by norm_num) hL
  linarith

section Engine

variable (pw : ∀ m, X m → ℝ)
  (hπ0 : ∀ m x, 0 ≤ pw m x) (hπ1 : ∀ m, ∑ x, pw m x = 1)
  (hπs : ∀ m (h : X m → ℝ), ∑ x, pw m x * ((h (A m x) + h (B m x)) / 2) = ∑ x, pw m x * h x)

include hπ0 hπ1 hπs

theorem le_one (m : ℕ) (z : X m) : pw m z ≤ 1 := by
  have := Finset.single_le_sum (fun a _ => hπ0 m a) (Finset.mem_univ z)
  linarith [hπ1 m]

theorem support_units (m : ℕ) (x : X (m + 1)) (hx : x.val % 3 = 0) : pw (m + 1) x = 0 := by
  have hper : ∀ y : X (m + 1), (δm 3)^[2] (y.val % 3) = y.val % 3 := by
    intro y
    have hc : y.val % 3 < 3 := Nat.mod_lt _ (by norm_num)
    rw [δm_iter 3 2 _ hc]
    omega
  have h := mass_step_L m 3 2 (one_sub_pos 2 (by norm_num)) (dvd_pow_self 3 (Nat.succ_ne_zero m))
    (pw (m + 1)) (pw m) (hπs (m + 1)) (hπs m) (hπ1 (m + 1)) (hπ1 m) R0
    (fun y => hR_units m (pw m) (le_one pw hπ0 hπ1 hπs m) y) hper x
  rw [hx] at h
  have h2 : pw (m + 1) x ≤ 0 := by
    simpa [Finset.sum_range_succ, R0, δm] using h
  exact le_antisymm h2 (hπ0 _ _)

variable (i : ℕ) (w u : ℕ → ℝ) (ρ C : ℝ)

theorem engine (hρ0 : 0 ≤ ρ) (hC : 0 ≤ C) (hw0 : ∀ c, c < 3 ^ (i + 1) → 0 ≤ w c)
    (hloc : ∀ c, c < 3 ^ (i + 1) → u (δm (3 ^ (i + 1)) c) + Rw i w c ≤ 2 * u c)
    (hrate : ∀ c, c < 3 ^ (i + 1) → u c ≤ ρ * w c)
    (hbase : ∀ c, c < 3 ^ (i + 1) → c % 3 ≠ 0 → 1 ≤ C * w c) :
    ∀ (n : ℕ) (x : X (i + 1 + n)), pw (i + 1 + n) x ≤ C * ρ ^ n * w (x.val % 3 ^ (i + 1)) := by
  have hMpos : 0 < 3 ^ (i + 1) := by positivity
  intro n
  induction n with
  | zero =>
    intro x
    have hwx : 0 ≤ w (x.val % 3 ^ (i + 1)) := hw0 _ (Nat.mod_lt _ hMpos)
    by_cases h3 : x.val % 3 = 0
    · have h0 : pw (i + 1) x = 0 := support_units pw hπ0 hπ1 hπs i x h3
      have h1 : pw (i + 1 + 0) x = 0 := h0
      rw [h1]
      exact mul_nonneg (mul_nonneg hC (pow_nonneg hρ0 0)) hwx
    · have h1 : pw (i + 1 + 0) x ≤ 1 := le_one pw hπ0 hπ1 hπs _ x
      have hc3 : (x.val % 3 ^ (i + 1)) % 3 ≠ 0 := by
        have : (x.val % 3 ^ (i + 1)) % 3 = x.val % 3 :=
          Nat.mod_mod_of_dvd _ (dvd_pow_self 3 (Nat.succ_ne_zero i))
        omega
      have h2 := hbase _ (Nat.mod_lt _ hMpos) hc3
      calc pw (i + 1 + 0) x ≤ 1 := h1
        _ ≤ C * w (x.val % 3 ^ (i + 1)) := h2
        _ = C * ρ ^ 0 * w (x.val % 3 ^ (i + 1)) := by ring
  | succ n ih =>
    intro x
    obtain ⟨t, htdef⟩ : ∃ t, t = C * ρ ^ n := ⟨_, rfl⟩
    have ht : 0 ≤ t := by rw [htdef]; positivity
    have hq : ∀ z : X (i + 1 + n), pw (i + 1 + n) z ≤ t * Gn i w (z.val % 3 ^ i) := by
      intro z
      have h1 := ih z
      rw [← htdef] at h1
      exact h1.trans (mul_le_mul_of_nonneg_left (w_le_Gn i w z.val) ht)
    have hMdvd : 3 ^ (i + 1) ∣ 3 ^ (i + 1 + n + 1) := pow_dvd_pow 3 (by omega)
    have hL : 0 < 1 - (1 / 2 : ℝ) ^ (2 * 3 ^ i) := one_sub_pos _ (by positivity)
    have hmain : pw (i + 1 + n + 1) x
        ≤ (∑ k ∈ Finset.range (2 * 3 ^ i),
            (1 / 2 : ℝ) ^ (k + 1) * (t * Rw i w ((δm (3 ^ (i + 1)))^[k] (x.val % 3 ^ (i + 1)))))
          / (1 - (1 / 2 : ℝ) ^ (2 * 3 ^ i)) :=
      mass_step_L (i + 1 + n) (3 ^ (i + 1)) (2 * 3 ^ i) hL hMdvd
        (pw (i + 1 + n + 1)) (pw (i + 1 + n)) (hπs (i + 1 + n + 1)) (hπs (i + 1 + n))
        (hπ1 (i + 1 + n + 1)) (hπ1 (i + 1 + n)) (fun c => t * Rw i w c)
        (fun y => hRj i (i + 1 + n) (by omega) (pw (i + 1 + n)) w t ht hw0 hq y)
        (fun y => period_two_pow i _ (Nat.mod_lt _ hMpos)) x
    have hsum : ∑ k ∈ Finset.range (2 * 3 ^ i),
          (1 / 2 : ℝ) ^ (k + 1) * (t * Rw i w ((δm (3 ^ (i + 1)))^[k] (x.val % 3 ^ (i + 1))))
        = t * ∑ k ∈ Finset.range (2 * 3 ^ i),
          (1 / 2 : ℝ) ^ (k + 1) * Rw i w ((δm (3 ^ (i + 1)))^[k] (x.val % 3 ^ (i + 1))) := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl (fun k _ => by ring)
    rw [hsum, mul_div_assoc] at hmain
    have hsup := RamanujanJordan.LocalCertificate.supersolution
      (fun c : ℕ => c < 3 ^ (i + 1)) (δm (3 ^ (i + 1))) (Rw i w) u w ρ (2 * 3 ^ i)
      (fun c hc => Nat.mod_lt _ hMpos) (fun c hc => period_two_pow i c hc) hloc hrate hL
      (x.val % 3 ^ (i + 1)) (Nat.mod_lt _ hMpos)
    calc pw (i + 1 + n + 1) x
        ≤ t * ((∑ k ∈ Finset.range (2 * 3 ^ i),
          (1 / 2 : ℝ) ^ (k + 1) * Rw i w ((δm (3 ^ (i + 1)))^[k] (x.val % 3 ^ (i + 1))))
          / (1 - (1 / 2 : ℝ) ^ (2 * 3 ^ i))) := hmain
      _ ≤ t * (ρ * w (x.val % 3 ^ (i + 1))) := mul_le_mul_of_nonneg_left hsup ht
      _ = C * ρ ^ (n + 1) * w (x.val % 3 ^ (i + 1)) := by rw [htdef]; ring

end Engine

/-! ### From the engine to a bound on `M_a` and on `λ` -/

theorem Mmax_bound (i : ℕ) (w u : ℕ → ℝ) (ρ C W : ℝ) (hρ0 : 0 ≤ ρ) (hC : 0 ≤ C)
    (hw0 : ∀ c, c < 3 ^ (i + 1) → 0 ≤ w c)
    (hloc : ∀ c, c < 3 ^ (i + 1) → u (δm (3 ^ (i + 1)) c) + Rw i w c ≤ 2 * u c)
    (hrate : ∀ c, c < 3 ^ (i + 1) → u c ≤ ρ * w c)
    (hbase : ∀ c, c < 3 ^ (i + 1) → c % 3 ≠ 0 → 1 ≤ C * w c)
    (hW : ∀ c, c < 3 ^ (i + 1) → w c ≤ W) (n : ℕ) :
    Mmax (i + 1 + n) ≤ C * W * ρ ^ n := by
  have hMpos : 0 < 3 ^ (i + 1) := by positivity
  refine Mmax_le _ _ (fun x => ?_)
  have h := engine piLaw piLaw_nonneg piLaw_mass (fun m h => piLaw_stat m h) i w u ρ C hρ0 hC hw0 hloc
    hrate hbase n x
  have hx := hW _ (Nat.mod_lt x.val hMpos)
  calc piLaw (i + 1 + n) x ≤ C * ρ ^ n * w (x.val % 3 ^ (i + 1)) := h
    _ ≤ C * ρ ^ n * W := mul_le_mul_of_nonneg_left hx (by positivity)
    _ = C * W * ρ ^ n := by ring

theorem lam_le_of_bound (j : ℕ) (K ρ : ℝ) (hK : 0 < K) (hρ : 0 < ρ)
    (hb : ∀ n, Mmax (j + n) ≤ K * ρ ^ n) (l : ℝ)
    (ht : Filter.Tendsto (fun n : ℕ => Real.log (Mmax n) / n) Filter.atTop (nhds l)) :
    l ≤ Real.log ρ := by
  have hg : Filter.Tendsto
      (fun n : ℕ => (Real.log K - (j : ℝ) * Real.log ρ) / n + Real.log ρ)
      Filter.atTop (nhds (Real.log ρ)) := by
    have := (tendsto_const_div_atTop_nhds_zero_nat
      (Real.log K - (j : ℝ) * Real.log ρ)).add_const (Real.log ρ)
    simpa using this
  refine le_of_tendsto_of_tendsto ht hg ?_
  refine Filter.eventually_atTop.mpr ⟨j + 1, fun n hn => ?_⟩
  show Real.log (Mmax n) / (n : ℝ)
    ≤ (Real.log K - (j : ℝ) * Real.log ρ) / (n : ℝ) + Real.log ρ
  obtain ⟨k, hk⟩ : ∃ k, n = j + k := ⟨n - j, by omega⟩
  have hnr : (n : ℝ) = (j : ℝ) + (k : ℝ) := by rw [hk]; push_cast; ring
  have hn : (0 : ℝ) < (n : ℝ) := by
    have : 0 < n := by omega
    exact_mod_cast this
  have hup := hb k
  have hlog : Real.log (Mmax n) ≤ Real.log K + (k : ℝ) * Real.log ρ := by
    rw [hk]
    calc Real.log (Mmax (j + k)) ≤ Real.log (K * ρ ^ k) :=
          Real.log_le_log (RamanujanJordan.Submultiplicative.Mmax_pos _) hup
      _ = Real.log K + (k : ℝ) * Real.log ρ := by
          rw [Real.log_mul hK.ne' (by positivity), Real.log_pow]
  rw [div_le_iff₀ hn]
  have h5 : ((Real.log K - (j : ℝ) * Real.log ρ) / (n : ℝ) + Real.log ρ) * (n : ℝ)
      = Real.log K + (k : ℝ) * Real.log ρ := by
    have hn0 : (n : ℝ) ≠ 0 := hn.ne'
    field_simp
    rw [hnr]
    ring
  rw [h5]
  exact hlog

theorem rate_limit_of_bound (j : ℕ) (K ρ : ℝ) (hK : 0 < K) (hρ : 0 < ρ)
    (hb : ∀ n, Mmax (j + n) ≤ K * ρ ^ n) :
    ∃ lam : ℝ,
      Filter.Tendsto (fun n : ℕ => (Mmax n) ^ ((1 : ℝ) / n)) Filter.atTop (nhds lam) ∧
        (1 / 2 : ℝ) ≤ lam ∧ lam ≤ ρ := by
  obtain ⟨l, ht, hl, _⟩ := RamanujanJordan.FeketeRate.fekete_rate Mmax
    RamanujanJordan.Submultiplicative.Mmax_pos RamanujanJordan.Submultiplicative.submult
    (fun n _ => lower_bound n)
  have hu := lam_le_of_bound j K ρ hK hρ hb l ht
  refine ⟨Real.exp l, ?_, ?_, ?_⟩
  · have h := (Real.continuous_exp.tendsto l).comp ht
    refine h.congr (fun n => ?_)
    show Real.exp (Real.log (Mmax n) / (n : ℝ)) = (Mmax n) ^ ((1 : ℝ) / n)
    rw [Real.rpow_def_of_pos (RamanujanJordan.Submultiplicative.Mmax_pos n)]
    congr 1
    ring
  · calc (1 / 2 : ℝ) = Real.exp (-Real.log 2) := by
          rw [Real.exp_neg, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
          norm_num
      _ ≤ Real.exp l := Real.exp_le_exp.mpr hl
  · calc Real.exp l ≤ Real.exp (Real.log ρ) := Real.exp_le_exp.mpr hu
      _ = ρ := Real.exp_log hρ

/-- Integer form: a local certificate `(w, u)` with `D * u ≤ Rn * w`, `u (2c) + RwN c ≤ 2 u c`, `w ≥ 1` on units and `w ≤ Wb`
gives `λ ≤ Rn / D`.  The hypotheses are finite arithmetic statements about the vectors. -/
theorem rate_limit_of_nat_certificate (i : ℕ) (wN uN : ℕ → ℕ) (D Rn Wb : ℕ)
    (hD : 0 < D) (hRn : 0 < Rn)
    (hloc : ∀ c, c < 3 ^ (i + 1) → uN ((2 * c) % 3 ^ (i + 1)) + RwN i wN c ≤ 2 * uN c)
    (hrate : ∀ c, c < 3 ^ (i + 1) → D * uN c ≤ Rn * wN c)
    (hpos : ∀ c, c < 3 ^ (i + 1) → c % 3 ≠ 0 → 1 ≤ wN c)
    (hWb : ∀ c, c < 3 ^ (i + 1) → wN c ≤ Wb) :
    ∃ lam : ℝ,
      Filter.Tendsto (fun n : ℕ => (Mmax n) ^ ((1 : ℝ) / n)) Filter.atTop (nhds lam) ∧
        (1 / 2 : ℝ) ≤ lam ∧ lam ≤ (Rn : ℝ) / D := by
  have hMpos : 0 < 3 ^ (i + 1) := by positivity
  have hρ : (0 : ℝ) < (Rn : ℝ) / D := by
    have h1 : (0 : ℝ) < Rn := by exact_mod_cast hRn
    have h2 : (0 : ℝ) < D := by exact_mod_cast hD
    positivity
  have hM1 : 1 < 3 ^ (i + 1) := Nat.one_lt_pow (by omega) (by norm_num)
  have hW1 : 1 ≤ Wb := by
    have := hpos 1 hM1 (by norm_num)
    have := hWb 1 hM1
    omega
  have hWr : (1 : ℝ) ≤ Wb := by exact_mod_cast hW1
  have hmb := Mmax_bound i (fun c => (wN c : ℝ)) (fun c => (uN c : ℝ)) ((Rn : ℝ) / D) 1 (Wb : ℝ)
    hρ.le zero_le_one (fun c _ => Nat.cast_nonneg _)
    (by
      intro c hc
      have h := hloc c hc
      have h' : ((uN ((2 * c) % 3 ^ (i + 1)) : ℕ) : ℝ) + ((RwN i wN c : ℕ) : ℝ) ≤ 2 * (uN c : ℝ) := by
        exact_mod_cast h
      rw [Rw_cast]
      exact h')
    (by
      intro c hc
      have h : (D : ℝ) * (uN c : ℝ) ≤ (Rn : ℝ) * (wN c : ℝ) := by exact_mod_cast hrate c hc
      have hD' : (0 : ℝ) < D := by exact_mod_cast hD
      show (uN c : ℝ) ≤ (Rn : ℝ) / D * (wN c : ℝ)
      rw [div_mul_eq_mul_div, le_div_iff₀ hD']
      linarith)
    (by
      intro c hc h3
      have h := hpos c hc h3
      have h' : (1 : ℝ) ≤ (wN c : ℝ) := by exact_mod_cast h
      linarith)
    (by
      intro c hc
      exact_mod_cast hWb c hc)
  exact rate_limit_of_bound (i + 1) (1 * (Wb : ℝ)) ((Rn : ℝ) / D) (by linarith) hρ
    (fun n => hmb n)

end RamanujanJordan.GeneralCertificate
