# ABC-Riemann verification workspace (isolated from Collatz/Euler)

Created 2026-12-19. No workflow, no CI, no toolchain here. Nothing in this folder is run.

## Pins (from the relayed message, only the first partly confirmed by me)
- abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16 (read first-hand in the browser)
- Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842, Lean v4.36.0 (NOT yet checked by me against lake-manifest/lean-toolchain)
- Foundation-0 f8a837a3a506666c1fa36ddb9608d49fa1423402 (second-hand only)

## First-hand findings at the abc-lean pin (Check.lean, raw page)
- 292 `#print axioms` lines, all unique, each followed by an info guard listing exactly [propext, Classical.choice, Quot.sound].
- 287 are `Statements.X.proof` (list in theorem-names-287.txt); 5 more are `HermitianDatum.*` from New/Extras. The relayed "287" is therefore the Statements count, not all checked declarations.
- The only "sorry" text in Check.lean is a doc comment. (Challenge.lean sorries not yet read by me.)
- These are claims in a file that fails to compile if wrong. I have not compiled it. Independent kernel replays: 0.

## Not done
Statement-by-statement correspondence (including RiemannHypothesis against Mathlib at the Mathlib pin), Challenge.lean/Statements.lean/comparator.json reading, any replay, dependency closures, Foundation-0 pin check.

SLU: slu/slu-records-abc-lean-287-targets-2026-12-19.jsonl (one record per name, all formal_verification NONE, validity UNDETERMINED).
