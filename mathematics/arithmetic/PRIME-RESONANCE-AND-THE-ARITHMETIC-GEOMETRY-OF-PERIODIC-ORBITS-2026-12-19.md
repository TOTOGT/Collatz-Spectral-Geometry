# Prime Resonance and the Arithmetic Geometry of Periodic Orbits (Phase V)

Status: hand derivations plus exact computation (`experiments/phase_v_prime_resonance.py`, log beside it). Lean files in `lean/PhaseV/` are UNTESTED drafts; no kernel run exists. No independent review. No claim of progress on the Collatz conjecture. This chapter concerns individual parity-word matrices and is separate from the averaged-operator results (cubic cancellation, Jordan obstruction for 3 | c).

Setting. For odd b: x even -> x/2, x odd -> (3x+b)/2. b=1 is Collatz, b=-1 the 3x-1 control, b=3 the 3x+3 control. A word w in {0,1}^n has k ones (odd steps). Letters are applied in the order written.

## 1. Matrices and the exact C_w (derivation, line by line)
1. Write x as the pair (x,1). Odd letter: (x,1) -> (3x+b, 2); even letter: (x,1) -> (x, 2). Dividing by the second coordinate gives the map. So M_1 = [[3,b],[0,2]], M_0 = [[1,0],[0,2]].
2. For a word w = a_1...a_n, M_w = M_{a_n} ... M_{a_1}. Induction: suppose M_w = [[3^k, C],[0, 2^n]].
3. Append letter 1: M_1 M_w = [[3^{k+1}, 3C + b 2^n],[0, 2^{n+1}]]. Append letter 0: M_0 M_w = [[3^k, C],[0, 2^{n+1}]]. Hence C_{w1} = 3 C_w + b 2^n, C_{w0} = C_w, C_empty = 0.
4. Unrolling: C_w = b * sum over odd positions j (1-indexed) of 3^{(number of ones after j)} 2^{j-1}. Example 11100, b=1: 9+6+4 = 19, M = [[27,19],[0,32]], T_w(x) = (27x+19)/32. Checked for b = 1,-1,3,5, all words n <= 12 (recurrence = closed form = matrix product).

## 2. Cycle closure
5. T_w(x) = (3^k x + C_w)/2^n. A fixed point satisfies (2^n - 3^k) x = C_w. Write D_w = 2^n - 3^k. D_w = 0 only for n=k=0.
6. Projective reading: (x,1) is mapped to (3^k x + C, 2^n), so x is fixed iff (x,1) is an eigenvector of M_w for the eigenvalue 2^n. The other eigenvalue is 3^k.
7. D_w and 6: for n>=1, k>=1, D_w is coprime to 6 (2^n even, 3^k divisible by 3 and 2^n not; checked 1<=n,k<=39), so only primes p >= 5 can divide D_w. If k=0 then D=2^n-1, C=0, x=0.
8. If D_w > 0 and C_w > 0 (b=1), any fixed point is positive. If D_w < 0 the fixed point is negative.

## 3. Admissibility is automatic (new lemma, hand proof)
Lemma A. Let D_w x = C_w with x an integer. Then every intermediate value of the word is an integer and each letter matches the parity of the value it is applied to; so x is a genuine periodic point of the integer map with exactly this word.
Proof. Let y_0 = x and y_{i+1} = g_{a_{i+1}}(y_i) (affine, over Z[1/2]). y_n = x. Suppose some y_i is an integer with parity different from its letter (letter 1 on an even integer, or letter 0 on an odd integer). Then y_{i+1} = (3y_i+b)/2 with 3y_i+b odd, or y_i/2 with y_i odd: in both cases v_2(y_{i+1}) = -1. If v_2(y) = -m < 0: letter 0 gives v_2 = -(m+1); letter 1 gives 3y+b = (3u + b 2^m)/2^m with u odd, 3u + b 2^m odd (b odd, m>=1), so v_2(3y+b) = -m and v_2(y') = -(m+1). So the valuation never rises again and y_n = x cannot be an integer. Contradiction. So no mismatch occurs, and all y_i are integers. QED. Checked: for every word n <= 18 and b=1,-1,3 with D|C (83 words each), the orbit of C/D follows the word and returns (0 failures).
Consequence: for D_w != 0, "a word w is realised by an integer periodic point" is exactly "D_w divides C_w". No separate parity test is needed.

## 4. Prime resonance (restatement, not a stronger test)
9. Let p | D_w be prime. Then 3^k = 2^n mod p, and M_w = [[l, C],[0, l]] mod p with l = 2^n.
10. If p does not divide C_w this is a nontrivial Jordan block (M - l I nonzero, nilpotent, rank 1); (1,0) is its only eigenline, so the finite eigenvector (x,1) required in item 6 does not exist mod p, hence no integer fixed point. If p | C_w the matrix is scalar mod p and passes the test at p.
11. Theorem (obstruction): p | D_w and p does not divide C_w implies D_w does not divide C_w, hence no integer cycle for w.
12. Prime-power form: D_w | C_w iff v_p(C_w) >= v_p(D_w) for every prime p. This is the same statement as divisibility, not a strengthening. The Jordan language reorganises the test; it adds no new exclusion power. (Wording in the incoming note called it "stronger"; it is equivalent.)
13. Example 11100: D=5, C=19, mod 5 matrix [[2,4],[0,2]], no integer cycle.

## 5. Rotation
14. Rotating w = a w' to w' a (first letter moved to the end) gives C' with 2C' = C (a=0) and 2C' = 3C + bD (a=1). Proof: T_{rot} composed with a equals a composed with T_w as affine maps with the same multiplier, so fixed points correspond: x' = g_a(x), i.e. C'/D = g_a(C/D). Verified by computation for b = 1,-1,3, n <= 14.
15. Since gcd(D,6)=1 for n,k>=1: D | C iff D | C' (a=0: D | 2C' iff D | C'; a=1: D | C iff D | 3C iff D | 2C' - bD = 2C'... both directions by coprimality). So the divisibility test is rotation invariant, with no appeal to Lemma A. Zero failures in the check.

## 6. What this does and does not say about the conjecture
- Non-primitive words repeat the trivial cycle: (01)^m has D = 4^m - 3^m, C = ..., x = 1. So the research question must be restricted to primitive words. The fixed-weight enumeration (b=1, D>0, n <= 18, 95 (n,k) windows) finds 14 words with D | C: all are the two rotations of (01)^m (n=2k, k=3..9).
- Primitive-word enumeration to n <= 22, all k: b=1 gives only {1,2} (word 01) and the negative cycles {-1}, {-5,-7,-10}, {-17,...,-136}; b=-1 gives {1}, {5,7,10}, {17,25,...,136} and negatives; b=3 gives {3,6} and negatives. Controls recovered.
- Existence of an obstructing prime for every primitive word with D>0 other than the trivial one is equivalent to the absence of nontrivial positive cycles (an open problem: known only up to large but finite lengths in the literature, not restated here). The b=-1 control shows any argument must use b=1 specifically: for b=-1 the same machinery admits genuine positive cycles. No such argument is given here.
- The earlier averaged-operator spectra are conjugate for b and -b (unit -1), so spectra and Jordan structure cannot separate them; the word-matrix approach separates them only through positivity of C_w and D_w.

## 7. Arithmetic zero sets (computed, no theorem)
Fixed-weight words (n,k), 2^n > 3^k, graph = swap one odd and one even position (Johnson graph). Zero set N_q = {w : q | C_w}.
- Densities of single-prime-power zero sets (73 sets of size >= 20, q >= 5): mean observed/(1/q) ratio 1.34 (not uniform: small primes bias).
- Words with D | C vs uniform expectation N/D summed over windows: observed 14, expected 22.4. Observed sets are all trivial-cycle rotations.
- Connectedness: components of N_q far exceed random subsets of the same size: (14,8), q=11: 42 components vs random-subset null mean 4.0; (18,11), q=11: 10 vs 3.1. Only three windows, 20 random relabellings each; this is a descriptive finding. A plausible reason is that a swap changes C by a specific nonzero residue, so neighbours rarely stay in N_q; this is not proved.
- Not done: Fourier energy, correlation between different prime constraints, any uniform bound on simultaneous intersections (items 10 partly, 12, 13 of the directive are OPEN).

## 8. Literature (checked and unchecked)
- Halbeisen and Hungerbuhler, "Optimal Bounds for the Length of Rational Collatz Cycles" (fetched; year and venue not shown on the fetched copy): its Lemma 2 (credited by them to Lagarias) gives x_0 = phi(s)/(2^l - 3^n) with phi(s) = sum s_j 3^{...} 2^{j-1}: this is the same C_w and the same cycle equation as items 4-5. They also give a gcd identity (Lemma 9) between phi and 2^l - 3^n. They do not cite Bohm-Sontacchi. No explicit divisibility theorem was found there.
- Bohm and Sontacchi (1978) is the standard source for the cycle equation; not fetched or verified in this session; cited from memory, treat as unverified.
- Lemma A (automatic admissibility) is elementary; I did not check whether it appears in the literature; no novelty claim.
