# Lean run #1 of THIS repository (workflow lean-verify, run 50383519557, commit 3e54e7dcbf80bff614e3abc3eacd3cc273ed4e36)

Read from the job logs (not from a summary) by GPT and, independently, by Claude on 2026-12-18. Toolchain Lean v4.32.0, Mathlib rev 81a5d257c8e410db227a6665ed08f64fea08e997.

## Job `verified` (gate): success, 2m39s
- Build: BiasTheorem, BiasTheorem16, NodalObstruction built ("Build completed successfully (8658 jobs)"). Only linter warnings (unused simp argument in NodalObstruction lines 55, 58; unreachable/no-op tactic notes in BiasTheorem16 lines 55-56).
- Axiom report: "declarations: 24; theorems to report: 21; statement-only: 0; source violations: 0". Final line: {"theorems_axiom_clean": 21, "statement_only": 0, "errors": 0}.
- Axioms: 20 theorems depend on [propext, Classical.choice, Quot.sound]; BiasTheorem16.cert10 depends on [propext] only. By module: BiasTheorem 10, BiasTheorem16 4, NodalObstruction 7.
- Artifact lean-verification-receipts, sha256 fab34d8bc803634bd09f2f240e93e7e78d3190d19111c1735c32f892e8d0c883.

## Job `drafts` (not gated, continue-on-error): success, 2m
- Collatz.CollatzMap built (3.9s). PermutationObstruction built (3.9s). "Build completed successfully (8657 jobs)". No warnings other than runner notices.
- These two COMPILED. They received NO axiom audit and NO source gate (lean_axiom_report covers only the three gated modules). Status: COMPILED_NO_AXIOM_AUDIT.
- Artifact lean-draft-log, 255 bytes, sha256 00414cfddd6bbde822219a7dfb361de8a4ae0e0472d41ca9091886a6c92d95ef.
- Not in this run: lean/Collatz/JordanWitness.lean and lean/PhaseV/* (added after this commit).

## What this does not establish
Compilation and axiom-cleanliness show that the kernel accepted the stated theorems from standard axioms. They do not show that a statement says what its name or docstring says (the project's standing rule). Statement correspondence and independent review remain NOT DONE for all 23 modules' declarations. The earlier inherited receipt (private repository run 50346003132) is retained separately and is now corroborated for the three gated modules by this repository's own run.
