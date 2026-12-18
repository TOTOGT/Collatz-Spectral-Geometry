import Mathlib
/-! UNTESTED DRAFT (Phase V). Not compiled by any run. Not part of the verified gate.
Homogeneous matrices of shortcut parity words for x even -> x/2, x odd -> (3x+b)/2.
Target statement: the word matrix is [[3^k, C],[0, 2^n]] with C_{w1} = 3 C_w + b 2^n, C_{w0} = C_w. -/
namespace PhaseV
abbrev Word := List Bool
def letterMat (b : ℤ) (a : Bool) : Matrix (Fin 2) (Fin 2) ℤ :=
  if a then !![3, b; 0, 2] else !![1, 0; 0, 2]
/-- state (C, n, k) after reading a word -/
def step (b : ℤ) (s : ℤ × ℕ × ℕ) (a : Bool) : ℤ × ℕ × ℕ :=
  if a then (3 * s.1 + b * 2 ^ s.2.1, s.2.1 + 1, s.2.2 + 1) else (s.1, s.2.1 + 1, s.2.2)
def stat (b : ℤ) (w : Word) : ℤ × ℕ × ℕ := w.foldl (step b) (0, 0, 0)
def wordMat (b : ℤ) (w : Word) : Matrix (Fin 2) (Fin 2) ℤ := w.foldl (fun M a => letterMat b a * M) 1
theorem wordMat_gen (b : ℤ) (w : Word) :
    ∀ (s : ℤ × ℕ × ℕ) (M : Matrix (Fin 2) (Fin 2) ℤ), M = !![(3:ℤ) ^ s.2.2, s.1; 0, (2:ℤ) ^ s.2.1] →
      w.foldl (fun M a => letterMat b a * M) M
        = !![(3:ℤ) ^ (w.foldl (step b) s).2.2, (w.foldl (step b) s).1; 0, (2:ℤ) ^ (w.foldl (step b) s).2.1] := by
  induction w with
  | nil => intro s M h; simpa using h
  | cons a w ih =>
    intro s M h
    simp only [List.foldl_cons]
    apply ih
    subst h
    cases a <;> (ext i j; fin_cases i <;> fin_cases j <;>
      simp [letterMat, step, Matrix.mul_apply, Fin.sum_univ_two, pow_succ] <;> ring)
theorem wordMat_eq (b : ℤ) (w : Word) :
    wordMat b w = !![(3:ℤ) ^ (stat b w).2.2, (stat b w).1; 0, (2:ℤ) ^ (stat b w).2.1] := by
  apply wordMat_gen
  ext i j; fin_cases i <;> fin_cases j <;> simp
end PhaseV
