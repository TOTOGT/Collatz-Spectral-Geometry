import Mathlib
import RamanujanJordan.ConductorMagnitude
/-! UNTESTED DRAFT. Instantiates the two statement-only Props of ConductorSelection with the compiled theorems of ConductorMagnitude (run 22). The Props themselves remain `def ... : Prop` in ConductorSelection; these theorems say they hold. -/
namespace RamanujanJordan
theorem conductorSelectionStatement_holds : ConductorSelectionStatement :=
  fun j θ f n _ hf hfj hc => conductor_selection_iff j f hf hfj θ hc n
theorem conductorMagnitudeStatement_holds : ConductorMagnitudeStatement :=
  fun j θ f n _ hf hfj hc =>
    ⟨fun h => gaussTwisted_normSq j f hf hfj θ hc n h, (gaussTwisted_magnitude j f hf hfj θ hc n).2⟩
end RamanujanJordan
