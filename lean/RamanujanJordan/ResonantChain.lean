import Mathlib
/-! UNTESTED DRAFT (module 6). Weighted lowering chain on the free vector space with basis e_j (j : ℕ, as `ℕ →₀ ℂ`):
  N e_j = w_j e_{j-1} if l0 < j <= m, and N e_j = 0 otherwise  (all active weights w_j nonzero).
Proved here (blind, uncompiled): the basis action, the iterated action N^k e_j = (prod_{i<k} w_{j-i}) e_{j-k} when l0 + k <= j <= m (k >= 1) and 0 otherwise, nilpotency N^r = 0 with r = max 1 (m+1-l0),
and non-vanishing N^(m-l0) != 0 when l0 < m. Together they say the nilpotency index is exactly r.
Also (GPT's simpler route, corrected, blind): the normalised basis f_j with N f_j = f_{j-1} for l0 < j <= m (`chainOp_normBasis_succ`), N f_{l0} = 0 (`chainOp_normBasis_base`) and N f_j = 0 for j > m (`chainOp_normBasis_of_gt`); linear independence of the f_j is clear (nonzero multiples of distinct basis vectors) but not formalised, so the full Jordan-form statement is still open in Lean. The ambient space `ℕ →₀ ℂ` is infinite-dimensional; the Jordan partition is asserted on the finite span of e_{l0..a}, which needs an explicit invariant subspace or finite-indexed basis (Mathlib `Module.Basis.unitsSMul` is the planned tool). Not done.
NOT proved: the rank sequence and the Jordan type (stated only as Props, STATEMENT_ONLY). Hand derivation: rank N^k = number of j with l0+k <= j <= m, i.e. max(0, r-k) for k >= 1, since the images e_{j-k} are distinct basis vectors;
on the span of e_{l0..a} (dimension d = a-l0+1) the partition is one block of size r and d-r singletons. A formally verified abstract chain does not by itself prove the Collatz operator theorem:
the identification of the operator D on the Riesz-projector range with this chain (chapter steps 15-17) remains hand-proved and is the content of module 7. -/
namespace RamanujanJordan
noncomputable def chainOp (l0 m : ℕ) (w : ℕ → ℂ) : (ℕ →₀ ℂ) →ₗ[ℂ] (ℕ →₀ ℂ) :=
  Finsupp.linearCombination ℂ
    (fun j => if l0 < j ∧ j ≤ m then w j • Finsupp.single (j - 1) (1 : ℂ) else 0)
theorem chainOp_apply (l0 m : ℕ) (w : ℕ → ℂ) (j : ℕ) :
    chainOp l0 m w (Finsupp.single j 1)
      = if l0 < j ∧ j ≤ m then w j • Finsupp.single (j - 1) (1 : ℂ) else 0 := by
  simp [chainOp, Finsupp.linearCombination_single]
theorem chainOp_pow_single (l0 m : ℕ) (w : ℕ → ℂ) (j : ℕ) :
    ∀ k : ℕ, 1 ≤ k → ((chainOp l0 m w) ^ k) (Finsupp.single j 1)
      = if l0 + k ≤ j ∧ j ≤ m then
          (∏ i ∈ Finset.range k, w (j - i)) • Finsupp.single (j - k) (1 : ℂ) else 0 := by
  intro k hk
  induction k, hk using Nat.le_induction with
  | base =>
    rw [pow_one, chainOp_apply]
    simp only [Finset.prod_range_one, Nat.sub_zero]
    split_ifs <;> first | rfl | (exfalso; omega)
  | succ k hk ih =>
    rw [pow_succ', Module.End.mul_apply, ih]
    by_cases hc : l0 + k ≤ j ∧ j ≤ m
    · rw [if_pos hc, map_smul, chainOp_apply]
      by_cases hc2 : l0 + (k + 1) ≤ j ∧ j ≤ m
      · have h3 : l0 < j - k ∧ j - k ≤ m := by omega
        rw [if_pos hc2, if_pos h3, Finset.prod_range_succ, mul_comm, ← smul_smul]
        have e : j - k - 1 = j - (k + 1) := by omega
        rw [e]
        exact smul_comm _ _ _
      · have h3 : ¬ (l0 < j - k ∧ j - k ≤ m) := by omega
        rw [if_neg hc2, if_neg h3, smul_zero]
    · rw [if_neg hc, map_zero, if_neg (by omega)]
theorem chainOp_nilpotent (l0 m : ℕ) (w : ℕ → ℂ) :
    (chainOp l0 m w) ^ (max 1 (m + 1 - l0)) = 0 := by
  apply LinearMap.ext
  intro f
  refine Finsupp.induction_linear f ?_ ?_ ?_
  · simp
  · intro f g hf hg
    simp only [map_add, hf, hg]
  · intro a b
    have e : Finsupp.single a b = b • Finsupp.single a (1 : ℂ) := by simp
    rw [e, map_smul, chainOp_pow_single l0 m w a _ (by omega), if_neg (by omega)]
    simp
theorem chainOp_pow_pred_ne_zero {l0 m : ℕ} {w : ℕ → ℂ} (hlm : l0 < m)
    (hw : ∀ j, l0 < j → j ≤ m → w j ≠ 0) :
    (chainOp l0 m w) ^ (m - l0) ≠ 0 := by
  intro h
  have h1 := chainOp_pow_single l0 m w m (m - l0) (by omega)
  rw [h, if_pos (by omega)] at h1
  have hp : (∏ i ∈ Finset.range (m - l0), w (m - i)) ≠ 0 := by
    rw [Finset.prod_ne_zero_iff]
    intro i hi
    rw [Finset.mem_range] at hi
    exact hw _ (by omega) (by omega)
  have hs : (Finsupp.single (m - (m - l0)) (1 : ℂ)) ≠ 0 := Finsupp.single_ne_zero.mpr one_ne_zero
  exact smul_ne_zero hp hs (by simpa using h1.symm)
/-- Normalised basis (CORRECTED 2026-12-18 after GPT's review of CI #13): f_j = (prod over i in (l0, j] of w_i)^{-1} * e_j for j <= m, and f_j = e_j for j > m.
The first version took the product for every j; weights are only assumed nonzero up to m, so f_j could be 0 for j > m (e.g. l0=1, m=2, w_3=0) and independence would fail.
For j <= l0 the product over (l0, j] is empty, so f_j = e_j there too. -/
noncomputable def normBasis (l0 m : ℕ) (w : ℕ → ℂ) (j : ℕ) : ℕ →₀ ℂ :=
  if j ≤ m then (∏ i ∈ Finset.Ioc l0 j, w i)⁻¹ • Finsupp.single j (1 : ℂ) else Finsupp.single j (1 : ℂ)
theorem chainOp_normBasis_succ {l0 m : ℕ} {w : ℕ → ℂ} (hw : ∀ j, l0 < j → j ≤ m → w j ≠ 0)
    (j' : ℕ) (h1 : l0 ≤ j') (h2 : j' + 1 ≤ m) :
    chainOp l0 m w (normBasis l0 m w (j' + 1)) = normBasis l0 m w j' := by
  have hwj : w (j' + 1) ≠ 0 := hw _ (by omega) h2
  have key : ((∏ i ∈ Finset.Ioc l0 j', w i) * w (j' + 1))⁻¹ * w (j' + 1)
      = (∏ i ∈ Finset.Ioc l0 j', w i)⁻¹ := by
    rw [mul_inv, mul_assoc, inv_mul_cancel₀ hwj, mul_one]
  unfold normBasis
  rw [if_pos h2, if_pos (by omega : j' ≤ m), map_smul, chainOp_apply, if_pos ⟨by omega, h2⟩,
    Finset.prod_Ioc_succ_top h1, smul_smul, key]
  try simp
theorem chainOp_normBasis_base (l0 m : ℕ) (w : ℕ → ℂ) :
    chainOp l0 m w (normBasis l0 m w l0) = 0 := by
  unfold normBasis
  split_ifs with h
  · rw [map_smul, chainOp_apply, if_neg (by omega), smul_zero]
  · rw [chainOp_apply, if_neg (by omega)]
theorem chainOp_normBasis_of_gt (l0 m : ℕ) (w : ℕ → ℂ) (j : ℕ) (hj : m < j) :
    chainOp l0 m w (normBasis l0 m w j) = 0 := by
  unfold normBasis
  rw [if_neg (by omega), chainOp_apply, if_neg (by omega)]
/-- Statement only, not proved: for k >= 1 the rank of N^k is max(0, m+1-l0-k) (natural subtraction). -/
def ChainRankStatement : Prop :=
  ∀ (l0 m : ℕ) (w : ℕ → ℂ), (∀ j, l0 < j → j ≤ m → w j ≠ 0) → ∀ k : ℕ, 1 ≤ k →
    Module.finrank ℂ (LinearMap.range ((chainOp l0 m w) ^ k)) = m + 1 - l0 - k
end RamanujanJordan
