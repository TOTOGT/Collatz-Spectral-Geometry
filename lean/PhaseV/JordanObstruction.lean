import Mathlib
/-! UNTESTED DRAFT (Phase V). Over a field, [[l,c],[0,l]] - l*1 is nonzero iff c ≠ 0 (nontrivial Jordan block).
This is separate from the averaged-operator Jordan theorem of the main programme. -/
namespace PhaseV
theorem jordan_block_nontrivial {K : Type*} [Field K] (l c : K) (hc : c ≠ 0) :
    (!![l, c; 0, l] - l • (1 : Matrix (Fin 2) (Fin 2) K)) ≠ 0 := by
  intro h
  have := congrFun (congrFun h 0) 1
  simp [Matrix.one_apply] at this
  exact hc this
theorem jordan_block_scalar {K : Type*} [Field K] (l : K) :
    (!![l, 0; 0, l] - l • (1 : Matrix (Fin 2) (Fin 2) K)) = 0 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.one_apply]
end PhaseV
