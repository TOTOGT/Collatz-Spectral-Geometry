# Joint 2-adic / 5-adic investigation: findings (2026-12-14)

Status: computation plus elementary proofs. Not Lean-verified. No novelty claim (nothing searched in the literature; these are elementary modular facts). Negative findings are the main result. Scripts: nodal_mod5_investigation.py, nodal_followup.py, mod5_gateway_check.py (logs alongside).

## 1. Transition matrix, independent check
Reproduced exactly from scratch (own sieve): 78,495 primes in [7,10^6], rows identical to the reported table. It matches the closed-form prediction: for odd n, P(v2(3n+1)=t)=2^-t, and the successor node is (3a+1)*2^-t mod 5 with period 4 in t, giving rows with probabilities 8/15, 4/15, 2/15, 1/15 in a fixed permutation (chi-square 0.0 to 1.0 on 3 degrees of freedom for every row). The whole matrix is therefore a consequence of the geometric law of v2 and CRT, not an independent phenomenon.

## 2. Gateway through 5^k
n = -3^{-1} (mod 5^k) iff 5^k | S(n), residues 3, 8, 83, 208, 2083, 5208 for k=1..6, verified; natural density exactly 5^-k among odd n (checked on a full period). Predecessors of every multiple of 5 are in node 3 (verified). From node 0 the next node is 3 with probability 8/15 (observed 5332/10000 = 0.533), 4 with 4/15, 2 with 2/15, 1 with 1/15, never 0.

## 3. Primes vs composites
Prime rows and composite rows (odd composites 9..10^6) both match the same theoretical rows (chi-square at most 1.0). No difference detected between prime and composite starting values beyond the expected node-0 row, which is empty for primes > 5. Negative result: primality does not change the mod-5 transition law.

## 4. Cross-classification with the survivor parity words (slope test, length 18)
Elementary proof and exact check. On residues mod 5 the shortcut map acts as x -> 3x (even input) and x -> 4x+3 (odd input); both are bijections of Z/5. Given a parity word, the mod-5 trajectory is therefore determined by the starting residue a, and the five starting residues follow five distinct, never-merging paths. By CRT every (word, a) pair is realised by integers (verified on 200 words x 5). Consequences, all verified: (i) for every word, exactly one of the five starting classes is at node 3 at each step, so the average gateway visits per start is exactly 1/5 per step and exactly L in total over the five classes; (ii) the mean number of node-3 visits in the first 18 steps is 3.6 = 18/5 for every odd count k from 12 to 17. So residue labels cannot eliminate or reweight parity words, as anticipated.

## 5. Does mod 5 strengthen the reciprocal-weight certificates?
No, by the argument above: the non-arrival bound (2^b 6^k >= 2^D) holds for all starting residues, so each word's lifts split into five equal classes (up to boundary effects at shell ends) and all five are counted already. A residue label can only remove starts (lowering the certified sum) or leave it unchanged. The only mod-5 necessary condition for reaching 1 that I found: the last odd value before 1 has the form (4^k-1)/3, which lies in node 0 or node 1 (alternating); this constrains only the final step and does not give a non-arrival criterion for a whole trajectory. Negative finding preserved.

## 6. Empirical dynamics along real trajectories (exploratory, not proofs)
- Visit frequencies along S-trajectories from random odd starts in [1e8,1e9): nodes 0..4 visited 0.205, 0.198, 0.204, 0.203, 0.191: near uniform.
- Return time to node 3: 2 steps with frequency 0.53, which is exactly the row-0 probability 8/15 of the chain (node 3 -> node 0 -> node 3). This is a Markov-chain consequence, not an independent constraint.
- Growth by node: with all steps included, mean log2 change per S-step by node was -0.53 (node 0), -0.34, -0.40, -0.44, -0.32. The node-0 excess is an end-of-trajectory artefact (the final step into 1 comes from node 0 or 1 and has large drop). After trimming the last 12 steps per trajectory, node means are -0.333, -0.329, -0.312, -0.309, -0.286 with standard error about 0.002, so a small residual node dependence (at most 0.05 bits per step) remains; I have no explanation and did not pursue it. These means exceed the naive value log2 3 - 2 = -0.415 because of trajectory selection; this was not analysed.
- Correlation between gateway visit fraction and total stopping time: 0.095 over odd n < 10^6 using whole trajectories (confounded by trajectory length), 0.010 using a fixed 30-step window on random starts in [1e9,1e10). No usable signal.

## Conclusion on the control question
Nodal geometry mod 5 adds no constraint on parity words (CRT plus the bijection argument), does not strengthen the certificates, and mod-5 dynamics along trajectories is explained by the 2-adic law of v2. Whether a stronger constraint arises from linkages beyond the first step (multi-step 2-adic and 5-adic joint evolution of exceptional trajectories) remains open and untested. The Z/2^a x Z/5^b state space is not closed because v2 is unbounded, as in the modulo-12 obstruction. Proposed next tests only if desired: higher moduli 5^k with valuation tracked, or primes other than 5.
