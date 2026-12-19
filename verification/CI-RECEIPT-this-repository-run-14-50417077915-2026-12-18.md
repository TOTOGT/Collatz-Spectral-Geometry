# CI receipt: lean-verify run #14 (50417077915), commit 9402260

Read by Claude from the run summary page (built-in browser), 2026-12-18. Workflow Success (drafts job allowed to fail). Verified job succeeded.
Drafts built: FullSum, GaussInversion, GaussNorm (warning), PrimitiveGaussSum, PrimePowerFibres, RamanujanSum, CharacterOrthogonality, RamanujanSumPrimePower, ConductorSelection, and the earlier PhaseV/Collatz/PermutationObstruction drafts.
FAILED: RamanujanJordan.ResonantChain, `ResonantChain.lean:33:6: unsolved goals` (the iterated-action step; the repair `exact smul_comm _ _ _` is applied locally, untested).
Non-gating per-module audit (script exit 0; counts as printed): CharacterOrthogonality 2; PrimePowerFibres 3; RamanujanSum 1 (+1 statement-only); PrimitiveGaussSum 2 (+1 statement-only); FullSum 2; GaussNorm 1; GaussInversion 2; RamanujanSumPrimePower 3; ConductorSelection 1 (+1 statement-only: ConductorSelectionStatement, NOT proved). ResonantChain not reported.
These are the gate's counts (only propext, Classical.choice, Quot.sound permitted). Per-declaration lists are in artifact draft-audit-receipts (sha256 52089361c6b60d6816b8737d18bdf9b0d344253fdde9f6e95b18aa28ff72ee5a), not opened by Claude. Statement correspondence is not reviewed.
What compiled, in words: ramanujanSum_pow_succ (Ramanujan sum at 3^(i+1) equals 3^(i+1)[3^(i+1)|c] - 3^i[3^i|c]), the complete sum over Z/q, the phase lemma at q=3, the Gauss-sum norm in two forms. The selection rule itself is NOT proved.
