# CI receipt: lean-verify run #8 (50413895975), commit b5a6d48

Read by Claude from the run summary page (built-in browser), 2026-12-18. Status Success. Drafts job summary: "No failed targets in the log."
Built on first attempt, compilation only: RamanujanJordan.PrimitiveGaussSum, PrimePowerFibres, FullSum, RamanujanSum, CharacterOrthogonality, plus the earlier PhaseV, Collatz and PermutationObstruction drafts (14 targets).
The new non-gating per-module audit step reported CLEAN for CharacterOrthogonality, PrimePowerFibres, RamanujanSum, PrimitiveGaussSum and FullSum. "CLEAN" there means the check script exited 0: every declared theorem had an axiom report listing only propext, Classical.choice, Quot.sound, and no source violation. The per-declaration axiom lists are in the artifact draft-audit-receipts (sha256 e360b7b25fb8ec15f00c25fc864fd3e30aebc7657df048d1a8bb18fb51bbe9db), which Claude has NOT opened.
Not established: that any statement matches its docstring or the mathematics. PrimePowerFibres proves only elementary identities; RamanujanSum proves only the case q | c and states the other cases as a Prop; PrimitiveGaussSum is two consequences of Mathlib lemmas; FullSum is the complete additive sum.
Run #9 (3ae4233) was cancelled by #10 and carries no information (its audit shows missing reports because the build was cancelled).
