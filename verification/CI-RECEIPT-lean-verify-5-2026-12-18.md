# CI receipt: lean-verify run #5 (page-text capture)

Provenance: text captured from the GitHub Actions job log through the built-in browser on 2026-12-18. This is a capture of the log text, NOT the downloaded artifact. The artifact lean-verification-receipts (10188 bytes, artifact id 17248677415, sha256 e84fbc09a36404b4955880b9c6c8653e78208c3aca566a4c4d61a11c2a8cdd0b) was not downloaded; its contents (build.log, axioms.txt, all-compiler-output.txt, receipt.json, AxiomReport.lean, decls.json) remain on GitHub for 90 days and should be fetched by the founder if a byte-exact copy is wanted.

- Repository: a private repository (name withheld in this public copy); the run id, commit hash, toolchain and Mathlib revision below are retained so the build can be reproduced
- Run: 50346003132 (job 155310645466), workflow lean-verify, duration 5m40s, conclusion success
- Commit: 19d9232c091d54844bb73a11470f46725f9a8e97
- Runner: ubuntu-24.04 image 20261129.29.1; GITHUB_TOKEN contents: read, metadata: read
- Toolchain: Lean v4.32.0; Mathlib rev 81a5d257c8e410db227a6665ed08f64fea08e997 (input v4.32.0)
- Mathlib cache: 8639 files; lake build "Build completed successfully (8661 jobs)"
- Modules built: BiasTheorem, BiasTheorem16, ThinMatShared, ThinMatCode, ThinMatDecoder, NodalObstruction
- Generator line: "declarations: 86; theorems to report: 59; statement-only: 11; source violations: 0"
- Gate line: {"theorems_axiom_clean": 59, "statement_only": 11, "errors": 0}

## Compiler warnings (linters only, no errors)
NodalObstruction.lean:55:17 and 58:17 unused simp argument a; ThinMatDecoder.lean:68:18 unreferenced hT; ThinMatCode.lean:32:13 unused Fintype.card_fun, 48:94 hS, 48:98 ht; BiasTheorem16.lean:55:14 and 56:14 unreachable/no-op fallback tactics in the `first | ring | (field_simp; ring_nf) | field_simp` step (the first alternative closed the goal).

## Axiom report (59 declarations)
Approved set A = {propext, Classical.choice, Quot.sound}. Reported dependence per declaration is in slu-records-lean-kernel-receipt-5-2026-12-18.jsonl (field kernel_receipt.axioms). Declarations depending on a strict subset of A: only propext: BiasTheorem16.cert10, ThinMat.two_column_count, ThinMat.crossover_equal, ThinMat.paths_disjoint, ThinMatDecoder.shared_n10, naive_n10, ratio_n10. propext and Quot.sound only: ThinMatDecoder.margin_mixed, margin_strict_majority, margin_budget, margin_sharp, sharedAdds_closed. All other 47 depend on exactly A. No sorryAx, no custom axioms.

## Scope of what this receipt establishes
- Kernel acceptance of the 6 modules under Lean/Mathlib v4.32.0, and that the 59 theorem declarations depend only on approved axioms.
- NOT established: that any statement matches its name or docstring (manual correspondence review not yet done); independent review; anything about the 11 statement-only declarations (they are Prop definitions, unproved); any Collatz convergence claim; the analytical bridge theorem; the exact heat-flow certificates (their own Lean formalizations do not exist yet).
- Not yet checked: that BiasTheorem16 and similar still prove what their names say; the `first | ...` fallback hides which branch closed the goal (the linter shows the first, `ring`, did).
