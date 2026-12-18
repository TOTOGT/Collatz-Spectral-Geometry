# Jordan obstruction (3 | c) and the units class, complementary to cubic cancellation

Status: hand proofs, characteristic 0. Exact finite checks reproduced in `experiments/jordan_exact_rational_eigenvalues.py` and in the verification line below. Lean: draft only, NOT compiled (`lean/Collatz/JordanWitness.lean`). No independent review. No claim about the Collatz conjecture.

Setting. Q f(x) = f(u x) + f(u(3x+c)) on Z/3^a, u = 2^{-1}. Q = 2P.

## 1. Statement

Theorem J (Jordan obstruction). If 3 | c and a >= 2, Q is not diagonalizable over C.

Theorem C (cubic cancellation, previous chapter). If 3 does not divide c, Q is diagonalizable for every a.

Together: the two operators for c=1 and c=3 have the same eigenvalues {2, e(k)/... } (spectrum is independent of c), yet differ in Jordan structure. Equal spectra do not imply equal dynamics of the iterates P^n.

## 2. Proof for 3 || c (witness supplied by an AI collaborator, audited independently by hand and exactly)

Work on Z/9; lift to Z/3^a by pullback (functions of x mod 9 form a Q-invariant subspace; a restriction of a diagonalizable operator to an invariant subspace is diagonalizable, so a Jordan block inside it is a Jordan block of Q).
Put g = 1_{x = 0 mod 9}, w = (Q-I) g, v = 1_{3 does not divide x}.
Computation (3 || c): w = (Q-I)g = 1_{x = -c/3 mod 3}; (Q+I)w = v; Qv = v (checked exactly below).
Let y = (Q+I) g. Then (Q-I) y = (Q^2 - I) g = v (nonzero) and (Q-I) v = 0. So y is a generalized eigenvector of rank 2 for the eigenvalue 1: (Q-I)^2 y = 0, (Q-I) y != 0. A diagonalizable operator has no such vector. QED.
Verified exactly (integer arithmetic) for c = 3, 6, 12, -3: (Q-I)(Q+I)g = v and Qv = v.

## 3. Extension to 9 | c (new here)

Put z = 1_{x in {3,6} mod 9}, v as above. Then (Q-I) z = v and (Q-I) v = 0 for every c divisible by 9. Hence z is a rank-2 generalized eigenvector at 1 and Q is not diagonalizable for a >= 2. Verified exactly for c = 0, 9, 18, 27. (For c divisible by 9, z, v are nonzero, and v is an honest eigenvector since Qv = v.)
So the obstruction holds for every c with 3 | c, including c = 0.

## 4. Size of the Jordan blocks (exact data, conjecture)

Exact rational ranks of (Q - lambda)^k at lambda = +-1 (a <= 4): one nontrivial block of size min(v_3(c)+1, a), all other blocks size 1. Data: c = 3, 6, -3 give size 2 for a = 2, 3, 4; c = 9 gives 2, 3, 3; c = 27 gives 2, 3 (a = 2, 3). c = 1, 2 give none. This size formula is CONJECTURAL: it is read from a <= 4 exact computations and has no proof.

## 5. Units class (proof of what was marked "checked a<=6, proof open")

Claim. For c arbitrary, restrict the even branch alone: x -> u x. Since 2 is a primitive root modulo 3^a (2 generates (Z/3^a)^*; true because 2 is a primitive root mod 9), multiplication by u runs through all units in one cycle. Both branches preserve units when 3 does not divide c? Even branch: unit -> unit. Odd branch x -> u(3x+c): maps units to units iff 3 does not divide c. Hence for 3 does not divide c the units are closed and communicate (the even branch alone is a single cycle through them), so they form one closed communicating class. A multiple of 3 enters the units via the odd branch with probability 1/2 (3x+c is a unit when 3 does not divide c, giving a unit) and never returns, so all non-units are transient. QED (hand). The earlier computational check a <= 6 is superseded by this proof.
Caveat: for 3 | c the odd branch from a unit lands on a multiple of 3 and the picture changes; the units-class statement above is for 3 not dividing c and is NOT claimed for 3 | c.

## 6. Why the two theorems are complementary

Cubic cancellation: when the three lifts add as 1+w+w^2 = 0, Q^L f - f is constant, so every generalized eigenspace collapses. When 3 | c the three terms add to 3, the cancellation fails, and Theorem J exhibits the surviving Jordan vector. The condition 3 does not divide c is therefore sharp for diagonalizability at a >= 2 (the "if" by Theorem C, the "only if" by Theorem J).
