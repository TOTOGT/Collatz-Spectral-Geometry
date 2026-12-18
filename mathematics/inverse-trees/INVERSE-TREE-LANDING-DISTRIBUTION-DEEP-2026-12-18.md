# Inverse-tree landing distribution to depth 72 (2026-12-18)

Status: EXPLORATORY NUMERICS plus one conditional inequality. No theorem about the tree is claimed. Kernel-verified count 0. The 460/1209 baseline and the ten continuation certificates are unchanged. No bound is improved.

## 1. What was measured
Question left open in the bias audit: is the distribution nu_d of inverse-tree nodes over units mod 3^a (a=1..4) uniform enough that the survivor bias field u (L=460) pairs to zero with it? Script inverse_tree_deep_landing.py (log inverse_tree_deep_landing.log) extends the BFS of inverse_tree_mod3k.py from depth 56 to 72 (13,664,435 nodes at depth 72) by tracking x mod 2*3^24 with per-node precision (each division by 3 costs one 3-adic digit; nodes with 24-u < a would be excluded; excluded fraction at depth 72 is 0.0002). Same tree rule as before: children 2x and (x-1)/3 iff x = 4 mod 6, x=4 excluded.
Validation: node counts and class counts mod 81 match an exact int64 BFS at depths 10, 20, 30, 40 (asserted, 0 mismatches).

## 2. Results (depths 40 to 72; full table in the log)
- TV of nu_d from uniform on units sits at or below the multinomial-noise level at every depth tested, and falls steadily: a=4 TV = 0.0416 (d=40), 0.0061 (56), 0.0020 (64), 0.00078 (72); a=1 TV <= 0.00004 from d=60.
- Pairing gain 1 + phi<u, nu_d> - 1 (relative change of the expected word-weighted count): at depth 72, a=1..4: -0.00001, 0.00000, -0.00008, -0.00026 against noise scales 0.00006, 0.00010, 0.00018, 0.00022 (all within about 1.2 sigma).
- The a=4 gain at depth 56 (-0.0025, flagged in the previous note as slightly outside noise) does not persist: -0.0025 (56), -0.0005 (60), +0.0015 (64), -0.00002 (68), -0.00026 (72). Sign changes with depth, so it was finite-size noise of the earlier depth, not a depletion trend. The earlier note's reading is superseded on this point by this record (the original text stays).

## 3. What this supports and what it does not
Supports: within depth 72 the landing distribution on units mod 3^a, a<=4, is indistinguishable from uniform at the sample-noise level, and the survivor-bias pairing is below 0.03 percent.
Does not establish: equidistribution at all depths (finite depth, a<=4, node counts rather than a proof); nor that the pairing is the right quantity. Caveat on the model: the residue of a node is itself a function of its word (it is the same 3-adic quantity as c_w), so "landing distribution independent of the word" is not automatic. The pairing here uses the unconditional node distribution, which is the all-words reference, not the joint law of (word, residue). Whether survivors pair with nodes through that joint law is open; this note does not address it.
Conditional inequality (elementary): |phi<u,nu> - phi<u,unif>| <= 2 phi ||u||_inf TV(nu, unif), so any proved bound TV(nu_d, unif) -> 0 on units would give pairing -> 0 and hence no gain from the bias at that level. The converse direction (a rate) is not obtained.

## 4. Verdict
The landing-distribution item is reduced from "unmeasured beyond depth 56" to "uniform within noise to depth 72, a<=4, no persistent pairing". The rigorous inverse-tree counting bound is not improved, and the bias theorem still has no consequence for Collatz.
