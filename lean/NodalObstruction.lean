/- NodalObstruction.lean  DRAFT, UNTESTED (written before any compiler run).
   Finite obstruction to the survival-bias field being a single Laplacian eigenfunction on the symmetrised residue graph of Z/m
   with directed edges x -> h*x and x -> h*(3x+1), where h is the inverse of 2 (h*2 = 1). W counts edge multiplicities symmetrised by 1/2.
   WHAT IS PROVED IF THIS COMPILES: a purely algebraic statement, for ANY field u with u 0 = 0:  (L u)(0) = -(1/2) u(h), hence an eigenfunction
   with u 0 = 0 must vanish at h.
   WHAT IS NOT PROVED HERE: that the actual survival-bias field has u 0 = 0 (true because terminal residues are units, argued in the note) or that
   u(h) != 0 (an exact rational computation, nodal_obstruction_audit.py, for L = 200, 460 and a = 1..4). Those two facts are data about u, not
   theorems of this file. The obstruction is the conjunction of this file with that audit. -/
import Mathlib

open Finset

namespace NodalObstruction

variable {m : ℕ} [NeZero m]

/-- Symmetrised multiplicity weight of the residue graph with directed edges x -> h*x and x -> h*(3x+1). -/
noncomputable def W (h : ZMod m) (x y : ZMod m) : ℝ :=
  (1 / 2) * ((if h * x = y then 1 else 0) + (if h * (3 * x + 1) = y then 1 else 0)
    + (if h * y = x then 1 else 0) + (if h * (3 * y + 1) = x then 1 else 0))

/-- Combinatorial Laplacian L u (x) = sum_y W x y (u x - u y), i.e. D u - W u. -/
noncomputable def lap (h : ZMod m) (u : ZMod m → ℝ) (x : ZMod m) : ℝ :=
  ∑ y, W h x y * (u x - u y)

/-- (L u)(0) = -(1/2) u(h) whenever u 0 = 0, h is an inverse of 2, and 3y+1 never vanishes (true in Z/3^a for a >= 1). -/
theorem lap_zero (h : ZMod m) (h2 : 2 * h = 1) (hno : ∀ y : ZMod m, 3 * y + 1 ≠ 0)
    (u : ZMod m → ℝ) (hu : u 0 = 0) : lap h u 0 = -(1 / 2) * u h := by
  have hrec : ∀ z : ZMod m, z = 2 * (h * z) := by
    intro z
    calc z = 1 * z := (one_mul z).symm
      _ = (2 * h) * z := by rw [h2]
      _ = 2 * (h * z) := mul_assoc 2 h z
  have hpt : ∀ y : ZMod m, W h 0 y * (u 0 - u y) = if y = h then -(1 / 2) * u h else 0 := by
    intro y
    by_cases hy0 : y = 0
    · subst hy0
      simp [hu]
      all_goals (intro e; rw [← e]; exact hu)
    · have a : ¬ (h * 0 = y) := by
        rw [mul_zero]
        exact fun e => hy0 e.symm
      have c : ¬ (h * y = 0) := by
        intro e
        have := hrec y
        rw [e, mul_zero] at this
        exact hy0 this
      have d : ¬ (h * (3 * y + 1) = 0) := by
        intro e
        have := hrec (3 * y + 1)
        rw [e, mul_zero] at this
        exact hno y this
      by_cases hyh : y = h
      · subst hyh
        simp [W, a, c, d, hu]
        all_goals exact Or.inl (Ne.symm hy0)
      · have hne : ¬ (h = y) := fun e => hyh e.symm
        simp [W, a, c, d, hne, hyh]
        all_goals (intro e; exact absurd e.symm hy0)
  unfold lap
  rw [Finset.sum_congr rfl (fun y _ => hpt y)]
  simp

/-- Single-eigenfunction obstruction: if L u = lam u and u 0 = 0 then u h = 0. -/
theorem not_eigen (h : ZMod m) (h2 : 2 * h = 1) (hno : ∀ y : ZMod m, 3 * y + 1 ≠ 0)
    (lam : ℝ) (u : ZMod m → ℝ) (hu : u 0 = 0) (heig : ∀ x, lap h u x = lam * u x) : u h = 0 := by
  have := heig 0
  rw [lap_zero h h2 hno u hu, hu, mul_zero] at this
  linarith

/-- Contrapositive form used with the data: u 0 = 0 and u h != 0 rules out every eigenvalue lam. -/
theorem no_eigenvalue (h : ZMod m) (h2 : 2 * h = 1) (hno : ∀ y : ZMod m, 3 * y + 1 ≠ 0)
    (u : ZMod m → ℝ) (hu : u 0 = 0) (hnz : u h ≠ 0) : ¬ ∃ lam : ℝ, ∀ x, lap h u x = lam * u x := by
  rintro ⟨lam, heig⟩
  exact hnz (not_eigen h h2 hno lam u hu heig)

/-- Instances for the tested moduli 3, 9, 27, 81 (a = 1..4): the hypotheses on h and on 3y+1 by `decide`. -/
theorem hyp_3 : (2 : ZMod 3) * 2 = 1 ∧ ∀ y : ZMod 3, 3 * y + 1 ≠ 0 := ⟨by decide, by decide⟩
theorem hyp_9 : (2 : ZMod 9) * 5 = 1 ∧ ∀ y : ZMod 9, 3 * y + 1 ≠ 0 := ⟨by decide, by decide⟩
theorem hyp_27 : (2 : ZMod 27) * 14 = 1 ∧ ∀ y : ZMod 27, 3 * y + 1 ≠ 0 := ⟨by decide, by decide⟩
theorem hyp_81 : (2 : ZMod 81) * 41 = 1 ∧ ∀ y : ZMod 81, 3 * y + 1 ≠ 0 := ⟨by decide, by decide⟩

end NodalObstruction
