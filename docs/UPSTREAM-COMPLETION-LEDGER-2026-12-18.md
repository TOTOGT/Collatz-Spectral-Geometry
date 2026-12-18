# Completion ledger for the 2026-12-18 mathematical directive (append only)
1 Reciprocal-mass concentration: DONE for d<=72 (Z_d(beta), N_eff, cumulative mass direct, odd-step shift, mean-field pressure and its failure for beta>1); pressure for beta>1 and the amplitude Z_d(1) OPEN.
2 Weighted transfer operator: DONE for the ordinary tree (heuristic mean-field part labeled); shortcut-map operator NOT DONE; eigenfunctions/eigenmeasures NOT DONE.
3 Ternary branching: three-lift lemma DONE (proved); relation to certificate definition and size-weighted conditional law OPEN.
4 Depth-72 a=3,4 experiments: NOT REDONE (no streaming/checkpoint redesign this pass).
5 Thin matrix multiplication: README only; manuscript, Lean, proof map NOT READ; nothing derived. Needs the PDF.
6 Closure-cost statement: DONE (statement and counterexamples); not formalized.
7 Lean: nothing new compiled (no toolchain); items 1-4 of the list NOT formalized; 5-8 partially written, untested.
8 Four-representation deliverables: SLU records written; PHAT/LEAN representations not produced for new items.
9 Execution: commits local; nothing pushed.

## Update (same day, after the thin-matrix directive; append only)
5 Thin matrix multiplication: Example 2.1, the two-column three-call construction, counts and crossover, binary identities A and B, general inclusion-exclusion (proved, Moebius inversion) DONE and verified exactly (thinmat_verify.py); general O(N^2) theorem NOT derived; manuscript still unread; Lean ThinMatShared.lean written, UNTESTED, target 12 is a Prop only.
6 Disjoint recovery as PHAT contract: linear-algebra criterion, fault tolerance, detection condition, redundancy vs verification DONE (statement level); prior art listed; not formalized.
Corrections: 2/3 factor withdrawn as an applied factor (audit item 5 read directly); beta=2 contradiction claim withdrawn as a pressure claim and restated (see addendum).
Still open: Lean for the Collatz list (terminal-gap decomposition, reverse-slack recurrence, terminal-residue identity, three-child lemma); depth-72 a=3,4 streaming redesign; shortcut-map operator; beta>1 pressure; amplitude Z_d(1).

## Update (disjoint recovery code; append only)
Targets 12 (all t), 13-22: mathematics PROVED_INFORMAL_CHECKED and exhaustively verified for small n; Lean ThinMatCode.lean is a DRAFT (13-15 draft proofs untested, others Prop statements); nothing compiled, kernel-verified count 0. Selective-redundancy comparison against replication and MDS done for independent entries; general dependency-graph optimization OPEN. Induction proof of target 12 via X_0 = (X_0+X_1)-X_1 not drafted (sum-swap proof used instead).

## Update (majority decoder and verification infrastructure; append only)
Targets 23-30: mathematics PROVED_INFORMAL_CHECKED and tested (exhaustive n=2, sampled n=3, sharpness witnesses, read-budget table n=10 reproduced); Lean ThinMatDecoder.lean DRAFT with arithmetic margin lemmas only; 23, 28, 30 NOT formalized; kernel-verified count 0. Shared decoding cost 2(4^n-3^n) additions is standard Kronecker sharing, not a thin-matrix result. Local CI workflows and tools created, untested on GitHub; Lean/Mathlib pin unverified; Actions allowance not checked.

## Update 2026-12-19 (append only)
Targets 23, 28, 30 now written as genuine finite theorems (corruption isolation, cheapest-K optimality within the family, union bound with weights and exact two-set saving); shared-cost recurrence formalized and instrumented-count checked for n<=4. All Lean UNTESTED, kernel-verified count 0. evidence-integrity run #1 green on 3c87876 (browser observation); lean-verify #1 not yet read. Dependency warnings 23 -> 0 by classification only. Open: strict-saving converse for m>2 sets, dependency-graph maximisation of disjoint paths.

## Update 2026-12-19b (append only)
First compiler evidence (lean-verify #1, Lean v4.15.0): ThinMatShared and BiasTheorem build; ThinMatCode (5 DecidablePred errors) and BiasTheorem16 (hlow binder typed as real, plus an algebra residue) fail. Fixes applied locally, untested. Not yet axiom-checked; kernel-verified count in records remains 0. See VERIFICATION-INFRASTRUCTURE addendum 2026-12-19b.

## Update 2026-12-19c (append only)
lean-verify #2 (v4.32.0): ThinMatShared and ThinMatCode built; ThinMatDecoder, BiasTheorem, BiasTheorem16 failed on small API issues (choose! Nonempty, missing sum_inter_add_sum_diff, redundant ring, lt_div_iff rename). Fixed locally, untested. Axiom gate not yet reached.

## Update 2026-12-19d (append only)
All five Lean modules compiled in CI #3 (relayed by GPT); the remaining failure was the axiom-report parser, fixed locally with regression tests (apostrophes, duplicates, missing, forbidden axioms). Nodal obstruction: derivation audited, exact audit reproduces the relayed table, general multiple-of-3 identity added; Lean NodalObstruction.lean DRAFT; heat diffusion observed, one numerical artifact found and corrected. Open: directed operator, exact certificate for lambda_1 simplicity/projection, other L.

## Update 2026-12-19e (append only)
CI #4 (relayed): five Lean modules compile, NodalObstruction.lean had three leftover goals, patched locally untested. Zero-set statement corrected (zeros occur between samples). GPT's exact certificates for spectral gap and heat signs relayed, package not read here, not reviewed. Stabilisation-time bound derived (float instance). Open: fragmentation growth with a, exact crossing certificates, directed operator.
