# Cubic cancellation theorem: independent audit and extensions (2026-12-19)

Status: the proof below was re-derived line by line here after the relayed GPT sketch; it is a hand proof, NOT Lean-checked, not independently reviewed by a human. Supplementary computation: collatz_cubic_cancellation_checks.py and its log. No priority claim. Nothing here says that an individual Collatz trajectory converges.

Setting. Z/3^a, u = 2^-1, zeta = e(1/3^a), Q_c f(x) = f(ux) + f(u(3x+c)). Q_c chi_k = chi_{uk} + zeta^{c u k} chi_{3uk}. L_a = 2*3^(a-1) = ord_{3^a}(2). V_j = functions of x mod 3^j. Q_c preserves V_j and the constants (Q 1 = 2*1), so it acts on the quotient V/C.

## Theorem T (3 does not divide c)
For every a >= 1: Q_c^{L_a} f - f is a constant function for every f on Z/3^a. Hence (Q - 2I)(Q^{L_a} - I) = 0.

## Proof (audit of the relayed sketch; every step checked)
Write m = L_{a-1}, so L_a = 3m. Induct on a; work in V/C.

Base a = 1. The two nonconstant frequencies k = 1, 2 satisfy u = 2 mod 3. Q chi_k = chi_{2k} + zeta^{2ck} chi_0, so Q^2 chi_k = Q chi_{2k} + zeta^{2ck} 2 chi_0 = chi_k + constant. (This base case holds for every c.)

Step. Assume Q^m = I on V_{a-1}/C. Frequencies of level < a lie in V_{a-1} (their characters depend on x mod 3^{a-1}), and for those Q^{3m} = (Q^m)^3 = I on V/C. It remains to treat a primitive frequency k (3 does not divide k).

(i) Path expansion. Q chi_kappa = A chi_kappa + B chi_kappa with A chi_kappa = chi_{u kappa} (frequency preserving up to the permutation) and B chi_kappa = zeta^{c u kappa} chi_{3u kappa} (frequency lowering, lands in V_{a-1}). The path with no B in 3m steps gives A^{3m} chi_k = chi_{u^{3m} k} = chi_k since u^{3m} = 1. Every other path has a first B at step r+1 for a unique r in [0, 3m-1]; it contributes zeta^{c u^{r+1} k} Q^{3m-r-1} chi_{3 u^{r+1} k}, with the tail Q^{3m-r-1} the full operator.

(ii) The three lifts. Since 2 has order 3m mod 3^a and m mod 3^{a-1}, u^m = 1 + 3^{a-1} eps with eps not divisible by 3 (if eps were divisible by 3 the order mod 3^a would be m). For a >= 2, 3^{2(a-1)} = 0 mod 3^a, so u^{mt} = 1 + t 3^{a-1} eps. Write r = r0 + m t, r0 in [0, m), t in {0,1,2}. The three frequencies u^r k = u^{r0} k (1 + t 3^{a-1} eps) are distinct mod 3^a (k is a unit) and are the three lifts of one frequency mod 3^{a-1}; they exhaust the fibre.

(iii) Cancellation. The phase is zeta^{c u^{r+1} k} = zeta^{c u^{r0+1} k} * omega^{eta t}, omega = e(1/3), eta = c eps u^{r0+1} k mod 3. Because 3 does not divide c, eps, u or k, eta is nonzero mod 3. The target frequency 3 u^{r+1} k = 3 u^{r0+1} k (1 + t 3^{a-1} eps) = 3 u^{r0+1} k mod 3^a does not depend on t. The tail length is 3m - r - 1 = (3m - r0 - 1) - m t. The target character lies in V_{a-1}, so by the induction hypothesis Q^m = I on V_{a-1}/C and the three tails agree modulo constants. The sum over t of the contributions is therefore (common term) * (1 + omega^eta + omega^{2 eta}) = 0 in V/C.

(iv) Conclusion: Q^{3m} chi_k = chi_k in V/C, so Q^{L_a} = I on V_a/C. Since Q multiplies constants by 2, (Q - 2)(Q^{L_a} - I) f = (Q - 2)(constant) = 0. QED.

Where 3 | c the phase exponent eta is 0 and the three terms add to 3 instead of 0; the proof breaks and the statement fails (below).

## Consequences (all follow from T)
1. x^{L} - 1 has distinct roots and 2 is not a root of unity, so Q is diagonalizable: no Jordan blocks, geometric = algebraic multiplicity.
2. Minimal polynomial is exactly (x - 2)(x^{L_a} - 1): it divides this, and every root occurs as an eigenvalue (level a contributes all L_a-th roots of unity, constants give 2); for a diagonalizable operator the minimal polynomial is the product over distinct eigenvalues.
3. Exact rescaled periodicity. Q^L f = f + kappa(f)*1. For the centred g_n = P^n f - mu(f)1 we have mu(g_n) = 0 and mu(P^L g) = mu(g), so kappa(g_n) = 0 and P^L g_n = 2^{-L} g_n. Hence P^{n+L} - Pi = 2^{-L}(P^n - Pi) for every n >= 0, where Pi f = mu(f) 1. Numerically checked at a=2: error 9e-17 for c=1.
4. The polynomial factor n^{a-1} in the path-count bound can be removed: |P^n f - mu(f)1|_inf <= C_a 2^{-n}|f|, the constant C_a being the norm of the centred period-L evolution (grows with a, see log E of the earlier note: 2, 4.2, 13, 64, 578, 2.5e3).

## Additive constants (Priority C)
Computation (mod 2^61 - 1, random f, a = 1..6): Q_c^{L} f - f constant for c in {1, -1, 2, 4, 5, 7} at every a; for c in {3, 6, 9, -3} true at a = 1 and FALSE for a = 2..6. Exact Jordan structure over F_p, a = 2, 3: no Jordan block for c = 1, 2. For c = 3 and 6: at a = 2 each of eigenvalues 1/2 and -1/2 (algebraic multiplicity 2) has one Jordan block of size 2; at a = 3 (multiplicity 3) one block of size 2 plus one of size 1. For c = 9, a = 3: eigenvalues 1/2 and -1/2 carry a single Jordan block of size 3, and the two eigenvalues of order 3 and 6 (multiplicity 2) carry blocks of size 2. This explains the 1e-9 to 1e-6 discrepancies seen earlier in the eigenvalue multiset comparison: they are the eigenvalue sensitivity of a defective matrix, not an arithmetic error. When 3 | c the multiples of 3 are a closed set under both branches, so the chain is reducible. Rank computed modulo a large prime; characteristic-0 confirmation and a proof for 3 | c are open. Even c is not an integer shortcut map (3x + c odd for odd x); the operator P_c is still defined formally on Z/3^a.

## Stationary measure (Priority B)
Proved by hand: (a) Units mod 3^a are closed under both branches: u x and u(3x+c) are units when x is a unit and 3 does not divide c (for c=1: 3x+1 = 1 mod 3). (b) A multiple of 3 stays a multiple of 3 under x -> ux and leaves to the units under x -> u(3x+1); so with probability 1/2 per step it leaves and never returns: the multiples of 3 are transient. (c) Eigenvalue 1 is simple (D3), so the stationary measure mu is unique; hence there is exactly one recurrent class, contained in the units. (d) Fourier coefficients: mu-hat(k) = mu(chi_k) satisfy m_k = (1/2) m_{uk} + (1/2) zeta^{uk} m_{3uk}, and iterating along the 2-orbit of k (length ell), m_k = (1 - 2^{-ell})^{-1} sum_{r=1}^{ell} 2^{-r} zeta^{u^r k} m_{3 u^r k}, with m_0 = 1 and the right side involving only lower levels. This determines mu exactly, level by level, with consistent marginals across a. Numerical check a = 1..6: max error 7e-14 between the eigenvector and the recursion, mu is zero on all multiples of 3, and its support is exactly the units. Units mutually reachable: checked by graph search for a = 1..6; a general proof that the units form ONE communicating class is not written (uniqueness of the recurrent class follows from simplicity of eigenvalue 1 as in (c), but that the class is all units is a separate statement).

## Odd primes (extension, proof sketch, not checked line by line)
For T1 x = (px + 1)/2 on Z/p^a, the same argument works with p lifts in place of 3 and the cancellation sum_{t=0}^{p-1} omega_p^{eta t} = 0, provided: p does not divide c; the order of 2 grows by exactly the factor p at each step, i.e. 2^{ord_p(2)} is not 1 mod p^2 (p is not a base-2 Wieferich prime; 1093 and 3511 are the only known ones); and the base case at level 1 (every B step lands on a constant). Exceptional levels: if 2^{ord} = 1 mod p^2, then u^m = 1 mod p^a, the p lifts are not generated by u^m, and the cancellation is not available. The primes 3, 5, 7, 11, 13, 17, 31 are not exceptional, and the computational test passes for them (log E of the earlier note). The full identity for general p is not claimed proved; the sketch above must be written out.

## Adversarial control (mandatory)
Diagonalizability and exact periodicity do not distinguish 3x + 1 from 3x - 1: both have 3 not dividing c, both satisfy Theorem T, and both have the same spectrum. 3x - 1 has the nontrivial cycles {5,7,10} and {17,25,...,136}. Any proposed convergence argument must use something beyond T.
