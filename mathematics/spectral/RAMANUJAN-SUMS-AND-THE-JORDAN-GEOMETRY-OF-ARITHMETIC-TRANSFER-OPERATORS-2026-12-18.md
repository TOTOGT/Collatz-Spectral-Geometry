# Ramanujan Sums and the Jordan Geometry of Arithmetic Transfer Operators

Status: HAND PROOF of the complete Jordan decomposition for the 3-adic operator, built on a proposal by GPT (multiplicative characters inside additive Fourier levels, normalised Ramanujan sums). Not independently reviewed. One classical input (Gauss sums modulo prime powers) is cited from memory and was not re-verified in this session. Not formalized in Lean. Numerical checks support each lemma. This chapter concerns the spectral classification of the operator Q below. It is separate from, and does not bear on, the Collatz conjecture.

Setting. N = 3^a, u = 2^{-1} mod N, (Qf)(x) = f(ux) + f(u(3x+c)), c in Z, b = v_3(c) (b = infinity if 3^a divides c; call m = min(b+1, a)). e(t) = exp(2 pi i t).

## Statement
Theorem (hand proof below, PROVED_INFORMAL_UNCHECKED: unreviewed, one classical input unverified here). The characteristic polynomial of Q is (x-2) * prod over d | 2*3^(a-1) of Phi_d^{a-i(d)}, where d = 3^i or 2*3^i. For each level i = 0..a-1 each of Phi_{3^i} and Phi_{2*3^i} has exactly one Jordan block of size s_i = max(1, m - i) and all its other blocks have size 1; x-2 is simple. Hence the minimal polynomial is (x-2) * prod_{i<a} (Phi_{3^i} Phi_{2*3^i})^{s_i}. Consequences: Q is diagonalizable iff 3 does not divide c (b=0, m=1, all s_i=1), which recovers cubic cancellation for p=3; for c=0 (b=infinity), s_i = a-i.
Correction to the incoming table: it omitted the level-6 column (orders 243, 486) at a=6; the formula gives 1 for c=1,...,81 and 1 for c=243 (m=6, i=5: max(1,1)=1).

## Step 1. The level structure and the cyclic part (hand, exact)
1. chi_k(x) = e(kx/N). Then Q chi_k = chi_{uk} + e(cuk/N) chi_{3uk} (substitute x -> ux and x -> u(3x+c)).
2. Level of k != 0: j = a - v_3(k) in 1..a; k = 3^{a-j} r with r a unit mod 3^j (there are phi(3^j) = 2*3^{j-1} of them). k=0 is level 0 and Q chi_0 = 2 chi_0.
3. chi_{uk} stays at level j with r -> ur mod 3^j (operator A). chi_{3uk} has level j-1 with r' = ur mod 3^{j-1} and phase e(cur/3^j) (operator B). So Q = A + B, B lowers the level by exactly one.
4. 2 is a primitive root modulo every 3^j, hence u generates (Z/3^j)^*, and A acts on each level as one cycle of length phi(3^j).

## Step 2. Multiplicative characters (hand + numerical check)
5. For a character psi of (Z/3^j)^* define phi_psi^{(j)} = sum_r conj(psi(r)) chi_{3^{a-j} r}. Then A phi_psi = psi(u) phi_psi. The vectors phi_psi^{(j)} (all levels j>=1, all psi) with chi_0 form an orthogonal basis (a node (j,psi) for each).
6. A character is determined by its value at u (u generates), so the eigenvalue lambda = psi(u) determines psi as a character of (Z/3^a)^*. The nodes of eigenvalue lambda are {(j, psi_lambda) : j >= max(1, cond(psi_lambda))}, the "tower" T_lambda.
7. Coupling. Expanding chi^{(j-1)}_{r'} in the characters of level j-1: B phi_psi^{(j)} = sum_{psi'} C(psi,psi') phi_{psi'}^{(j-1)}, with
   C(psi,psi') = psi'(u)/phi(3^{j-1}) * G_j(theta, cu),  theta = conj(psi) * psi'^{lift},  G_j(theta,n) = sum_{r unit mod 3^j} theta(r) e(nr/3^j).
   Verified against the actual matrix Q (residual of Q phi - A phi - B phi < 1e-8) for a<=5 and many c (`experiments/ramanujan_character_coupling_check.py`).

## Step 3. Selection rule and the Ramanujan sums
Classical input (Gauss sums mod prime powers; NOT re-verified here): for theta of conductor 3^f, f>=1, modulus 3^f: G_f(theta,n) = conj(theta)(n) G_f(theta,1) if 3 does not divide n, and 0 if 3 | n.
8. Lemma (reduction). For f <= j-1 split r = rho + 3^{j-1}s (rho unit mod 3^{j-1}, s mod 3): theta(r)=theta(rho), e(nr/3^j) = e(n rho/3^j) e(ns/3), and sum_s e(ns/3) = 3 if 3|n, else 0. So G_j(theta,n) = 3*[3|n]*G_{j-1}(theta, n/3). Iterating down to modulus 3^f: G_j(theta,n) is nonzero iff v_3(n) = j-f (f>=1), then of absolute value 3^{j-f} 3^{f/2}.
9. Lemma (trivial theta, f=0). G_j(1,n) is the Ramanujan sum c_{3^j}(n) = phi(3^j) if 3^j | n; -3^{j-1} if 3^{j-1} || n; 0 if 3^{j-1} does not divide n. With n = cu, v_3(n) = b: normalised R_j(c) = c_{3^j}(c)/phi(3^j) = 1 (j<=b), -1/2 (j=b+1), 0 (j>b+1). GPT's formula, correct (also for c=0: all 1).
10. Selection rule (conductor filtration). C(psi,psi') != 0 iff either f(theta)=0 and j <= b+1, or f(theta) >= 1 and f(theta) = j - b. In particular the conductor of an allowed theta at level j is j-b (for j > b) and strictly increases with j.
11. Equal-eigenvalue coefficient. If theta is trivial (psi' = psi), the characters cancel: C = psi(u)/phi(3^{j-1}) * c_{3^j}(cu) = 3 psi(u) R_j(c) for j >= 2. This is exactly proportional to the normalised Ramanujan sum, for EVERY psi of conductor at most 3^{j-1} (not only the trivial character).
Steps 10-11 were checked on all pairs for a in {3,4,5} and 26 values of c (about 60000 pairs, 0 mismatches).

## Step 4. Indirect paths cannot restore resonance (the conductor argument)
12. Resolvent. Q = A + B with B strictly lowering, so (z-Q)^{-1} = sum_{n<a} R_A (B R_A)^n, R_A=(z-A)^{-1}. Its matrix element between nodes is a finite sum over paths of lowering couplings; a path from (j0,psi) with steps theta_t ends at (j1, psi * prod theta_t).
13. A path can end in the same tower T_lambda (same eigenvalue) only if prod theta_t = 1 as characters of (Z/3^a)^*.
14. Along a path the levels are distinct, so by step 10 the nontrivial theta_t have distinct conductors. The conductor of a product of characters of 3-power conductor, one of whose conductors is strictly larger than all others, equals that maximum (the top character is nontrivial on 1+3^{f-1}Z, the others are trivial there). So prod theta_t = 1 forces every theta_t = 1: a path that returns to the tower stays inside the tower and takes consecutive levels. This proves or settles the question GPT left open: indirect paths through other eigenspaces CANNOT restore a resonant coupling, for every b.

## Step 5. From paths to the Jordan type
15. Let P be the Riesz projector at lambda and D = (Q-lambda)P (nilpotent on K = range P, dim K = |T_lambda|). P e_n = e_n + (terms at lower levels), so the vectors k_n = P e_n, n in T_lambda, are independent and form a basis of K.
16. D k_n = P (Q-lambda) e_n = sum_theta C P e_{n'_theta} with n'_theta the lowered nodes. For n' outside T_lambda the components of P e_{n'} on T_lambda are path sums from n' to T_lambda; by step 14 (the first step theta_1 is nontrivial with the largest conductor in the whole path to the tower) they vanish; hence P e_{n'} = 0 (it lies in K and has no component on T_lambda). Therefore D k_{(j,psi_lambda)} = 3 psi_lambda(u) R_j(c) k_{(j-1,psi_lambda)} whenever the node (j-1,psi_lambda) exists, else 0 (the case j=1 couples to the constant node, eigenvalue 2, also giving 0).
17. So D is a weighted chain on levels l0 <= l <= a with l0 = max(1, cond(psi_lambda)), with link l -> l-1 nonzero iff l <= b+1 (R_l != 0) and l-1 >= l0. Its Jordan type: one block on levels l0..min(b+1,a) = l0..m of size m-l0+1 when m >= l0, all other nodes isolated (size 1).
18. For psi_lambda of order 3^i or 2*3^i: cond = 1 for i=0 (lambda = 1 or -1, l0=1) and cond = 3^{i+1} for i>=1 (l0 = i+1). Block size m (i=0) or m-i (i>=1), which equals max(1, m-i): the formula of the theorem. In GPT's index (level j where the eigenvalue first appears) B_j = max(1, m-j+1): the same formula.

## What is and is not established
- Hand derivation steps 1-18. The Gauss sum fact in step 3 is classical but cited from memory; steps 15-16 use Riesz-projector bookkeeping that should be independently reviewed.
- Numerical corroboration: exact rational decomposition for 23 cases a<=4 (`jordan_cyclotomic_decomposition.py`); coupling formulas (`ramanujan_character_coupling_check.py`); kernel dimensions modulo two primes for a=5 (6 values of c) and part of a=6 (`jordan_modp_beyond_a4.py`, log; mod p kernels are upper bounds on true kernels, so these corroborate rather than prove).
- NOT done: formalization in Lean; the odd-prime version. For odd primes <2> is a proper subgroup of (Z/p^j)^* when 2 is not a primitive root, so the level operator has several cycles, nodes are labelled by characters of the quotient, and Ramanujan sums are replaced by Gaussian periods; the one-tower-per-eigenvalue argument of step 6 needs a different formulation. Wieferich-type levels (1093, 3511) add exceptional order growth. No claim.
