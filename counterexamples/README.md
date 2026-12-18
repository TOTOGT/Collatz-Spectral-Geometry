# Counterexamples and adversarial controls

## The 3x - 1 control (mandatory for every spectral convergence argument)
The shortcut map with odd branch (3x - 1)/2 has the same averaging-operator spectrum as 3x + 1 on Z/3^a for any additive constant coprime to 3 (the diagonal blocks involve only multiplication by 2), satisfies the same cubic cancellation theorem, and has nontrivial integer cycles: {1}, {5, 7, 10}, and an eleven-element cycle {17, 25, 34, 37, 41, 55, 61, 68, 82, 91, 136} (found by iteration of integers below 200; reproduce with experiments/collatz_prime_spectral.py section C). Any proposed proof of convergence for 3x + 1 must use a property that differs between the two maps.

## Additive constants divisible by 3
The cancellation identity fails for a >= 2 and Jordan blocks appear (experiments/collatz_cubic_cancellation_checks.py). Non-example for any statement that omits the hypothesis 3 does not divide c.

## Single-eigenfunction obstruction
The survival-bias field is not an eigenfunction of the symmetrised Laplacian; see mathematics/nodal.

## Preserved corrections
nodal_heat_diffusion_FIRST_RUN_ARTIFACT.log (experiments/) and the zero-set correction in mathematics/nodal/NODAL-SINGLE-EIGENFUNCTION-OBSTRUCTION-AND-HEAT-2026-12-19.md.
