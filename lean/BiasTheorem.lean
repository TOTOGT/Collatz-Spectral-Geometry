/- UNTESTED: no Lean toolchain was available in this session. Nothing here is kernel-verified.
   Mathlib lemma names (div_le_div_of_nonneg_right, lt_div_iff, Finset.sum_fiberwise_of_maps_to,
   the `∑ x ∈ s` syntax) may need adjusting to the installed version; fix against real compiler output.

   WHAT THIS FILE STATES (read before trusting the names):
   It formalises only FINITE ALGEBRAIC steps of the persistent terminal-residue bias theorem:
   pairing identity, bracket >= 12 from the overshoot bounds, the O/E bookkeeping, the rational constants
   8256/3481 and 688/11, the uniform bound > 0.0196, and the projection (data-processing) inequality.
   It does NOT state or prove: the limit law P_s(e), harmonicity of h, the bounds s <= h <= s+15,
   sum_e P_s(e) = 1, the positive-bridge asymptotics, or any Collatz statement. Those enter, where used,
   as explicit hypotheses of the lemmas below. -/
import Mathlib

namespace BiasTheorem

/-- Pairing identity, one term: p q^(2j+1) H1 - q (p q^(2j) H0) = p q q^(2j) (H1 - H0). -/
theorem pair_term (p q H1 H0 : ℝ) (j : ℕ) :
    p * q ^ (2 * j + 1) * H1 - q * (p * q ^ (2 * j) * H0) = p * q * q ^ (2 * j) * (H1 - H0) := by
  ring

/-- Bracket bound, case t >= 1: hypotheses are the overshoot bounds h(t+27) >= t+27 and h(t) <= t+15. -/
theorem bracket_pos (t hHi hLo : ℝ) (hhi : t + 27 ≤ hHi) (hlo : hLo ≤ t + 15) :
    12 ≤ hHi - hLo := by linarith

/-- Bracket bound, case -15 <= t <= 0, where h(t) = 0 (killed) and still h(t+27) >= t+27 >= 12. -/
theorem bracket_nonpos (t hHi : ℝ) (ht : -15 ≤ t) (hhi : t + 27 ≤ hHi) :
    12 ≤ hHi - 0 := by linarith

/-- Bookkeeping: O + E = 1 and X <= O - q E give X/(1+q) <= O - q/(1+q). -/
theorem odd_excess (O E q X : ℝ) (hq : 0 < q) (hsum : O + E = 1) (hX : X ≤ O - q * E) :
    X / (1 + q) ≤ O - q / (1 + q) := by
  have h1 : 0 < 1 + q := by linarith
  have hE : E = 1 - O := by linarith
  have key : O - q / (1 + q) = (O - q * E) / (1 + q) := by
    subst hE
    field_simp
    ring
  rw [key]
  exact div_le_div_of_nonneg_right hX h1.le

theorem const_geometric_odd : (16 / 43 : ℝ) / (1 + 16 / 43) = 16 / 59 := by norm_num

theorem const_coefficient : 12 * (16 / 43 : ℝ) / (1 + 16 / 43) ^ 2 = 8256 / 3481 := by norm_num

/-- p q/(1-q^2) /(1+q) = q/(1+q)^2 with p = 1 - q (used in step 3). -/
theorem coefficient_simplify (q : ℝ) (hq0 : 0 < q) (hq1 : q < 1) :
    (1 - q) * q / (1 - q ^ 2) / (1 + q) = q / (1 + q) ^ 2 := by
  have h1 : (1 + q) ≠ 0 := by linarith
  have h2 : (1 - q) ≠ 0 := by linarith
  have h3 : (1 - q ^ 2) = (1 - q) * (1 + q) := by ring
  rw [h3]
  field_simp

/-- Geometric-mixture ratio: (sum r^m) / (sum (s0+15+43 m) r^m) with r = 16/27,
    sum r^m = 27/11 and sum 43 m r^m = 18576/121 (the two series values are taken as given here). -/
theorem mixture_ratio (s0 : ℝ) (hs : 0 < s0) :
    (27 / 11 : ℝ) / ((s0 + 15) * (27 / 11) + 18576 / 121) = 1 / (s0 + 15 + 688 / 11) := by
  have h : (s0 + 15) * (27 / 11 : ℝ) + 18576 / 121 ≠ 0 := by positivity
  have h' : (s0 + 15 + 688 / 11 : ℝ) ≠ 0 := by positivity
  field_simp
  ring

/-- Uniform lower bound for the 43 classes: 1 <= s0 <= 43 gives 0.0196 < 8256/(3481 (s0+15+688/11)). -/
theorem uniform_lower (s0 : ℝ) (h1 : 1 ≤ s0) (h43 : s0 ≤ 43) :
    (196 / 10000 : ℝ) < 8256 / (3481 * (s0 + 15 + 688 / 11)) := by
  have hpos : 0 < 3481 * (s0 + 15 + 688 / 11 : ℝ) := by nlinarith
  rw [lt_div_iff₀ hpos]
  nlinarith

/-- Projection (data processing) for signed finite measures: merging fibres cannot increase the L1 norm.
    This is the finite inequality behind TV_{3^a} >= TV_3. The identification of the mod-3 reduction
    of the terminal residue is NOT formalised here. -/
theorem tv_projection {α β : Type*} [DecidableEq β] (s : Finset α) (f : α → β) (d : α → ℝ) :
    ∑ y ∈ s.image f, |∑ x ∈ s.filter (fun x => f x = y), d x| ≤ ∑ x ∈ s, |d x| := by
  calc ∑ y ∈ s.image f, |∑ x ∈ s.filter (fun x => f x = y), d x|
      ≤ ∑ y ∈ s.image f, ∑ x ∈ s.filter (fun x => f x = y), |d x| :=
        Finset.sum_le_sum (fun y _ => Finset.abs_sum_le_sum_abs _ _)
    _ = ∑ x ∈ s, |d x| :=
        Finset.sum_fiberwise_of_maps_to (fun x hx => Finset.mem_image_of_mem f hx) _

end BiasTheorem
