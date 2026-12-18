# Lean formalization

Toolchain: Lean v4.32.0, Mathlib v4.32.0 (lean/ci). Gate: no sorry, admit, custom axioms, unsafe, opaque, native_decide; every theorem axiom-clean; statement-only definitions are never counted as proofs.

## Existing modules (from the preservation repository)

| Module | Declarations (run 50346003132) | Status | Caveat |
|---|---|---|---|
| BiasTheorem.lean | 10 | KERNEL, axiom-clean | finite algebraic steps only; the limit law and harmonic bounds enter as hypotheses; correspondence not reviewed |
| BiasTheorem16.lean | 4 | KERNEL, axiom-clean | the `first | ...` fallback hides which tactic closed a goal; correspondence not reviewed |
| NodalObstruction.lean | 7 | KERNEL, axiom-clean | algebraic core of the single-eigenfunction obstruction; correspondence not reviewed |
| PermutationObstruction.lean | not in the run | UNTESTED DRAFT | read statements, not names |

## Planned modules

| Module | Objective | Status |
|---|---|---|
| Collatz/CollatzMap.lean | ordinary and shortcut maps; multiplication identities | draft written, UNTESTED |
| ParityWord, AffineWord, PrimeGeometry, TernaryImage, TerminalGaps, SlackWalk, HarmonicOvershoot | arithmetic and probabilistic core | NOT STARTED |
| FourierAction, FrequencyFiltration, PrimeSpectrum | directed operator | NOT STARTED |
| DensityBridge | exact finite averaging identity | NOT STARTED |
| SpectralObstruction | identical spectra, incompatible dynamics (3x+1 versus 3x-1) | NOT STARTED |
| DirectedDynamics | powers, exact rescaled periodicity, cubic cancellation | NOT STARTED |

Each completed theorem will need a nonvacuous statement, explicit hypotheses, a proof, an axiom report and a receipt from a run in this repository.
