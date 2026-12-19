import Mathlib
/-! UNTESTED DRAFT (module 7a), written blind. The pure-algebra core of the no-return argument, with characters represented as functions N -> C extended by whatever on multiples of 3 (only values on integers coprime to 3 are used).
`PerU m g`: g is periodic mod 3^m on integers coprime to 3.
`no_cancel`: if g_i (i in S) have pairwise distinct EXACT period exponents e_i >= 1 (PerU e_i holds, PerU (e_i - 1) fails) and their pointwise product is 1 on integers coprime to 3, then S is empty.
Hand proof: take i0 maximizing e. For i /= i0 the exponents are < e_{i0}, so each g_i is periodic mod 3^(e_{i0}-1); hence so is the product P of the others; on units g_{i0} = P^{-1}, so g_{i0} is periodic mod 3^(e_{i0}-1), contradicting exactness.
What this does NOT yet do: connect e_i to Mathlib's DirichletCharacter.conductor (needs: conductor = 3^e implies PerU e and not PerU (e-1); the second half is the hard direction via factorsThrough_iff_ker_unitsMap), nor build the node-graph path. Those are the next obligations. -/
namespace RamanujanJordan
def PerU (m : ℕ) (g : ℕ → ℂ) : Prop :=
  ∀ r s : ℕ, ¬ 3 ∣ r → ¬ 3 ∣ s → r ≡ s [MOD 3 ^ m] → g s = g r
theorem PerU.mono {m m' : ℕ} (h : m ≤ m') {g : ℕ → ℂ} (hg : PerU m g) : PerU m' g :=
  fun r s hr hs hrs => hg r s hr hs (Nat.ModEq.of_dvd (pow_dvd_pow 3 h) hrs)
theorem perU_prod {ι : Type*} (g : ι → ℕ → ℂ) (m : ℕ) :
    ∀ T : Finset ι, (∀ i ∈ T, PerU m (g i)) → PerU m (fun r => ∏ i ∈ T, g i r) := by
  classical
  intro T
  induction T using Finset.induction_on with
  | empty => intro _ r s _ _ _; simp
  | insert a T ha ih =>
    intro hT r s hr hs hrs
    have h1 : g a s = g a r := hT a (Finset.mem_insert_self a T) r s hr hs hrs
    have h2 : ∏ i ∈ T, g i s = ∏ i ∈ T, g i r :=
      ih (fun i hi => hT i (Finset.mem_insert_of_mem hi)) r s hr hs hrs
    show ∏ i ∈ insert a T, g i s = ∏ i ∈ insert a T, g i r
    rw [Finset.prod_insert ha, Finset.prod_insert ha, h1, h2]
theorem no_cancel {ι : Type*} [DecidableEq ι] (S : Finset ι) (g : ι → ℕ → ℂ) (e : ι → ℕ)
    (hper : ∀ i ∈ S, PerU (e i) (g i))
    (hexact : ∀ i ∈ S, 1 ≤ e i ∧ ¬ PerU (e i - 1) (g i))
    (hinj : Set.InjOn e (S : Set ι))
    (hprod : ∀ r : ℕ, ¬ 3 ∣ r → ∏ i ∈ S, g i r = 1) : S = ∅ := by
  by_contra hne
  obtain ⟨i0, hi0, hmax⟩ := Finset.exists_max_image S e (Finset.nonempty_iff_ne_empty.mpr hne)
  have hlt : ∀ i ∈ S.erase i0, e i ≤ e i0 - 1 := by
    intro i hi
    have hiS := Finset.mem_of_mem_erase hi
    have hne' : i ≠ i0 := Finset.ne_of_mem_erase hi
    have hle := hmax i hiS
    have hneq : e i ≠ e i0 := fun h => hne' (hinj hiS hi0 h)
    omega
  have hP : PerU (e i0 - 1) (fun r => ∏ i ∈ S.erase i0, g i r) :=
    perU_prod g (e i0 - 1) (S.erase i0) (fun i hi => PerU.mono (hlt i hi) (hper i (Finset.mem_of_mem_erase hi)))
  apply (hexact i0 hi0).2
  intro r s hr hs hrs
  have hr' := hprod r hr
  have hs' := hprod s hs
  rw [← Finset.mul_prod_erase S (fun i => g i r) hi0] at hr'
  rw [← Finset.mul_prod_erase S (fun i => g i s) hi0] at hs'
  have h1 : g i0 r = (∏ i ∈ S.erase i0, g i r)⁻¹ := eq_inv_of_mul_eq_one_left hr'
  have h2 : g i0 s = (∏ i ∈ S.erase i0, g i s)⁻¹ := eq_inv_of_mul_eq_one_left hs'
  have h3 : ∏ i ∈ S.erase i0, g i s = ∏ i ∈ S.erase i0, g i r := hP r s hr hs hrs
  rw [h1, h2, h3]
end RamanujanJordan
