# Collatz: Arithmetic, Nodal and Spectral Geometry

**Research lead:** Pablo Grossi, dm³-lab, G6 LLC. **Notation and records:** PHAT LƎ∀N SLU.

> **The Collatz conjecture remains open. This repository develops mathematical structures, computational evidence and formally verified intermediate results toward understanding it.**

Nothing here proves, or claims to prove, that every positive integer reaches 1. Nothing here claims priority over earlier work. Every result carries an evidence status (see [RESULTS.md](RESULTS.md)); a result that has only been computed is not described as proved, and a Lean file that compiles is not described as proving what its name says.

## Contents of this page

1. The conjecture and its history
2. The ordinary and shortcut maps
3. Why iteration conceals arithmetic structure
4. The roles of 2 and 3
5. Parity words and the residue correspondence
6. Real, 2-adic and 3-adic geometries
7. The research programme
8. Results, by evidence status
9. Negative results and failed approaches
10. Open questions
11. Lean and reproducibility
12. Attribution, bibliography, citation

## 1. The conjecture and its history

Take a positive integer. If it is even, halve it. If it is odd, triple it and add one. Repeat. The conjecture, usually attributed to Lothar Collatz in the 1930s, says that every starting value eventually reaches 1 (and then cycles 1, 4, 2, 1). It has been checked by computer for an enormous range of starting values, and no counterexample, no divergent orbit and no cycle other than the trivial one is known. No proof is known.

What is proved is of a different kind. Lagarias surveyed the problem and its generalisations; Tao proved that almost all orbits (in logarithmic density) attain almost bounded values, which is a statement about almost all integers and not about every integer; Yolcu, Aaronson and Heule recast it as termination of a string-rewriting system and obtained automated proofs only for weakened versions. Full references, and the primary sources checked, are in [references/BIBLIOGRAPHY.md](references/BIBLIOGRAPHY.md). Several recent preprints either disclaim a proof or claim one; this repository does not rely on any of them.

## 2. The ordinary and shortcut maps

Two conventions are in use, and they count time differently.

| Map | Even n | Odd n | One step is |
|---|---|---|---|
| Ordinary C | n/2 | 3n + 1 | one arithmetic operation |
| Shortcut T | n/2 | (3n + 1)/2 | the odd operation and the forced halving that follows it |
| Syracuse (odd only) | | odd n -> odd part of 3n + 1 | a whole run of halvings at once |

The shortcut map T is the one used here, because it has exactly two branches with slopes 1/2 and 3/2, and a step of T is one parity decision. T^k(n) is therefore determined by the first k parity bits of the orbit. The ordinary and shortcut orbits visit the same odd numbers; they differ in how many steps are counted.

## 3. Why iteration conceals arithmetic structure

Each branch is a simple affine map, but which branch applies depends on the parity of the current value, and that parity depends on the binary digits of the starting value, while the multiplication by 3 mixes in an unrelated structure. Written out, a path of k steps with s odd steps is

T^k(n) = (3^s n + c_w) / 2^k,  where c_w = sum over the odd steps i of 2^(i-1) 3^(number of odd steps after i).

The slope 3^s / 2^k controls real size. The offset c_w depends on exactly when the odd steps occurred. Controlling both at once, for every orbit, is the difficulty; each of them alone is easy.

## 4. The roles of 2 and 3

The two primes do different jobs, and much of this repository is about keeping them apart.

- **2 determines the itinerary.** Whether a step is even or odd is a statement about the 2-adic digits of the current value.
- **3 determines the arithmetic contraction and the terminal residue structure.** The odd branch multiplies by 3, so in the 3-adic metric it contracts by 1/3 while the even branch is an isometry. The residues modulo powers of 3 form a hierarchy that the odd steps climb.
- **The real geometry determines growth and descent:** the slope 3^s/2^k.

A structural fact used throughout: 2 is a primitive root modulo every power of 3 (its order modulo 3^a is 2 * 3^(a-1)). This is what makes the frequency orbits of the spectral operator in section 8 single cycles.

## 5. Parity words and the residue correspondence

For fixed k, the map from n mod 2^k to the parity word (w_1, ..., w_k) of the first k shortcut steps is a **bijection** onto {0,1}^k. By the Chinese remainder theorem, n mod 2^k and n mod 3^a are independent. Consequently the 2^k integers in a complete residue system modulo 2^k that are congruent to x modulo 3^a see every parity word exactly once. This one fact is the **exact density theorem** of section 8: the averaging operator on Z/3^a is not a heuristic model of Collatz, it is the exact average of the deterministic map over a residue class. It says nothing about any single orbit, and the gap between the two is the central open problem of the programme.

## 6. Real, 2-adic and 3-adic geometries

Each branch acts in three geometries at once; the table gives the absolute value of the slope.

| Geometry | Even branch | Odd branch |
|---|---|---|
| Real | 1/2 | 3/2 |
| 2-adic | 2 | 2 |
| 3-adic | 1 | 1/3 |

In the real metric the odd branch expands; in the 3-adic metric it contracts. A descent argument must couple them, and the terminal-residue results below are one way in which that coupling shows up.

## 7. The research programme

The work began as exact finite arithmetic (exclusion certificates for a sufficient test), moved to the ternary residue structure of the inverse tree, then to the probabilistic and harmonic-function analysis of the terminal gaps, then to graph-Laplacian and heat-flow geometry of the survival-bias field, and most recently to the spectral analysis of the directed averaging operator on Z/3^a. AI-assisted mathematical research has been used throughout: derivations proposed by one model were re-derived and audited by another, computed exactly where possible, and written into records that separate what was proved by hand, what was computed, and what was accepted by a Lean kernel. Reciprocal checking caught real errors, which are preserved as corrections (section 9). The programme is described in [RESEARCH-PROGRAMME.md](RESEARCH-PROGRAMME.md).

## 8. Results, by evidence status

The full register is [RESULTS.md](RESULTS.md). In brief:

- **Hand-proved, not Lean-checked:** the Fourier action and frequency filtration of the directed operator; its complete spectrum with algebraic multiplicities; the **cubic cancellation theorem** (Q^L f - f is constant, hence the operator is diagonalizable with minimal polynomial (x-2)(x^L-1), whenever 3 does not divide the additive constant) and the exact rescaled periodicity P^(n+L) - Pi = 2^(-L)(P^n - Pi); the **exact density theorem**; units closed and multiples of 3 transient; the stationary Fourier recursion; spectrum independent of the additive constant; trailing-even and joint terminal-gap theorems; the single-eigenfunction obstruction.
- **Kernel-accepted in Lean, statement correspondence NOT yet reviewed:** 21 declarations in BiasTheorem, BiasTheorem16 and NodalObstruction, from run 50346003132 of the preservation repository (Lean and Mathlib v4.32.0). The same run covered 38 further declarations on an unrelated thin-matrix and decoder topic; those are not counted here.
- **Computation only:** exclusion certificates for the 460/1209 rectangle and its generalisation, the limit-law numerics, the nodal heat-flow observations, transient amplification constants.
- **Conjecture, open:** see section 10.

## 9. Negative results, failed approaches and counterexamples

Preserved deliberately; see [counterexamples/README.md](counterexamples/README.md).

- The **3x - 1 map** has the same spectrum as 3x + 1 on Z/3^a and satisfies the same diagonalizability theorem, but has nontrivial cycles ({5,7,10} and a cycle of length 11 through 17). So no argument from the spectrum of the averaging operator alone can establish convergence of 3x + 1. Every proposed spectral argument in this repository must explain why it distinguishes the two.
- The survival-bias field is **not** an eigenfunction of the symmetrised Laplacian (it vanishes at 0 but cannot vanish at 2^(-1)), so Courant-type nodal domain theorems do not apply to it directly.
- A first heat-flow run reported late-time sign events that were a numerical artifact of an unprojected constant mode; the artifact log and the correction are kept.
- The directed averaging operator on its own does **not** reproduce the heat-flow two-region picture: the survival-bias field has nonzero stationary mean, so directed evolution ends at a negative constant.
- Introducing coprime moduli (5, 7, 11, ...) cannot independently eliminate parity words: affine maps with unit slope are bijections (permutation obstruction).
- Earlier, broader framings of Collatz in this author's earlier papers are not carried forward as results; see [references/INVENTORY.md](references/INVENTORY.md).

## 10. Open questions

See [OPEN-PROBLEMS.md](OPEN-PROBLEMS.md). The main ones: bridge the exact density theorem to individual orbits; prove the cubic cancellation for odd primes including the base-2 Wieferich levels; obtain an independent review of the hand proof of the complete cyclotomic Jordan decomposition for 3 | c (stated in RESULTS.md as PROVED_INFORMAL_UNCHECKED; the units-class result for 3 not dividing c is proved by hand, and for 3 | c it is not claimed); the odd-prime Jordan classification (open); the uniform obstruction to nontrivial positive cycles of primitive parity words (open); derive the spectrum of the survival-conditioned operator; formalize everything in Lean (in progress, section 11).

## 11. Lean formalization and reproducibility

Pinned toolchain: Lean v4.32.0 with Mathlib v4.32.0 ([lean/ci](lean/ci)). Receipts of the preservation repository's run are in [verification/](verification/). A CI workflow for this repository is in `.github/workflows/lean-verify.yml`; its first run (50383519557, commit 3e54e7d) succeeded: 21 theorems axiom-clean, plus two draft modules that compile without an axiom audit; see `verification/CI-RECEIPT-this-repository-run-1-50383519557-2026-12-18.md`. CI run #6 (commit 8a0e03d) built all 10 draft modules, including `lean/RamanujanJordan/CharacterOrthogonality.lean`, and the 21 gated theorems stayed axiom-clean; no receipt of run #6 is recorded in this repository yet. Drafts compile only: they have no axiom audit, and none has been checked for statement correspondence. Modules 2 to 4 of the Ramanujan/Jordan plan (`PrimePowerFibres`, `RamanujanSum`, `PrimitiveGaussSum`) are untested drafts awaiting their first run; modules 5 to 7 (`ConductorSelection`, `ResonantChain`, `JordanClassification`) are not started. See [lean/PLAN-ramanujan-jordan.md](lean/PLAN-ramanujan-jordan.md) and [lean/README.md](lean/README.md).

Python checks (exact integer arithmetic, no external services): scripts and logs are in [experiments/](experiments/), with parameters stated in each header. Validate the records with `python3 phat/check_slu.py`. Large generated arrays are not stored; `experiments/` contains the generators and `verification/MANIFEST.sha256` records hashes.

## 12. Attribution, bibliography, citation

Prior work is credited in [references/BIBLIOGRAPHY.md](references/BIBLIOGRAPHY.md). The earlier arithmetic notes were produced against a snapshot of work by Banthia (repository anotb/collatz-density-local) which was only partly read; no result here is attributed to that author, and the relationship is recorded where it was examined. Attribution claims about any other author are made only where a primary source was checked; unverified names are marked as such. How to cite: see [CITATION.cff](CITATION.cff). No licence has been chosen yet; until the research lead chooses one, all rights are reserved.


## Acknowledgements and notice
Developed with ChatGPT and Claude as AI research collaborators; see NOTICE.md. All rights reserved; no licence is granted.
