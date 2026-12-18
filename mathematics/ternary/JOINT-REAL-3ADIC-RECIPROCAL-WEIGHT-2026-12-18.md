# Joint real-size / 3-adic distribution of the inverse tree, with reciprocal weights (2026-12-18)

Status: EXPLORATORY NUMERICS. No theorem. Kernel-verified count 0. Nothing changes the 460/1209 baseline, the ten continuation certificates, the bias theorems, or BValid (not touched, so no double counting). No extrapolation beyond depth 72 is made.

## 1. What was run
joint_real_3adic.py (log joint_real_3adic.log). For every node at depth 40, 48, 56, 64, 72: depth, odd count u, lg = log2 y (float recurrence; validated against exact int64 BFS for d<=40: class counts mod 81 identical, max |lg - log2 y| 1.4e-14), residue mod 3^a. Reported on units mod 3^a: counting law mu, reciprocal-weight law nu (weights 1/y), TV(nu,mu), TV from uniform, the bias pairing Delta_a = phi <b_a, nu - mu> with b_a the L=460 survivor field, mutual information I(size bin; residue) and conditional MI given u, each against a null that shuffles residues within u-strata (keeps the residue marginal and the (u,size) structure).
Completion: all four a at depths 40, 48, 56, 64; at depth 72 only a=1,2. The depth-72 a=3,4 run was killed twice (memory/time of the permutation null on 13.7M nodes) and is NOT reported. Depth-40 conditional MI is nan (all strata under 2000 nodes).

## 2. Findings
F1 Reciprocal mass is carried by very few nodes. At depth 72 the effective sample size of the weights is 410 of 13,664,435 nodes (ESS = (sum w)^2 / sum w^2); at depths 56 to 72 essentially all reciprocal mass sits on nodes with u>=10 (the smallest values).
F2 nu is far from uniform and from mu: TV(nu,unif) = 0.004 to 0.025 (a=1), 0.038 to 0.12 (a=2), 0.11 to 0.19 (a=3), 0.17 to 0.40 (a=4), while TV(mu,unif) <= 0.04 and falling. Counting uniformity therefore does not transfer to reciprocal weights, as the directive anticipated.
F3 But the matched null reproduces it. TV(nu,mu) is 0.0039 to 0.025 (a=1), 0.038 to 0.12 (a=2), 0.14 to 0.20 (a=3), 0.17 to 0.41 (a=4) against nulls of the same size (for example depth 64, a=4: 0.1741 vs 0.1751 +- 0.0012). The deviation is what a weighted sample of this ESS gives when residues are exchangeable within u-strata; it is not evidence of structure.
F4 Pairing with the survivor bias: Delta_a is between -0.065 and +0.061 (large in absolute size because nu is rough), and its z-score against the null is within [-1.5, +2.2] in all 14 completed cases (largest: depth 48, a=3, z=+2.2; depth 48, a=4, z=-1.5). With 14 comparisons one |z|>2 is unremarkable; it does not recur at depth 56 or 64. No persistent deviation from the null; nothing beyond the existing compatibility conditions detected.
F5 Mutual information between a size bin and the residue is below the shuffle null at every depth and a, and conditional MI given u is also below it (for example depth 64, a=4: 0.00154 vs 0.00202 +- 0.00003). The real tree is more evenly spread across size bins than random assignment, consistent with the earlier TV-below-noise observation. No residue-size dependence was found at coarse bins; exact size determines the residue, so only coarse independence was testable.
F6 The count-law pairing reproduces the depth-72 note (e.g. -0.00001 at a=1).

## 3. What this means and does not mean
Means: within depth 72 and a<=2 (all four a to depth 64), the reciprocal-weight law is consistent with exchangeable residues within u-strata; the apparent large nu - mu gap is an ESS effect, not a mass redistribution. So no sign that reciprocal weighting amplifies the survivor bias at these depths.
Does not mean: nothing about depth 1300 or about a ~ 289 (resolution 3^289 vs 3^4); the reciprocal measure's tiny ESS means that reliable measurement of nu needs either exact enumeration of the few dominating nodes or a better-conditioned statistic (for example restricting to strata with enough weight). The conditional ternary branching (three lifts mod 3^(k+1), one excluded when 3 does not divide x) and the word-node compatibility matrix are NOT measured here; the compatibility identity 2^L Y = 3^k x + C_W and the "one of three lifts excluded" count were not independently checked in this run, and whether 3 does not divide x is an assumption about the survivor/BValid setup.
Negative result recorded with equal priority: no joint dependence, no reciprocal-weight pairing effect.

## 4. Next (not started)
Compatibility matrix on actual words at small k with exact enumeration; the three-child conditional law by parent residue; ESS-aware estimators.
