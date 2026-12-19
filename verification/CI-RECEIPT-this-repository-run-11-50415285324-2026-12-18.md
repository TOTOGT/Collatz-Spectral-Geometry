# CI receipt: lean-verify run #11 (50415285324), commit 6b463d7

Read by Claude from the run summary page (built-in browser), 2026-12-18. Workflow status Success (drafts job is allowed to fail; it did fail on one module).
Verified job succeeded (1m 53s). Drafts: FAILED target RamanujanJordan.GaussNorm (`GaussNorm.lean:32:43: unsolved goals`, the final calc step); built: FullSum, PrimitiveGaussSum, GaussInversion (5.4 s), PrimePowerFibres, RamanujanSum, CharacterOrthogonality and the earlier drafts.
Non-gating per-module audit (script exit 0; counts as printed): CharacterOrthogonality 2 theorems axiom-clean; PrimePowerFibres 3; RamanujanSum 1 (+1 statement-only); PrimitiveGaussSum 2 (+1 statement-only); FullSum 2; GaussInversion 2 (gauss_inversion, gauss_norm_sq); GaussNorm not reported.
"Axiom-clean" here is the script's gate: only propext, Classical.choice, Quot.sound. The per-declaration lists are in artifact draft-audit-receipts (sha256 a0dfe9a29d86e31253a3d3a5d0850cff4a0aad18728d4513d7c23366ac3fa27e), not opened by Claude.
Run #10 (d621386) failed in the drafts job on an SSL timeout fetching lean4-cli (infrastructure, no Lean diagnostics) and is superseded by this run.
Statement correspondence is NOT reviewed. gauss_norm_sq states G(chi,e) * star(G(chi,e)) = N for primitive chi (Dirichlet character mod N) and primitive e; it is the product form of |G|^2 = N.
