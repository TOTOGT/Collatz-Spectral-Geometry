# Trailing-even law of slope-test survivors: exact formula and stochastic dominance (2026-12-18)

Provenance: the statements and the proof sketches below arrived in a pasted message (author not identified) on 2026-12-18. They were not accepted on trust. Claude re-derived both proofs and ran exact-integer checks; the results are recorded here. Status: hand-proved elementary combinatorics, numerically cross-checked. No Lean. No novelty claim. No certificate changes. Kernel-verified count 0.

Setup. A(n,j) = number of binary words of length n with j odd letters such that 43 k_i > 27 i for every prefix i = 1..n (k_i = odd count in the first i letters; A(0,0) = 1). E = number of trailing even letters.

## T1 (exact law)
For k >= 1 and 43k > 27L: Pr(E = e | L, k, survival) = A(L-e-1, k-1) / A(L, k).
Proof (re-derived). Every word with k >= 1 odds is uniquely v 1 0^e with |v| = L-e-1 and k-1 odds in v. The prefixes of v must satisfy the test. The prefixes ending inside the appended segment have odd count k and length i <= L, and 43k > 27L >= 27 i, so they satisfy it automatically (the tightest is i = L). Hence the surviving words with E = e are in bijection with the surviving v of that length and weight. Note the hypothesis 43k > 27L is needed and is exactly feasibility of the whole word. QED.
Checks: brute force over all words, L <= 18, all feasible k (72 cases): 0 mismatches. At L=460, k=291: E=0..5 survivors 53.1752, 26.0139, 11.8763, 5.1987, 2.2064, 0.9140 percent; all words 63.2609, 23.2921, 8.5438, 3.1221, 1.1366, 0.4122; mean E 0.828508 against 0.578767 (ratio 1.4315). These match the earlier DP (terminal_mechanism.log).

## T2 (stochastic dominance)
For every feasible (L,k) and every e >= 0: Pr(E >= e | survival) >= Pr(E >= e).
Proof (re-derived, the coupling in the message is correct). Take X uniform among k-subsets of L slots (odd positions). Let X' be obtained by relocating the m odds of X lying in the last e slots to uniformly random vacant slots among the first L-e. X' is uniform among k-subsets of the first L-e slots (the survivors in the first L-e are a uniform subset, and adding m uniform vacant slots keeps uniformity), i.e. X' has the law of X conditioned on E >= e. Moving an odd to an earlier slot never decreases any prefix odd count, and survival is monotone in the prefix counts, so surv(X) implies surv(X'). Hence Pr(surv | E >= e) = Pr(surv(X')) >= Pr(surv(X)) = Pr(surv). Bayes gives Pr(E >= e | surv) = Pr(surv | E >= e) Pr(E >= e) / Pr(surv) >= Pr(E >= e). QED.
Checks: exact rational arithmetic, L <= 140, all feasible k, all e: 67,685 comparisons, 0 violations.

## What this does and does not establish
- It proves that survival shifts mass toward longer trailing even runs (the front-loading direction), for every feasible (L,k). Hypothesis C1 of the 2026-12-18 note is therefore proved in its dominance form and is no longer a conjecture in that form.
- It does NOT prove the size of the terminal-residue bias, nor its parity part. The a=1 bias is |Pr_S(E even) - Pr_A(E even)|, a statement about parity of E, and dominance of the tail probabilities does not by itself determine the parity of E. Exact formula T1 does determine it for each (L,k) (it is computed from A), but no closed asymptotic form is derived.
- Still open: the slack-dependent profile (0.051 to 0.074) as a function of 43kmin - 27L; the a >= 2 patterns (T1 generalises to the last a odd gaps by the same decomposition, not written out); the connected nodal domains; any use in the inverse-tree counting bound.

Reproduce: python3 -I trailing_even_theorem_check.py (log in trailing_even_theorem_check.log).
