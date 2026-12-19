import Mathlib

/-!
# Class-level induction: supersolution bounds the levels (blind draft, never compiled)

Abstract form of the paper induction of Phase VIII-C.  Levels `a : ℕ` carry types `X a` with maps
`cls a : X a → C` to a fixed finite class set `C`, and weights `π a : X a → ℝ`.  `F` is an abstract operator on
class functions that is monotone and positively homogeneous.  Hypotheses:

* `hw`: `w` is a supersolution, `F w ≤ ρ w`;
* `hbase`: the base level is bounded, `π j ≤ c · w ∘ cls`;
* `hstep`: the recursion step: whenever `π a ≤ v ∘ cls`, then `π (a+1) ≤ (F v) ∘ cls`.

Conclusion: `π (j+n) ≤ c ρ^n · w ∘ cls` for every `n`.

NOT formalized: that the Collatz stationary laws satisfy `hstep` for the class-level operator `F_j`
(that is the unrolled recursion plus marginal consistency plus the max over lifts), that `F_j` is monotone and
homogeneous (easy, not done), or the weights themselves.
-/

namespace RamanujanJordan.ClassInduction

theorem class_induction {X : ℕ → Type*} {C : Type*} (cls : ∀ a, X a → C) (π : ∀ a, X a → ℝ)
    (F : (C → ℝ) → (C → ℝ)) (w : C → ℝ) (ρ c : ℝ) (j : ℕ)
    (hρ : 0 ≤ ρ) (hc : 0 ≤ c)
    (Fhom : ∀ (t : ℝ) (u : C → ℝ), 0 ≤ t → ∀ x, F (fun y => t * u y) x = t * F u x)
    (hw : ∀ x, F w x ≤ ρ * w x)
    (hbase : ∀ x, π j x ≤ c * w (cls j x))
    (hstep : ∀ a, j ≤ a → ∀ v : C → ℝ, (∀ x, π a x ≤ v (cls a x)) →
        ∀ x, π (a + 1) x ≤ F v (cls (a + 1) x)) :
    ∀ (n : ℕ) (x : X (j + n)), π (j + n) x ≤ c * ρ ^ n * w (cls (j + n) x) := by
  intro n
  induction n with
  | zero =>
    intro x
    simpa using hbase x
  | succ n ih =>
    intro x
    have ht : 0 ≤ c * ρ ^ n := mul_nonneg hc (pow_nonneg hρ n)
    have h1 := hstep (j + n) (Nat.le_add_right j n) (fun y => (c * ρ ^ n) * w y) (fun x => by
      have := ih x
      linarith) x
    have h2 := Fhom (c * ρ ^ n) w ht (cls (j + n + 1) x)
    have h3 := hw (cls (j + n + 1) x)
    have h4 := mul_le_mul_of_nonneg_left h3 ht
    show π (j + n + 1) x ≤ c * ρ ^ (n + 1) * w (cls (j + n + 1) x)
    calc π (j + n + 1) x ≤ F (fun y => (c * ρ ^ n) * w y) (cls (j + n + 1) x) := h1
      _ = (c * ρ ^ n) * F w (cls (j + n + 1) x) := h2
      _ ≤ (c * ρ ^ n) * (ρ * w (cls (j + n + 1) x)) := h4
      _ = c * ρ ^ (n + 1) * w (cls (j + n + 1) x) := by ring

end RamanujanJordan.ClassInduction
