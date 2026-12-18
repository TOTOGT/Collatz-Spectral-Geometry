# Collatz continuations extension: audit (2026-12-14)

Status: proposed argument (GPT-developed, from the founder's package), independently audited by arithmetic and construction. Not Lean-verified, no human review, no novelty claim. Baseline results at 6ac4f76 are preserved untouched; this is an independent extension. Concerns one sufficient test only; not convergence, not Banthia's theorems, not Collatz.

Package: Collatz-continuations.zip (SHA256SUMS verified, 0 mismatches): PROOF.md, verify.py, certificates.csv, upstream snapshot (same pinned commit 13d5a77).

## The argument, as read
For row (L,h,D), shell b in [max(13,L+h), 639], j=b-h shortcut steps, m=2^h lifts per word. Words of length j satisfy the prefix slope test 43k>27t for t<=L and are free after L; keep words with total odd count k satisfying 2^b*6^k >= 2^D. Representatives z=(m+i)2^j+r. Non-arrival: shortcut values >= z/2^j >= 2^h > 1; after j shortcut steps (ordinary time j+k) value > 2^(b-j)3^k (strict, first update odd); remaining D-j-k ordinary steps divide by at most 2 each, leaving > 2^b 6^k/2^D >= 1. Triples: 2^j coprime to 3, so each complete triple of consecutive i contains exactly one multiple of 3; every retained member is < (m+3t+3)2^j; contribution per word > 2^-j sum_t 2/(m+3t+3).

## Attack list and results
1. Unrestricted continuation after the prefix: only Above L is required by `unresolved L D`, so free bits after L are legitimate. Checked by brute force: in small analogues (TOP 13..15, L in {1,3,6}, D in {8,16,40}, h in {1,2,3}), the argument's lower bound never exceeds the brute-force true unresolved sum (30 parameter sets, minimum true/bound ratio 1.66), and all 10,234 integers the argument counts in five analogues are Above L and avoid 1 within D. PASS.
2. Inequality 2^b 6^k >= 2^D: re-derived by hand (shortcut value z3^k/2^j, times 2^k from remaining halvings gives z6^k/2^D); threshold k verified as the least k at b=500, D=1297. PASS.
3. Ordinary vs shortcut time: j shortcut steps = j+k ordinary steps with same value (20,000 random), last value > x3^k/2^j strictly. The case D <= j+k is covered by the 2^h > 1 lower bound during the shortcut phase. PASS.
4. Triples: exhaustively checked on residue patterns that each complete triple has exactly one multiple of 3 and members are below the stated bound. The packaged check of all excluded classes is subsumed since the excluded class of i mod 3 is fixed per (word, shell). PASS.
5. Disjointness: shells are disjoint ranges; within a shell different words give different residues mod 2^j (parity-word bijection, verified exhaustively earlier). PASS.
6. Two counting algorithms: the packaged first-failure/Pascal pair share the construction. I wrote a third implementation (prefix DP plus binomial tails of the free continuation, no first-failure subtraction) and it reproduces all ten certificate numerators and denominators exactly. The packaged verify.py replay is byte-identical to certificates.csv (cmp). PASS.
7. Against Banthia's definitions (read, not compiled): `unresolved L D` = z in [8192,2^640), odd, not divisible by 3, Above 27 43 L z, lands D z = false. Each ingredient is matched (b>=13 from 8192, b<=639, odd forced by first letter, divisibility by 3 by triples, Above through L only, `lands` ordinary steps up to D inclusive). `harm` is outside the snapshot and assumed to be the sum of 1/z as in `reaches_one_test`. Real-size construction: 22 integers built from counted words at the actual certificate parameters (boundary-hugging, random and tail-odd words, with k exactly at the threshold): Above holds, none reaches 1 by D. PASS (limited sample).

All ten rows exceed the sharp threshold 499071/47342000e6 = 1.0542e-8 (smallest 1.05474e-8 at L=474). Pair L=472, D=1297 exceeds the earlier maxima L=468 and D=1296 simultaneously (earlier boundary: certificates.json at 6ac4f76).

## Not established / residual risk
- Lean was not run; `harm`, `Settles`, `finite_weight` dependencies not in the snapshot.
- The check of real-size integers is a sample; the proof's correctness rests on the hand derivation above, confirmed on small analogues by exhaustive comparison.
- Same-model-family independence; no human referee.
- Only these ten rows are certified; the packaged verifier does not search the boundary.

## Exploration: shell-specific optimisation (continuations_shell_opt.py)
Shells are disjoint, so each shell may use its own h (1..14) inside the same argument. At (L=472, D=1297) the optimised weight is 1.0756e-8 versus 1.0570e-8 with the single h=8 (about +1.8%; most shells prefer h=14 because less is lost to discarded incomplete triples). At (472, 1305) it falls to 1.0490e-8, below the sharp threshold 1.0542e-8, so the optimised boundary at L=472 lies between D=1297 and 1305. At (480, 1250) the weight is 8.86e-9, below the threshold. Conclusion: per-shell h gives a small gain only; the binding limits are the factor 1/e-type decay of the surviving fraction and the 2^640 cap. Not searched exhaustively (30 s per evaluation); the region 1297 < D < 1305 at L=472 and other L were not scanned. Stronger continuation estimates (using sharper 1/z sums than the triple bound, or counting starts outside the 2^b6^k >= 2^D family) were not attempted and remain open.
