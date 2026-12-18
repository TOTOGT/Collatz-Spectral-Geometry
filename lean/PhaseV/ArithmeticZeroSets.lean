import Mathlib
/-! UNTESTED DRAFT (Phase V). Definitions only plus one monotonicity lemma. No density, connectivity or independence theorem is claimed. -/
namespace PhaseV
def zeroSet {α : Type*} (C : α → ℤ) (q : ℤ) (s : Finset α) : Finset α := s.filter (fun w => q ∣ C w)
theorem zeroSet_mono {α : Type*} (C : α → ℤ) (q q' : ℤ) (s : Finset α) (h : q ∣ q') :
    zeroSet C q' s ⊆ zeroSet C q s := by
  intro w hw
  simp only [zeroSet, Finset.mem_filter] at hw ⊢
  exact ⟨hw.1, dvd_trans h hw.2⟩
end PhaseV
