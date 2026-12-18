# Lean plan: Ramanujan sums and the Jordan classification (IN PROGRESS: items 1 compiled in CI run #6; items 2-4 first drafts written, untested; items 5-7 not started)

Order and statements (finite sums over ZMod, Complex.exp; hypotheses explicit):
1. CharacterOrthogonality: for a Dirichlet/multiplicative character theta of (ZMod n)^x, sum over units of theta = card if theta=1, else 0. (Check Mathlib's MulChar sum lemmas before writing.)
2. PrimePowerFibres: sums over units mod 3^j split along the fibres of reduction mod 3^{j-1}: three lifts; a function constant on each fibre sums to 3 times the reduced sum; an additive character with 3 not dividing the frequency sums to 0 over the three lifts.
3. RamanujanSum: c_{3^j}(n) = phi(3^j) (3^j | n), -3^{j-1} (3^{j-1} || n), 0 otherwise.
4. PrimitiveGaussSum: for primitive chi mod 3^d: G(t)=0 for 3|t, G(t)=conj(chi)(t)G(1) for units, |G(1)|^2=3^d (Parseval for the finite Fourier transform).
5. ConductorSelection: the selection rule for S_j(theta,c) (cases A and B above).
6. ResonantChain: a weighted lowering chain with link l->l-1 nonzero iff l<=m has Jordan type one block of size (m-l0+1) plus size-1 blocks. Pure linear algebra.
7. JordanClassification: assembles the Riesz-projector argument; depends on the corrected proof of steps 12-17, which is under correction.
Odd primes: develop the selection rule (items 1-5 with p in place of 3) separately; the Jordan classification for odd primes stays an open mathematical problem and gets no Lean target until it is solved on paper.
Status: item 1 (CharacterOrthogonality) COMPILED in lean-verify run #6 (commit 8a0e03d), no axiom audit recorded in a receipt yet. Items 2-4 (PrimePowerFibres: cube-root sum and block splitting only; RamanujanSum: definition, case q|c proved, prime-power values stated as a Prop; PrimitiveGaussSum: two wrappers over Mathlib) are UNTESTED DRAFTS awaiting their first CI run. Items 5-7 NOT STARTED. A non-gating per-module axiom audit step now exists in the drafts job. Receipts will come only from lean-verify runs in this repository.

2026-12-18 update: PrimitiveGaussSum rewritten against the Mathlib v4.32.0 source (Field-only lemma removed; root-level gaussSum_mulShift_of_isPrimitive used). New module FullSum (complete additive sum over Z/n). GPT's note: PrimePowerFibres three-lift statement needs j>=2 (at j=1 the reduction to modulus 1 has two unit lifts); not yet stated in Lean. RamanujanSum route: R_{3^j}(c)=3^j 1[3^j|c]-3^{j-1} 1[3^{j-1}|c], by subtracting multiples of 3 from the full sum; the subtraction reindexing is not yet written. |G|^2=N: Prop only.
