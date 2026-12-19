# Open problems

Ordered roughly by how much they would change the programme.

1. **Individual orbits.** The exact density theorem is an average over a complete 2-adic residue system. Find an inequality coupling real growth (3^s/2^k), ternary contraction and inverse-tree landing that stays valid for exceptional trajectories. Any candidate must say why it separates 3x + 1 from 3x - 1.
2. **Odd primes.** Write out the cubic cancellation for p lifts. Handle exceptional levels where 2^(ord_p 2) is 1 modulo p^2 (the base-2 Wieferich primes 1093 and 3511); there the order does not grow and the three-lift mechanism is unavailable.
3. **Additive constants divisible by 3.** Characteristic-zero proof and exact Jordan structure, with exact characteristic polynomials; the evidence so far is rank computation modulo a prime, a = 2, 3.
4. **Units form one communicating class** for every a (checked a <= 6). Uniqueness of the recurrent class already follows from simplicity of the eigenvalue 1.
5. **Conditioned operator.** Spectrum and stationary law of the operator conditioned on surviving the slope test; what exactly survives conditioning.
6. **Growth of the decay constant** C_a in |P^n f - mu(f)| <= C_a 2^-n with the resolution a (observed roughly 4x to 10x per level).
7. **Nodal geometry.** Rigorous time intervals for sign changes; origin of transient fragmentation; null models for sign inheritance; graph nodal domains versus zero sets of genuine eigenfunctions; a prime-generalised survivor model before any cross-prime comparison.
8. **Positive-bridge limit theorem.** Paper-grade write-up and independent review.
9. **Formalization.** Every PROVED-HAND item above; statement-correspondence review of the 21 existing kernel-accepted declarations.
10. **Provenance.** The earlier crystal-geometry papers (see INVENTORY) are not supported as results here; whether any part survives scrutiny is open.


## Addendum 2026-12-19
- Units class: for 3 not dividing c the units form ONE closed communicating class by a short hand proof (2 is a primitive root mod 3^a), replacing 'checked a<=6, proof open'. See mathematics/spectral/COLLATZ-JORDAN-OBSTRUCTION-AND-UNITS-CLASS-2026-12-19.md. Hand proof only; Lean target.
- Jordan obstruction: for every c with 3 | c and a>=2, Q is not diagonalizable (hand proof, exact finite checks; Lean draft UNTESTED). Block-size pattern min(v_3(c)+1,a) is a CONJECTURE from exact a<=4 data.


## Phase V addendum 2026-12-19
- Parity-word matrices, cycle closure, prime-resonance obstruction (restatement of D not dividing C), rotation invariance, and automatic admissibility lemma: hand proofs, see mathematics/arithmetic/PRIME-RESONANCE-AND-THE-ARITHMETIC-GEOMETRY-OF-PERIODIC-ORBITS-2026-12-19.md. Lean drafts lean/PhaseV UNTESTED. Uniform obstruction for every primitive word is OPEN (equivalent to no nontrivial positive cycles).


## Correction 2026-12-18
The earlier statement that the nontrivial Jordan block sits at the eigenvalues +-1 only was incomplete. Exact rational Jordan decomposition over all cyclotomic factors shows a staircase of block sizes max(1, min(v_3(c)+1, a) - i) at levels i (CONJECTURE, a<=4, 23 cases; see the Jordan chapter section 7). The proved part is unchanged.


## Update 2026-12-18
The 3-adic Jordan block pattern now has a hand proof (see RESULTS.md); remaining: independent review, verification of the classical Gauss-sum input, Lean formalization, odd primes, exact checks beyond a=4 (only mod-p corroboration at a=5 and part of a=6).

## Reconciliation addendum 2026-12-18 (baseline 8a0e03d)
Open now, in priority order: (1) independent review of the Jordan proof (steps 10-18); (2) Lean: modules 2-7 of lean/PLAN-ramanujan-jordan.md, the Jordan classification being the primary target; (3) odd-prime selection rule, then odd-prime Jordan classification (open on paper; Wieferich-type levels); (4) uniform obstruction to nontrivial positive cycles of primitive parity words (b=1); (5) exact checks beyond a=4; (6) statement-correspondence review of the 21 gated declarations. Closed since the older lines above: the block-size conjecture (now hand-proved, unreviewed), the units-class question for 3 not dividing c.

## Phase IX update 2026-12-19
Added to the list above; earlier items stand.
- **The value of the exponential rate.** The limit lambda = lim M_a^(1/a) exists and 1/2 <= lambda <= 11/21 (Lean-compiled, run #47). Is lambda = 1/2? Exact computation at j = 11 gives a class-level rate 0.500210795, which would improve the upper end only after the next item.
- **From certificates to bounds.** Formalize, for general j, the link between the class operator F_j and the stationary laws of the tower (the analogue of the j = 2 step in PredecessorMass with a maximum over unit lifts). Until then a certificate for j > 2 is arithmetic about integer vectors, not a bound on M_a.
- **Kernel cost of large certificates.** Probes at j = 3, 4 are cheap (about 5 to 7 s each in CI); j = 5, 6, 7 are written and untested; j = 11 (118,098 classes) is unmeasured and may need partitioned checking. native_decide is excluded by project policy.
- **Independent review** of all Phase IX statements (the Lean statements against the chain defined here, and the hand proofs of submultiplicativity and of the local comparison principle).
