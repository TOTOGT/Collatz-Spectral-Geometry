# Collatz-460 adversarial audit (2026-12-14)

Status: arithmetic and structure audit only. Not Lean-verified. No Lean replay. No novelty claim.
The exclusion argument is a proposed argument supplied by the founder/GPT, not attributed to Banthia, unreviewed by any human referee.
Isolated from the blinded trial (no shared data or reviewers).

## Object under audit
`Collatz-460.py` (58 lines) from `Collatz-460-audit.zip`; upstream snapshot pinned at anotb/collatz-density-local commit 13d5a77337e26bec24e11c0b70c441deddf3a15c (source review only, not a standalone Lean build; SHA256SUMS verified, 0 mismatches).

Claim: for every 0 <= L <= 460, 0 <= D <= 1209, sum over `unresolved L D` of 1/z exceeds 10^-8, so the `sufficient_weight` hypothesis (Audit.lean) cannot hold in that rectangle.

## What the Lean source says (read, not compiled)
- `unresolved L D` (Test.lean): z in [8192, 2^640), z odd, z mod 3 != 0, `Above 27 43 L z`, `lands D z = false`.
- `Above p q n x`: for 1 <= j <= n, p*j < q*oddCount x j (Bits.lean). With p=27, q=43 this is 43k > 27j, as the script uses.
- `oddCount x (k+1) = oddCount x k + tmap^[k] x % 2` (RivalBits.lean): counts odd inputs among the first k+1 shortcut steps; matches script (count before stepping).
- `tmap` = shortcut T (Word.lean). `lands` and `collatz` are ordinary steps (Bridge.lean, Definitions.lean). `lands D x` checks x, collatz x, ..., collatz^D x for 1.
- `sufficient_weight` (Audit.lean): hypothesis sum_{z in unresolved L D} 1/z <= 1/10^8; conclusion exists p > 1/2 with density p of orbits reaching 1 on every progression. Derived from `reaches_one_test` which uses `finite_weight`: 0.999071 - 47342000 * harm(unresolved L D) < p.
- Not in the snapshot, so unchecked here: the definition of `harm` (taken to be sum of 1/z on the strength of `reaches_one_test` unfolding), `advance`, `Settles`, `finite_weight`'s dependencies (Small, Table, Main, stock_640, kappa_strict).

## Steps attacked and results (script: collatz460_independent_audit.py, log alongside; all PASS)
1. Parity correspondence (word of length j <-> residue mod 2^j): exhaustive bijection for j<=16, periodicity mod 2^j, all PASS.
2. Shortcut-to-ordinary time: j shortcut steps equal j + oddCount ordinary steps with identical value (20,000 random starts); T^i(x) >= x*3^k/2^i (5,000 random). PASS. Hence 460 shortcut steps with k>=289 cost >= 749 ordinary steps.
3. Modular counting: three independent counts of surviving words (script's DP, first-bad-prefix inclusion-exclusion, memoised path recursion) agree at n=460; brute force over all residues agrees with DP for n=1..22. The first letter is forced odd. Survivor count w = 7.6635...e129 (full integer in log).
4. Boundaries: minimum odd count at 460 is exactly 289 (43*289=12427 > 12420=27*460; 288 fails). 4*3^289 > 2^460 holds with ratio 1.0383 (tight: k=288 would fail). 460+289=749, 749+460=1209. Shells b=462..639 number 178; m=2^(b-460) >= 4 at b=462. m - ceil(m/3) >= m/2 for m=2^e, e>=2.
5. Multiples of 3: 2^460 is coprime to 3, so among m consecutive lifts at most ceil(m/3) are divisible by 3 (exhaustive small m, adversarial offsets).
6. Reciprocal-weight bound, exact Fractions: 178*w/2^462 = 1.145491226270...e-8 > 10^-8 (strict), and > 1.14549122627e-8. It also exceeds the sharper p>1/2 threshold 0.499071/47342000 = 1.0542e-8, so the exclusion holds for the exact finite_weight inequality as stated, not only the conservative 10^-8 in `sufficient_weight`.
7. Empirical falsification attempt on real objects: 60 surviving length-460 words (including boundary-hugging ones with k=289), lifted to genuine residues mod 2^460, 5 random shell lifts each (300 integers z, z odd, 3 does not divide z, z in [2^b, 2^(b+1))): all satisfy Above 27 43 460, none reaches 1 within 1209 ordinary steps. No counterexample.
8. The hugging example z reaches 1 only after 4516 ordinary steps, far above 1209 (so the bound has slack in D; the argument is tight in k, not D).

## Falsification attempts that found nothing
Off-by-one in k count (before vs after stepping), strict vs non-strict inequality in Above, 289 vs 288, 4*3^289 vs 2^460, ceil(m/3) vs m/2 at m=4, shell count 178, lands D inclusive of D steps, odd-start requirement, monotonicity in L and D (larger L or D shrinks `unresolved`, so the rectangle reduces to the corner (460,1209)).

## Residual risks and what this does not establish
- Arithmetic of the argument is checked by exact computation; the argument itself is not formalized in Lean. "Compiles is not proves" applies in both directions: the Lean statements were read, not compiled.
- Correspondence between Python `Above` and Lean `Above` rests on my reading of Bits.lean/RivalBits.lean; `harm` is not in the snapshot.
- The proof lower-bounds the sum by one family of z; it shows the sufficient test fails, not that any density claim is false. Nothing here bears on convergence or on Banthia's theorems themselves.
- Heuristic (not proof): true sum is about 1.85x the lower bound.
- The Lean build of the upstream project was not run (no toolchain in the cloud workspace). Banthia's headline numbers (e.g. 1/2^414806) remain unread; only the Level/Descent README and listed Lean files were read.
- Reviewer: single reviewer, same model family as the author of the audit script; independence is by method (separate code paths), not by person.

## Conditional/obstruction note
This exclusion is a statement about one finite sufficient test (the record-time method with these parameters). It is compatible with the modulo-12 obstruction record (a separate finding about AXLE embeddings).
