# Lean plan: Ramanujan sums and the Jordan classification (NOT STARTED; no Lean written, nothing compiled)

Order and statements (finite sums over ZMod, Complex.exp; hypotheses explicit):
1. CharacterOrthogonality: for a Dirichlet/multiplicative character theta of (ZMod n)^x, sum over units of theta = card if theta=1, else 0. (Check Mathlib's MulChar sum lemmas before writing.)
2. PrimePowerFibres: sums over units mod 3^j split along the fibres of reduction mod 3^{j-1}: three lifts; a function constant on each fibre sums to 3 times the reduced sum; an additive character with 3 not dividing the frequency sums to 0 over the three lifts.
3. RamanujanSum: c_{3^j}(n) = phi(3^j) (3^j | n), -3^{j-1} (3^{j-1} || n), 0 otherwise.
4. PrimitiveGaussSum: for primitive chi mod 3^d: G(t)=0 for 3|t, G(t)=conj(chi)(t)G(1) for units, |G(1)|^2=3^d (Parseval for the finite Fourier transform).
5. ConductorSelection: the selection rule for S_j(theta,c) (cases A and B above).
6. ResonantChain: a weighted lowering chain with link l->l-1 nonzero iff l<=m has Jordan type one block of size (m-l0+1) plus size-1 blocks. Pure linear algebra.
7. JordanClassification: assembles the Riesz-projector argument; depends on the corrected proof of steps 12-17, which is under correction.
Odd primes: develop the selection rule (items 1-5 with p in place of 3) separately; the Jordan classification for odd primes stays an open mathematical problem and gets no Lean target until it is solved on paper.
Status: item 1 has an UNTESTED DRAFT (lean/RamanujanJordan/CharacterOrthogonality.lean, wrappers over Mathlib, first CI run pending); items 2-7 NOT STARTED. Receipts will come only from lean-verify runs in this repository.
