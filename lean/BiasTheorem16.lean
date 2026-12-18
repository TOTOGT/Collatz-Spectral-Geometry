/- UNTESTED: no Lean toolchain in this session; nothing here is kernel-verified. Lemma names/tactics may need
   adjustment against a real compiler (decide recursion depth, push_cast shapes, lt_div_iff).
   Preserves BiasTheorem.lean (the 1.96% bracket-12 theorem) unchanged; this file adds the dependent bracket-16 result.

   WHAT IT STATES:
   (1) Hn: exact natural-number recursion, Hn n s = 43^n * h_n(s) for the monotone lower iterates h_0(s)=max(s,0),
       h_{n+1}(s)=(16 h_n(s+27)+27 h_n(s-16))/43 (s>0), 0 for s<=0. No floating point, no extra axioms (no native_decide).
   (2) cert10: 16*43^10 < Hn 10 j for the sixteen boundary values j=12..27 (finite computation, `decide`).
   (3) lower_iterate_le: IF h is a function with h=0 on s<=0, harmonic on s>0 and h(s)>=s (hypotheses), THEN Hn n s/43^n <= h s.
   (4) algebraic constants for bracket 16: 16q/(1+q)^2 = 11008/3481 and 0.0262 < 11008/(3481(s0+15+688/11)) for 1<=s0<=43.
   WHAT IT DOES NOT STATE: the bounded-martingale (stopping) argument that D(t)=h(t+27)-h(t) >= min_{12<=j<=27} h(j),
   the limit law, the existence/uniqueness of h, or anything about Collatz. -/
import Mathlib

namespace BiasTheorem16

def Hn : ℕ → ℤ → ℕ
  | 0, s => if s ≤ 0 then 0 else s.toNat
  | n + 1, s => if s ≤ 0 then 0 else 16 * Hn n (s + 27) + 27 * Hn n (s - 16)

set_option maxRecDepth 100000 in
theorem cert10 : ∀ j ∈ (List.range 16).map (fun i => (12 : ℤ) + i), 16 * 43 ^ 10 < Hn 10 j := by
  decide

theorem lower_iterate_le (h : ℤ → ℝ)
    (hz : ∀ s, s ≤ 0 → h s = 0)
    (hharm : ∀ s, 0 < s → 43 * h s = 16 * h (s + 27) + 27 * h (s - 16))
    (hlow : ∀ s : ℤ, 0 < s → (s : ℝ) ≤ h s) :
    ∀ n s, (Hn n s : ℝ) / 43 ^ n ≤ h s := by
  intro n
  induction n with
  | zero =>
      intro s
      by_cases hs : s ≤ 0
      · simp [Hn, hs, hz s hs]
      · have hs' : 0 < s := not_le.mp hs
        have : ((s.toNat : ℕ) : ℝ) = (s : ℝ) := by
          have := Int.toNat_of_nonneg hs'.le
          exact_mod_cast this
        simp [Hn, hs, this]
        exact hlow s hs'
  | succ n ih =>
      intro s
      by_cases hs : s ≤ 0
      · simp [Hn, hs, hz s hs]
      · have hs' : 0 < s := not_le.mp hs
        have h1 := ih (s + 27)
        have h2 := ih (s - 16)
        have key : (Hn (n + 1) s : ℝ) / 43 ^ (n + 1)
            = (16 * ((Hn n (s + 27) : ℝ) / 43 ^ n) + 27 * ((Hn n (s - 16) : ℝ) / 43 ^ n)) / 43 := by
          simp only [Hn, hs, if_false]
          push_cast
          first
            | ring
            | (field_simp; ring_nf)
            | field_simp
        rw [key]
        have := hharm s hs'
        linarith

theorem const_coefficient16 : 16 * (16 / 43 : ℝ) / (1 + 16 / 43) ^ 2 = 11008 / 3481 := by norm_num

theorem uniform_lower16 (s0 : ℝ) (h1 : 1 ≤ s0) (h43 : s0 ≤ 43) :
    (262 / 10000 : ℝ) < 11008 / (3481 * (s0 + 15 + 688 / 11)) := by
  have hpos : 0 < 3481 * (s0 + 15 + 688 / 11 : ℝ) := by nlinarith
  rw [lt_div_iff₀ hpos]
  nlinarith

end BiasTheorem16
