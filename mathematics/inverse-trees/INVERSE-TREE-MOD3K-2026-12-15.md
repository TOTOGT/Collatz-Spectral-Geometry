# Inverse-tree nodes modulo 3^k: exploratory distribution study (2026-12-15)

Status: EXPLORATORY NUMERICS. No theorem is claimed. No novelty claim. Kernel-verified count unchanged (0). Nothing here changes the 460/1209 baseline or the ten continuation certificates.

## 0. Scope and limits

- Inverse tree rooted at 1 under the ordinary map, first-hit depth levels (shortcut-free BFS): preimages of x are 2x always, and (x-1)/3 only when x = 4 mod 6 (x even, x = 1 mod 3), excluding x = 4 (child 1 is the root). Odd nodes arise only from odd-predecessor steps.
- Depth range 56 (322,869 nodes at the deepest level), int64 exact arithmetic. Larger depth is not tested.
- Banthia's development: only his README and Word.lean (pinned snapshot) were read. His complete ternary development has NOT been read, so no new theorem is proposed here (item 5 of the directive is therefore open, not done).
- Equidistribution is not assumed; each statement below is a measured comparison against a stated reference.

## 1. Reference distribution (item 1)

Multi-type branching on (parity, residue class): E' = E + O (every node has the child 2x), O' = E/3 in density (an even node has an odd child iff it is 1 mod 3, which the reference takes with probability 1/3). Growth rate lambda = (1 + sqrt(1 + 4/3))/2 = 1.2638.

Measured: node counts match A005186 (1,1,1,1,1,2,2,4,4,6,6,8,10,14,18,24,29,36,44,58,...). Level ratio at depth 56 is 1.2639. Odd fraction 0.2088, even nodes that are 1 mod 3 are 0.3333 of even nodes. So the density reference matches the data at the level of parity and mod 3.

## 2. Deviation from uniformity (items 2, 3)

Total variation (TV) from uniform over all 3^k classes, depth 56: 0.0004 (k=1), 0.0012 (k=2), 0.0027 (k=3), 0.0058 (k=4), 0.0093 (k=5). Entropy deficit about 0 at depth >= 50. Pooled depths 30..56: min/max class frequency times 3^k is 0.999/1.001 (k=2) and 0.995/1.008 (k=3). Observed decay of TV with depth: apparent non-uniformity at small depth is finite size; no persistent concentration seen up to depth 56. The k=5 TV (0.0093) is still dominated by finite-sample noise at about 3e5 nodes over 243 classes; deeper depth would be needed to say more.

## 3. Stratification by number u of odd-predecessor steps

Pooled depths 25..54, TV from uniform compared with the multinomial-null mean for the same sample size (log: inverse_tree_strata.log):

- u = 0 (nodes 2^d): never divisible by 3, as required; only 30 nodes, so no statistic.
- u >= 1: TV is at or below the multinomial-noise level for k = 1, 2, 3 in every stratum with enough data (for example u=8, n=173,281: TV 0.000 / 0.000 / 0.002 against noise 0.001 / 0.003 / 0.005). No stratum shows structure beyond sampling noise.
- Fraction of nodes divisible by 3: 0.3332 pooled (u=1: 0.3333, u=2: 0.3366).

Reading: within the tested range, no deviation from uniformity over the classes allowed by the branching rule that exceeds sampling noise. This is consistent with equidistribution but does not prove it, and the sample sizes for u <= 3 are small.

## 4. Ternary residues versus parity-word survival (item 4)

Object: terminal residue c_w = C_w * 2^(-j) mod 3^a for words of length L=24 with at least a odd letters (the condition 2^j V = C_w mod 3^k is exactly Banthia's BValid, so no independent contribution to the certificates is claimed). Compared: survivors of the slope test (43 k_j > 27 j for all j <= L) against all words.

Correction of my own first reading: the script first reported TV of the survivors against the uniform distribution on all 3^a classes (0.367, 0.522, 0.598). That reference is wrong: c_w is never 0 mod 3 (all-words TV from uniform is already 0.333, 0.460, 0.490), so the right references are the all-words distribution and the k-matched all-words distribution.

Results (logs: inverse_tree_strata.log, terminal_residue_kmatched.log):

- Survivors vs all words: TV 0.034 (a=1), 0.078 (a=2), 0.127 (a=3) at n = 286,581 survivors, far above noise (about 0.002).
- Survivors vs all words with the same odd count k (k-matched, weighted): 0.072, 0.143, 0.173. At k=16 (n=108,950): 0.114, 0.224, 0.269 against noise 0.001 to 0.004. At k=22 (n=228): 0.008, 0.016, 0.023, within noise.

So the dependence between the terminal ternary residue and slope-test survival is real, and it is NOT explained by the odd count alone: it persists after matching on k. A plausible mechanism (UNTESTED hypothesis, not established): the slope test front-loads the odd letters, which shifts the positions of the last a odd letters and hence the powers of 2 that enter c_w mod 3^a. That is a property of the certified word set, not a new source of exclusion: the certificates already count words surviving the slope test, and the terminal condition is already BValid. Nothing here improves a bound. The effect size shrinks as k grows toward the maximum, but L=24 is small and the behaviour at L=460 is not measured.

## 5. Negative / neutral results preserved

- No concentration of inverse-tree nodes mod 3^k up to depth 56 and k=5.
- No ternary-residue structure beyond the allowed-class rule in the tree.
- Survivor-word residue dependence exists but is not a usable filter (it is the same condition Banthia already uses).
- Equidistribution of tree nodes mod 3^k remains unproved. CRT gives equal frequencies only under uniform sampling for fixed words; the tree is not uniform sampling, which is why the direct measurement above was run.

## 6. Open

1. Depths beyond 56 and k > 5 (needs a sparser sampling scheme or a transfer-matrix computation of the class distribution).
2. Item 5: Banthia's complete ternary development has not been read.
3. L=24 survivor test should be repeated at larger L (word counts then require DP over (B mod 3^a, k, alive) only, which this script already does, so L up to a few hundred is feasible).

Reproduce: `python3 -I inverse_tree_mod3k.py`, `inverse_tree_strata.py`, `terminal_residue_kmatched.py` (numpy only).

## 7. Addendum 2026-12-16: survivor terminal-residue test at larger L (open item 3 of section 6)

Script terminal_residue_scaleL.py (exact integer DP over (B mod 3^a, k, alive), L = 24, 48, 96, 200, 460; log terminal_residue_scaleL.log). Survivors = words passing the slope test 43 k_j > 27 j for all j <= L (no D condition, no other filter, so the counts are not the baseline w of Collatz-460).

k-matched weighted TV between survivors and all words, a = 1 / 2 / 3:

- L=24: 0.072 / 0.143 / 0.173
- L=48: 0.065 / 0.127 / 0.162
- L=96: 0.069 / 0.133 / 0.161
- L=200: 0.063 / 0.121 / 0.162
- L=460: 0.073 / 0.122 / 0.155

Unmatched TV (survivors vs all words, k pooled) shrinks with L (a=3: 0.127, 0.083, 0.054, 0.035, 0.035), but this is cancellation between k-strata, not absence of dependence.

Reading: the dependence of the terminal ternary residue on slope-test survival does NOT decay with L; at L=460 it is of the same size as at L=24 (about 0.07, 0.12, 0.16). It is therefore a stable property of the survivor set, not a small-L artifact. The front-loading mechanism of section 4 remains a hypothesis and is untested. It still adds no filter: the terminal condition is Banthia's BValid, already used. No bound is improved and no novelty is claimed.
