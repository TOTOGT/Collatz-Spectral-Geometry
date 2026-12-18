# Collatz exclusion boundary in (L, D), 2026-12-14

Status: exact-arithmetic certificate computation plus empirical spot checks. Not Lean-verified. No novelty claim. Unreviewed by any human. Not attributed to Banthia. The 460/1209 result in COLLATZ-460-AUDIT-2026-12-14.md is preserved as the baseline and is reproduced as a special case.

## Corrections recorded
- Transcription: the bound was reported in chat as 1.14549226e-8. The exact value from the integer count is 1.1454912262702819e-8 (as in the audit file and log). The chat figure was a typo; the repository files were already correct.
- Provenance of the AXLE packet source: `AXLE__lean__AXLE.lean` in the evidence freeze has git blob SHA 5ac830362efeae4b94d7bd4d42a6938940b4897f (computed with `git hash-object`), and the freeze manifest header names repo AXLE origin/main 365fa46c4614f031d8dab63e651d05d2fb357dca. Both match the values the founder reported for TOTOGT/AXLE lean/AXLE.lean. The `.toReal` at line 135 therefore belongs to that blob; the packet-generating script reads this exact file. Remaining caveat: commit 5ec8d0a and earlier are local, so only the file hash and manifest header, not a remote commit, tie the packet to the source.

## Generalised certificate
Setting from Test.lean: unresolved L D = {z in [8192, 2^640): z odd, 3 does not divide z, Above 27 43 L z, lands D z = false}.
For integers L >= 1 and headroom c >= 1:
- w_L = number of parity words of length L with 43k > 27j at every prefix (first letter forced odd, so z is odd). Computed by DP and cross-checked by inclusion-exclusion for every L <= 639 (all agree).
- kmin = floor(27L/43) + 1, least odd count among survivors.
- V = 2^c * 3^kmin, E = floor(log2 V) (V is never a power of 2).
- Dmax(L,c) = L + kmin + E. A start z >= 2^(L+c) whose first L shortcut steps follow a surviving word stays above 1 for intermediate values (>= z/2^L >= 2) and, after the L shortcut steps (ordinary time L+k, k >= kmin), has value >= V > 2^E, so it cannot reach 1 within Dmax ordinary steps.
- Shells b = L+c..639, m = 2^(b-L) lifts per residue, at least m - ceil(m/3) not divisible by 3 (2^L coprime to 3), each 1/z > 2^-(b+1). S_low(L,c) = w_L * sum_b (m - ceil(m/3)) / 2^(b+1), exact Fractions.
- Monotonicity: Above L implies Above L' for L' <= L; lands D false implies lands D' false for D' <= D. So for all L' <= L and D' <= Dmax(L,c): sum over unresolved(L',D') of 1/z >= S_low(L,c).
- A pair is excluded when S_low exceeds a threshold: conservative 1e-8 (`sufficient_weight`), or sharp 0.499071/47342000 = 1.054182e-8 (the exact p > 1/2 limit in `finite_weight`).
S_low decreases in c while Dmax increases, so for each L the best c is found by binary search.

## Results (sharp threshold; conservative is within a few steps)
- Baseline reproduced: L=460, c=2, Dmax=1209, basic bound 1.1455e-8; with the exact m - ceil(m/3) count the same (L,c) gives 1.5237e-8.
- Exclusion region = union of rectangles [1..L] x [0..Dmax(L)]. Largest L with a certificate: 468 (sharp), 469 (conservative). Beyond that this method gives nothing: w_L/2^L decays exponentially (the line slope 27/43 is above the mean odd density 1/2) and the fixed ceiling z < 2^640 leaves too few shells.
- Largest D reached: 1296 (sharp, at L=426, c=178 and neighbours), 1299 (conservative). So the rectangle can be enlarged from L<=460, D<=1209 to L<=468, D<=1296 using different (L,c) pairs per boundary point; a single pair gives e.g. (460, 1264), (468, 1236), (400, 1276), (300, 1127), (200, 964).
- Sample frontier points are in exclusion_boundary_certificates.json (per L: best c, Dmax, S_low as float, envelope Dbound(L') = max over L >= L').
- Spot checks: 54 constructed integers (real residues lifted from surviving words at L = 100, 200, 300, 400, 460, 468, boundary-hugging included): Above holds and none reaches 1 within the claimed Dmax. No counterexample. These are tests, not proof.

## What this does and does not show
- It excludes only the finite sufficient test (record-time/ballot method with these constants) in the stated region. It says nothing about convergence of Collatz orbits or about Banthia's theorems.
- Exclusion is analytic, using one family of integers (shortcut-ballot survivors with large starts). Other unresolved integers only increase the sum, so the real excluded region may be larger; it cannot be smaller, if the argument is right.
- Open: whether larger L or D could pass the test is not decided by this method; computational search or a different counting (smaller starts, lower thresholds on z) is needed. Proposed next step per founder directive: analytic boundary first, then searches.
- Not verified: Lean statements of Above/unresolved/harm beyond reading; the kernel; any human review.
