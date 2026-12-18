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


## 7. Correction (2026-12-18) and the complete cyclotomic Jordan decomposition

Correction. Section 4 above says there is one nontrivial block, at the eigenvalues +-1 only. That was read from a computation that only looked at lambda = +-1. The full computation below shows nontrivial blocks at other roots of unity as soon as v_3(c) >= 2. Section 4 is kept as written (historical record) and is superseded by this section.

Method (`experiments/jordan_cyclotomic_decomposition.py`, log beside it). Q is an integer matrix. Its characteristic polynomial factors over Q as (x-2) times the cyclotomic polynomials Phi_d, d | 2*3^(a-1) (every divisor is 3^i or 2*3^i). For each irreducible factor g, n_k = dim ker g(Q)^k is computed exactly (Bareiss rank over the integers); the number of g-blocks of size >= k is (n_k - n_{k-1}) / deg g. This is the rational Jordan decomposition: a Phi_d-block of size s corresponds to s equal-size Jordan blocks over Q-bar at each primitive d-th root of unity.

Exact results, a <= 4 (all verified decompositions sum to dimension 3^a):
- 3 does not divide c: no nontrivial block anywhere (diagonalizable, as cubic cancellation says).
- c = 3 (v=1): a nontrivial block of size 2 at Phi_1 and Phi_2 only (a=2,3,4; remaining blocks size 1).
- c = 9 (v=2): size 2 at a=2; size 3 at Phi_1,Phi_2 and size 2 at Phi_3,Phi_6 for a=3; a=4: [3,1] at Phi_1,Phi_2 and [2,1] at Phi_3,Phi_6.
- c = 27 (v=3): a=4: [4] at Phi_1,Phi_2; [3] at Phi_3,Phi_6; [2] at Phi_9,Phi_18.
- The eigenvalue 2 (factor x-2) is always a simple block.

Conjecture (CONJECTURE_OPEN; exact data only): let v = v_3(c), with v = a if 3^a divides c. For each level i = 0..a-1 the factors Phi_{3^i} and Phi_{2*3^i} each have exactly one Jordan block of size s_i = max(1, min(v+1, a) - i) and all their other blocks have size 1. Equivalently the minimal polynomial of Q is (x-2) * product over i of Phi_{3^i}^{s_i} Phi_{2*3^i}^{s_i}. Checked against 23 (a, c) cases, a in {2,3,4}, including c = 0, 81, negative c (`experiments/jordan_cyclotomic_formula_check.py`, 0 mismatches). It is NOT proved. What is proved (section 2, 3): for 3 | c and a >= 2 the block at Phi_1 has size at least 2.

Meaning. Cubic cancellation says the three lifted terms cancel (1 + w + w^2 = 0), so all blocks have size 1. When 3^v divides c the cancellation fails for v levels of the 3-adic filtration at once, and the conjectured block size at level i falls by one per level, a staircase in (v, i, a).
