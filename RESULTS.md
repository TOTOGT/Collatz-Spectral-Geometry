# Results register

Status vocabulary (kept separate, never merged): **PROVED-HAND** (derived and re-derived by hand; no human referee), **KERNEL** (accepted by the Lean kernel in a named run; says nothing about whether the statement matches its name), **COMPUTED** (exact or floating-point computation, not a proof), **CONJECTURE**, **NEGATIVE**. "Reviewed" means independent human mathematical review; no result below has had it. Where an older note says "Lean untested, kernel count 0", that was true when written; the KERNEL entries below supersede it for the named declarations only. The earlier notes are preserved unedited under `mathematics/`.

## A. Directed averaging operator on Z/3^a (latest, commit 336838f and later of the preservation repository)

| Id | Statement | Status |
|---|---|---|
| COLDIR:fourier-action | P chi_k = 1/2 chi_{2^-1 k} + 1/2 e(2^-1 k / 3^a) chi_{3 * 2^-1 k} | PROVED-HAND |
| COLDIR:filtration | functions of x mod 3^j are P-invariant; P is block triangular by frequency level | PROVED-HAND |
| COLDIR:diagonal-blocks-spectrum | spectrum {1} union_j {1/2 zeta : zeta^(2*3^(j-1)) = 1}; nonconstant eigenvalues have modulus 1/2; eigenvalue 1/2 has multiplicity a | PROVED-HAND; COMPUTED a<=5 |
| COLDIR:path-count-bound | |P^n f - mu(f)|_inf = O(n^(a-1) 2^-n) | PROVED-HAND |
| COLDIR:cubic-cancellation-theorem | 3 not dividing c implies Q^L f - f constant, (Q-2)(Q^L-I)=0, L = 2*3^(a-1) | PROVED-HAND (induction on a, three lifts, 1+w+w^2=0); COMPUTED c in {1,-1,2,4,5,7}, a<=6 |
| COLDIR:diagonalizable-minimal-polynomial | such Q is diagonalizable, minimal polynomial exactly (x-2)(x^L-1) | PROVED-HAND (consequence) |
| COLDIR:exact-rescaled-periodicity | P^(n+L) - Pi = 2^-L (P^n - Pi) | PROVED-HAND; COMPUTED a=2 |
| COLDIR:exact-density-theorem | exact average of f(T^k n mod 3^a) over a complete 2-adic system in a residue class equals P^k f | PROVED-HAND (CRT); COMPUTED |
| COLDIR:spectrum-independent-of-c | spectrum does not depend on the additive constant | PROVED-HAND; COMPUTED |
| COLDIR:units-closed-multiples-transient | units closed; multiples of 3 transient; stationary measure unique | PROVED-HAND; support = units COMPUTED a<=6 |
| COLDIR:stationary-fourier-recursion | explicit recursion for the Fourier coefficients of the stationary measure | PROVED-HAND; COMPUTED a<=6 |
| COLDIR:additive-constant-jordan | when 3 divides c, Jordan blocks appear for a>=2 | COMPUTED over F_p, a=2,3 |
| COLDIR:odd-prime-cancellation-sketch | analogue for odd primes without base-2 Wieferich levels | CONJECTURE (sketch) |
| COLDIR:descent-obstruction | the 3x-1 control: same spectrum and diagonalizability, nontrivial cycles | NEGATIVE (obstruction to spectral-only arguments) |

## B. Earlier Collatz tracks (preservation repository, December 2026)

| Track | Result | Status |
|---|---|---|
| Collatz-460 exclusion | for 0<=L<=460, 0<=D<=1209 the sufficient-weight hypothesis cannot hold (reciprocal sum exceeds 1e-8) | COMPUTED; not Lean verified; about one sufficient test, not convergence |
| Exclusion boundary and ten continuation certificates | exact-arithmetic certificates, generalised boundary | COMPUTED; certificates in `certificates/` |
| Permutation obstruction | unit-slope affine maps and their compositions are bijections, so coprime moduli cannot independently remove parity words | PROVED-HAND; Lean draft `PermutationObstruction.lean` COMPILED in this repository's run 50383519557 (no axiom audit) |
| Ternary image-size / three-adic contraction | image cosets and cardinalities of the odd branch modulo 3^k | PROVED-HAND with exact checks |
| Inverse-tree enumeration, transfer matrices | landing distributions to depth 72 | COMPUTED; mean-field statements labelled heuristic |
| Terminal-residue mechanism | the terminal ternary residue is a unit; suffix identity | PROVED-HAND (elementary) |
| Trailing-even distribution theorem | two elementary combinatorial statements | PROVED-HAND; COMPUTED |
| Joint terminal-gap theorem | hand proofs, recurrence for the alternating count | PROVED-HAND; limit analysis CONJECTURE |
| Harmonic functions and overshoot | h(s) = s - E_s[X_tau], s <= h <= s + 15; closed form and limit | PROVED-HAND (model of slope-test words); numerics COMPUTED |
| Positive-bridge limit theorem | limit law of terminal gaps | PROVED-HAND audit survives; paper-grade write-up and review outstanding |
| Persistent residue-bias theorem, 1.96% | uniform bound 0.0196 | PROVED-HAND conditional on the limit law; finite algebraic steps KERNEL (BiasTheorem, run 50346003132) |
| Bracket-16 strengthening, 2.62% | dependent strengthening | PROVED-HAND conditional; finite steps KERNEL (BiasTheorem16) |
| Reciprocal mass and change of measure | concentration, transfer operator, mean-field | COMPUTED; heuristic parts labelled |
| Mod-5 nodal geometry | negative findings are the main result | COMPUTED; elementary proofs |
| Single-eigenfunction obstruction | the survival-bias field is not an eigenfunction of the symmetrised Laplacian | PROVED-HAND; exact on eight cases; algebraic core KERNEL (NodalObstruction) |
| Heat diffusion of the survival-bias field | two sign domains persist; transient fragmentation; zero-set correction | COMPUTED (floating point); stabilisation bound PROVED-HAND |

## C. Lean accounting (run 50346003132, commit 19d9232, Lean/Mathlib v4.32.0)

The run built six modules and reported 59 axiom-clean theorem declarations. By module: BiasTheorem 10, BiasTheorem16 4, NodalObstruction 7 (**21 Collatz-related**); ThinMatDecoder 19, ThinMat (shared) 15, ThinMatCode 4 (**38 unrelated**, not counted here). The records are `slu/slu-records-lean-kernel-receipt-5-collatz-modules-2026-12-18.jsonl`. Statement-to-name correspondence has not been reviewed for any of the 21. PermutationObstruction.lean was not part of that run.

**This repository's own run (50383519557, commit 3e54e7d):** the same three gated modules rebuilt and 21 theorems are axiom-clean (0 statement-only, 0 errors); `Collatz.CollatzMap` and `PermutationObstruction` built in the ungated drafts job, status COMPILED_NO_AXIOM_AUDIT. See `verification/CI-RECEIPT-this-repository-run-1-50383519557-2026-12-18.md`. The newer drafts (JordanWitness, PhaseV/*) have not run yet.


## Addendum 2026-12-19
- Units class: for 3 not dividing c the units form ONE closed communicating class by a short hand proof (2 is a primitive root mod 3^a), replacing 'checked a<=6, proof open'. See mathematics/spectral/COLLATZ-JORDAN-OBSTRUCTION-AND-UNITS-CLASS-2026-12-19.md. Hand proof only; Lean target.
- Jordan obstruction: for every c with 3 | c and a>=2, Q is not diagonalizable (hand proof, exact finite checks; Lean draft UNTESTED). Block-size pattern min(v_3(c)+1,a) is a CONJECTURE from exact a<=4 data.


## Phase V addendum 2026-12-19
- Parity-word matrices, cycle closure, prime-resonance obstruction (restatement of D not dividing C), rotation invariance, and automatic admissibility lemma: hand proofs, see mathematics/arithmetic/PRIME-RESONANCE-AND-THE-ARITHMETIC-GEOMETRY-OF-PERIODIC-ORBITS-2026-12-19.md. Lean drafts lean/PhaseV UNTESTED. Uniform obstruction for every primitive word is OPEN (equivalent to no nontrivial positive cycles).


## Correction 2026-12-18
The earlier statement that the nontrivial Jordan block sits at the eigenvalues +-1 only was incomplete. Exact rational Jordan decomposition over all cyclotomic factors shows a staircase of block sizes max(1, min(v_3(c)+1, a) - i) at levels i (CONJECTURE, a<=4, 23 cases; see the Jordan chapter section 7). The proved part is unchanged.


## Complete Jordan decomposition 2026-12-18
Hand proof (unreviewed, depends on a classical Gauss-sum fact cited from memory) of the complete cyclotomic Jordan decomposition for the 3-adic operator, via multiplicative characters inside Fourier levels, normalised Ramanujan sums, and a conductor argument excluding indirect resonant paths: mathematics/spectral/RAMANUJAN-SUMS-AND-THE-JORDAN-GEOMETRY-OF-ARITHMETIC-TRANSFER-OPERATORS-2026-12-18.md. Status PROVED_INFORMAL_UNCHECKED; supersedes the conjecture. Odd primes: OPEN. Lean: not started. Lean run 2 (50384804711): PhaseV.PrimeResonance failed (comment error, fixed locally, not re-run); six other drafts compiled, no axiom audit.

## Reconciliation addendum 2026-12-18 (baseline 8a0e03d, CI run #6)
Supersedes earlier lines in this file where they disagree: (1) The block-size pattern is no longer only a conjecture: hand proof PROVED_INFORMAL_UNCHECKED, with exact checks a<=4 (23 cases, 0 mismatches), mod-p checks a=5, and 13 Riesz-projector checks. (2) The Gauss-sum input is no longer "cited from memory": a self-contained proof is in the Ramanujan chapter (also unreviewed). (3) Diagonalizable iff a=1 or 3 not dividing c (a=1 has distinct eigenvalues 2,1,-1). (4) Lean: run #6 built all 10 draft modules incl. RamanujanJordan.CharacterOrthogonality (compiled, no axiom audit receipt yet); 21 gated theorems axiom-clean (kernel-accepted, statement correspondence NOT reviewed). Modules PrimePowerFibres, RamanujanSum, PrimitiveGaussSum: untested drafts. Nothing in the Ramanujan/Jordan chain is yet kernel-verified beyond two wrappers of Mathlib lemmas.

## Phase IX addendum 2026-12-19 (stationary laws on the ternary tower and the exponential rate)
Appended; earlier sections are unchanged. Status vocabulary as above. KERNEL here means: compiled in the named public CI run with a clean axiom-audit line, recorded as a compile receipt in `slu/`; it says nothing about independent review, and statement-correspondence by a second reader has not been done for any row. M_a is the maximum of the stationary law pi_a of the chain P f(x) = (f(x/2) + f((3x+1)/2))/2 on Z/3^a.

| Id | Statement | Status |
|---|---|---|
| COLSTAT:existence-uniqueness-marginals | existence and uniqueness of the stationary law on every Z/3^a, and consistency of its marginals across levels | PROVED-HAND; KERNEL (runs #36, #37, #39, #40; ids COLCI:run-50501783675-*, run-50502317085-*, run-50503558359-*, run-50504609085-*) |
| COLSTAT:mass-bound | M_(n+2) <= (22/63)(11/21)^n for n >= 0 | PROVED-HAND; KERNEL (run #43, commit 71cd0a3, StationaryMassBound; COLCI:run-50508400383-*) |
| COLSTAT:lower-step-and-window | M_(a+1) >= M_a / 2, hence (1/2)^a <= M_a; rate window (1/2)^a <= M_a <= (22/63)(11/21)^(a-2) | PROVED-HAND; KERNEL (run #44, commit afd9ff3, RateSandwich, 12 declarations) |
| COLSTAT:submultiplicativity | M_(a+b) <= M_a M_b | PROVED-HAND; KERNEL (run #47, commit 625a496, Submultiplicative, 15 declarations; failed to compile in runs #45 and #46 on two simplification errors, kept as history records) |
| COLSTAT:rate-limit-exists | lambda = lim M_a^(1/a) exists and 1/2 <= lambda <= 11/21 | PROVED-HAND; KERNEL (same run, theorem rate_limit, via the abstract Fekete lemma in FeketeRate) |
| COLSTAT:local-comparison-principle | local inequality 2u(c) >= u(2c) + R_w(c) on a closed orbit gives F w <= u; certificates are checked by exact linear-size integer inequalities | PROVED-HAND; KERNEL (LocalCertificate, 7 declarations, runs #46 and #47) |
| COLSTAT:finite-checks-j3-j4 | the two local inequalities for the Python integer vectors at j = 3 (27 classes, rate 0.508895985) and j = 4 (81 classes, rate 0.504655451), by decide | KERNEL (LocalProbeJ3, LocalProbeJ4, run #47): finite arithmetic only, not linked to the stationary laws |
| COLSTAT:certificates-j2-j11 | exact-integer local certificates, rates 0.523809524 (j=2), 0.508895985, 0.504655451, 0.503291699, 0.501410545, 0.500723908, 0.500565759, 0.500526732, 0.500224671, 0.500210795 (j=11, 118,098 unit classes) | COMPUTED (exact integers, experiments/local_supersolution_certificate.py); for j > 2 the step from the certificate to a bound on M_a in the tower is NOT formalized and its hand derivation is unreviewed |
| COLSTAT:probes-j5-j7 | Lean cost probes for j = 5, 6, 7 | Lean draft UNTESTED (written 2026-12-19, awaiting CI) |
| COLSTAT:lambda-equals-half | lambda = 1/2 | CONJECTURE (open); the proved window is 1/2 <= lambda <= 11/21 |

Collatz.JordanWitness and Collatz.CollatzMap built in CI runs #44 and #47 (compile only; no axiom-audit line read for them). Nothing in this addendum says anything about the convergence of any individual 3x+1 trajectory.

Correction 2026-12-19 (run #48): the row COLSTAT:probes-j5-j7 above stays as written at the time. In CI run #48 (id 50518796651, commit 41e2a71) LocalProbeJ5, J6 and J7 did NOT compile: maximum recursion depth in both decide lines, no axiom report. J3, J4 and Submultiplicative were axiom-clean in the same run. See slu/slu-records-lean-ci-run48-2026-12-19.jsonl.
