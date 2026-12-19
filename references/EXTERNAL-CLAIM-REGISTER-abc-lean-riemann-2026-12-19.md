# External claim register: lsernau/abc-lean (2026-12-19)

Status: EXTERNAL CLAIM, NOT REPLAYED, NOT VERIFIED BY US. This register records what was read first-hand, what was only relayed, and what a replay would need. Nothing here is an original G6 contribution and nothing here is used in the Collatz toolchain.

## What was read first-hand (built-in browser, raw files, commit 6b1a33c of github.com/lsernau/abc-lean; full 40-character hash not captured, the commit page shows one parentless commit 'Initial release', GitHub 'Verified', 2,525 files, +560,866 lines)
- README.md (own claims): a Lean 4 rewriting of the release of Alpoge et al. (math.mit.edu/~drew/alpoge-anon-claude/), 'by Alpoge et al., with Claude; simplification by Luke Sernau, with Claude; the Lean text and its comments were written by Claude (AI)'; states the results use only propext, Classical.choice, Quot.sound; says `lake build` runs Check.lean which fails unless each theorem has its stated type and only those axioms; `lake comparator --paranoid` as an outside check; one theorem alone under 2 CPU hours; full build about an hour on 12 cores, 16 GB memory, 25 GB disk; Lean v4.36.0 plus Mathlib; the only `sorry`s are in Challenge.lean, which nothing imports.
- src/Theorems/Riemann.lean: declares `theorem riemannHypothesis : _root_.RiemannHypothesis` (Mathlib's statement), plus GRH for Dirichlet L-functions, the extended RH for Dedekind zeta (with the explicit remarks that nothing is claimed for Re s <= 0). The proof reduces to `Bridge.re_eq_half_of_LFunction_eq_zero` (Theorems.Bridge.CyclotomicZeta), which for number fields ends in `NumberField.riemannHypothesis` in src/New/Zeta/RiemannHypothesis/Main.lean. Main.lean, comment-stripped by eye, contains no `sorry`, `axiom` or `native_decide`; its docstring describes the route 'Castelnuovo-Severi for primes' -> one-sided prime-error bound (`hasOneSidedPrimeBound`) -> Bombieri/Landau -> RH for Dedekind zeta via Artin L-functions.
- NOT scanned: the remaining roughly 2,500 files (a browser-side scan failed: fetch is blocked in the pane, so only per-file navigation works). The `sorry`/`axiom`/`native_decide` absence is therefore established only for the two files above, not for the dependency closure.

## What was only relayed (second-hand, via a GPT message)
Foundation-0 study (github.com/Foundation-0/math0, branch feat/abc-erdos-closures-and-sharpened-bound, receipt commit f8a837a3a506666c1fa36ddb9608d49fa1423402): a sharpened explicit ABC constant exp(2^(2^(floor(23n/2)+84))) replacing exp(2^(2^(12n+89))), Erdos 936/977/367/935/393/364 results, Fermat-Catalan and Beal finiteness, catalytic Strassen results; verification receipt with Lean 4.36.0, Mathlib fc4f59e, upstream 6b1a33c, leanchecker replay, 'some downstream declarations lack individually recorded axiom reports'. I have NOT opened the Foundation-0 pages. The relayed claim that the Riemann declarations are 'entirely compatible' with Henriksson's proposed full-Selberg-class counterexample is unverified: I have not read that counterexample.

## Epistemic position
A Lean proof of Mathlib's `RiemannHypothesis`, of the Artin conjectures and of abc would be among the largest results in mathematics. The base rate for a defect (an unchecked dependency, a mis-stated hypothesis, a tooling or environment gap, or a misreading) is high until independent replay; conversely a kernel-checked proof is checkable by anyone with the build. The statement text of `riemannHypothesis` matches Mathlib's name; that is not the same as the proof having been checked. We treat all of it as UNVERIFIED.

## What a replay needs (not started; draft workflow only)
1. Pin: lsernau/abc-lean at the full hash of 6b1a33c; its lean-toolchain, lake-manifest.json and Mathlib revision recorded with hashes.
2. Build `Theorems.Riemann` and `Check.lean` on a machine with the stated resources (12 cores, 16 GB, 25 GB disk, about 1 hour full; under 2 CPU hours for one theorem). The free GitHub runner is smaller (about 4 cores, 16 GB memory, little free disk) so a hosted run may need disk cleanup or a larger runner; a local or rented machine is the realistic path.
3. Run `#print axioms Theorems.riemannHypothesis` and the repo's comparator outside the repo's own Check.lean; scan the transitive imports for `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, custom elaborators and kernel-bypass options.
4. Statement correspondence: confirm `_root_.RiemannHypothesis` resolves to Mathlib's definition in the pinned Mathlib (no shadowing in the repo's namespaces) and read `Challenge.lean` and `Statements.lean` for the stated forms.
Draft only: external-replay/abc-lean/replay.yml.draft (untested; not under .github/workflows, so it does not run).

## Relevance claims to our work (all unproven)
- Collatz cycle equation (2^n - 3^k) x = C_w: the relayed suggestion is that radical estimates might constrain primitive cycles. Nothing derived; abc by itself does not give that conclusion, and nothing about density or the conductor programme follows.
- Selberg track and the thin-matrix catalytic-tensor comparison: not examined.

Attribution: the work belongs to its authors and the AI-assisted release named in the README; G6 contributes nothing to it at this point.
