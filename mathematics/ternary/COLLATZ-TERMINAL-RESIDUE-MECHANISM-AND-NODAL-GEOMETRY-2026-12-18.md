# Terminal-residue bias: mechanism, slack dependence, small-u transfer matrix, nodal geometry (2026-12-18)

Status: numerical observations plus one proved elementary identity. No theorem about Collatz is claimed, no novelty claim, certificates (460/1209 and the ten continuations) unchanged, kernel-verified count unchanged (0). Everything here is Python, no Lean. Sections are labelled N (numerical observation), P (proved identity, hand derivation plus numeric check), C (conjecture/hypothesis), X (negative or null result).

## 1. Mechanism of the bias (directive items 1 to 3)

P1. Terminal-suffix identity. For a parity word w of length L with k >= a odd letters, let t_0 > t_1 > ... be the positions of its odd letters counted from the end and d_i = L - t_i. Since C_w = sum over odd positions t of 3^(#odd letters after t) 2^t, every term with index i >= a vanishes mod 3^a, so
c_w = C_w 2^(-L) = sum_{i<a} 3^i 2^(-d_i) (mod 3^a).
Checked on 59,945 random (word, a) cases: 0 mismatches (terminal_pattern.log). Consequence: c_w is a function of the last a odd positions only. Conditioning on the terminal pattern therefore makes the total variation exactly 0 by identity; it is not evidence about anything. The informative object is the law of (d_0,...,d_{a-1}) for survivors versus all words at fixed (L,k).

P2. For a = 1, c_w = (-1)^(d_0) mod 3 (since 2 = -1 mod 3). So the a=1 TV is exactly the k-matched bias of the parity of d_0 (number of trailing even letters plus one). Verified: the pattern-based computation reproduces the earlier direct DP numbers for all a = 1,2,3 at L = 24, 48, 96, 200 to four decimals (cross-validation of two independent implementations).

N1. Survivors have more trailing even letters than all words at the same k. At L=460, k=291 (the dominant k): P(d=1) is 0.532 for survivors against 0.633 for all words, P(d=2) 0.260 against 0.233, P(d=3) 0.119 against 0.085, P(d=4) 0.052 against 0.031 (terminal_mechanism.log). This is the front-loading picture (odd letters pushed early by the slope test leave the tail even-heavy). It is a measured law, not yet a derived one.

C1. (hypothesis) The bias is entirely the front-loading of the slope test acting on the last a odd positions. Not proved: the exact law of the tail of a word conditioned on the prefix slope constraint has not been derived.

## 2. Limit or periodicity (item 4)

N2. The a=1 bias is not converging to a single limit; it is a function of the minimal slack s0 = 43 kmin - 27 L (kmin = floor(27L/43) + 1), hence quasi-periodic in L (the sequence 27 L mod 43). For L = 436..460 (terminal_scan_slack.log):
- s0 = 2,3,4: bias 0.0690 to 0.0692
- s0 = 7,8,9,10: 0.0727 to 0.0731
- s0 = 13,14,15: 0.0734 to 0.0737
- s0 = 18,19,20,24,25,26: 0.0598 to 0.0599
- s0 = 29,30,31: 0.0595 to 0.0596
- s0 = 34,35,36: 0.0521
- s0 = 40,41,42: 0.0508 to 0.0509
So the bias takes values between 0.051 and 0.074 and depends on the slack residue, not on L through any trend visible in 24 to 460. Per-k: at k = kmin (slack 7, L=460) the bias is 0.344 on 9% of survivor mass; it decays roughly like 1/slack with k (0.088 at slack 50, 0.054 at slack 93). N: no single nonzero limit is established; a periodic-in-slack profile is observed. L >= 460 beyond 460 and a derived formula for the profile remain open.

## 3. Transfer matrix beyond depth 56 (inverse tree)

N3. Exact transfer-matrix DP for inverse-tree nodes with exactly u odd-predecessor steps, state (parity, x mod 3^p) with precision p = KMAX + U - u (3-adic precision is lost by one digit per odd step), U = 6, k <= 4, depth to 1300 (tree_transfer_smallu.py). Validated against the exact brute-force BFS tree at depths 20, 30, 40, u = 0..6, k = 1..4: 84 cases, 0 mismatches (tree_transfer_validation.log). A first version had a bug (the x=4 exclusion was applied to every u-stratum); the validation caught it, it was fixed, and the numbers reported are from the fixed version; the failed run is not retained as a result.
Result: for every stratum u >= 2 with enough nodes the TV from uniform over 3^k classes is at or below the noise scale 0.4 sqrt(3^k / n) (for example depth 1300, u=3, n=20,038,860: 0.0000 for k=1..3). The u = 1 strata (n <= 648) show depth-dependent exact tilings (n = 648 = 8 x 81 gives TV 0.0000 at depth 1300 but 0.0205 at depth 1000, k=4), a period effect of 2^e mod 3^k, not evidence of structure.
Limits stated plainly: (a) this covers only nodes with at most 6 odd steps; typical nodes at depth 1300 have u near 0.2 x depth, and for them exact DP needs 3^(k+u) states, so it does not reach them. (b) The earlier depth-56 exhaustive enumeration (all nodes, k <= 5) is still the only all-node evidence. Equidistribution over all nodes at large depth is untested.

## 4. Nodal geometry on residue graphs (directive of 2026-12-18)

Setup (nodal_geometry.py). Vertex set Z/3^a, edges x -> 2^(-1) x and x -> 2^(-1)(3x+1), symmetrised W = (A + A^T)/2, L = D - W. Signed field u_{L,a}(r) = sum_k w_k [P(r | survive, k) - P(r | k)] with w_k the survivor share (so its L1 norm is at most the k-matched weighted TV doubled; reported TV(a=1..3) agree with section earlier). The directed transfer operator is not used here; only the symmetric Laplacian (as the directive says the two must stay separate; the directed operator analysis is not done).

P3. u is supported on units mod 3^a (c_w is never divisible by 3), so the zero set contains the 3^(a-1) non-units structurally. This is not "residues unaffected by survival"; it is an exclusion. sum u = 0, and the marginal of u_a over lifts equals u_{a-1} to 1e-16 at every tested level (exact consistency, as expected from the construction).

N4. Spectral results (nodal_geometry.log), L = 200 and L = 460 agree within noise:
- Dirichlet energy u^T L u / u^T u is below the permutation-control mean at every level but within about 1 standard deviation (z = -0.3, -0.7, -1.1 for a = 2,3,4): not significant.
- Energy in the lower half of the spectrum is indistinguishable from the control.
- Nodal domains: the positive and negative parts of u are each a single connected domain at a = 1..4 (2 domains in total), against controls 3.9 +- 1.0 (a=3) and 5.3 +- 0.8 (a=4). That is the one clear departure from a random arrangement (about 4 standard deviations at a = 4). Caution: 2 is the minimum possible for a zero-sum field, the graph is a choice, and the control permutes values within the support only.
- Persistence in L: cosine(u_{200}, u_{460}) = 1.0000, 0.9925, 0.9947, 0.9968 for a = 1..4. The field is stable in L.
- Sign inheritance (mass-weighted agreement of the sign of u_a with the sign of its parent in u_{a-1}): 0.809, 0.887, 0.924 for a = 2,3,4. UNCONTROLLED: no null model was run for this statistic, so it is not evidence of inherited geometry yet.
- Spectral concentration: no single graph mode carries more than 0.58 of the energy at a = 2, 0.28 at a = 3, 0.20 at a = 4.
My addition (not asked): the cyclic group <2> acts simply on the units, and c_w is a sum of 2^(-d_i) so shifts of d_i act as multiplication by 2. Fourier analysis over this cyclic group is the natural basis. At a = 1 the whole field is the sign character (100%); at a = 2 the characters j = 1, 5 carry 28% each and j = 3 carries 20 percent; at a = 3 and 4 the power is spread (at most 11% and 5%). So the field is not low-frequency in either basis beyond a = 2.
X1. No evidence that survival excites particular graph eigenmodes (no significant Dirichlet or low-mode effect). No evidence for a persistent spectral geometry beyond the connectedness of the sign domains and L-stability of the field.
Heat-diffusion diagnostic u(t) = exp(-tL) u(0) from the directive was not run.

## 5. Does the bias improve the inverse-tree counting bound? (item 5)

P4. If the landing-value distribution nu over units mod 3^a is exactly uniform and independent of the word, the expected weighted count is unchanged: sum_r nu(r) u(r) = 0 because u sums to zero and is supported on units. So the bias can change the count only through a non-uniform nu.
N5. Using the empirical inverse-tree class distribution at depth 56 and pooled 40..56 as nu (restricted to units; nodal_tree_pairing.py), the relative change of the expected word-weighted count is +0.00002, +0.00018, -0.00061, -0.00251 (a = 1..4, depth 56) with sampling-noise scale 0.0003 to 0.0018, and -0.00001, +0.00013, -0.00019, -0.00096 pooled with scale 0.0001 to 0.0008. At a=4 it is slightly outside the noise scale and negative, that is, survivors are mildly depleted where the tree is enriched. Magnitudes are 0.1 to 0.3 percent. This pairing is heuristic: it assumes the landing values behave like inverse-tree nodes, which is not established. It gives no rigorous bound and no improvement of D.
X2. Rigorous improvement of the inverse-tree counting bound: none obtained.

## 6. Open

1. A derived law of the tail (d_0,...,d_{a-1}) under the slope-test prefix constraint, to turn C1 and the slack profile (N2) into a theorem.
2. Directed-operator spectral analysis (non-symmetric transfer on Z/3^a) kept separate from the Laplacian; heat diffusion.
3. A null model for sign inheritance; other graph choices for the residue graph (the result "two connected domains" depends on the edge set).
4. Typical-node equidistribution at depth >> 56 (needs a method that avoids the 3^(k+u) precision blow-up).
5. Lean formalization of P1 (not attempted; nothing kernel-verified).
