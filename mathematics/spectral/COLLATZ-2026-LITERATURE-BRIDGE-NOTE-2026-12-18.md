# Note: how the 2026 Collatz literature meets the operator Q (2026-12-18, Claude)

Status: observations only. Nothing here is a theorem about Collatz, and nothing here improves a published bound.

## What the sources I actually read say

Banthia (README, read first-hand): explicit density 1/2^414806 of odd n in (N/3, N) reaching 1 within floor(10.42818 ln n) steps, Lean for the K = 5 row, a further 2^180300 pending. Valbuena (full text supplied, imports unproved here): the Syracuse stationary measure on Z_3 has a greatest lower semicontinuous density, vanishing on 3Z_3, bounded below on the units, with unit cylinders of mass at least c 3^(-k). Mazur, Lau, Younso, Hughes: see references/BIBLIOGRAPHY.md addenda (second-hand readers). All are positive-proportion or almost-all results.

## The structural link (checked by a small computation, a = 4)

Our operator on Z/3^a, (Qf)(x) = f(ux) + f(u(3x+c)) with u = 2^(-1), is built from the two maps x -> x/2 and x -> (3x+c)/2. For c = 1 these are exactly the binary maps H and J of Valbuena's Section 3 and of Tao's Syracuse setting. So Q at c = 1 is (twice) the Koopman operator of the Markov chain whose stationary law is the Syracuse stationary measure reduced mod 3^a. A numerical check at a = 4 (floating point, one level only): the chain's stationary distribution puts mass 0 on non-units, and the minimum unit-residue mass times 3^a is about 0.145 while the maximum is about 7.27, consistent with Valbuena's "support on units, minimum cylinder of order 3^(-k)". This is a consistency check, not evidence for any theorem.

## The caveat that matters

We proved that Q is diagonalizable at every level when 3 does not divide c (and for a = 1). The Collatz case c = 1 is therefore diagonalizable at every level: the Jordan structure of our programme appears only for c divisible by 3. The Jordan classification does not describe the Collatz operator itself. Whatever our conductor-magnitude theorem (exact |G|^2 = 3^(2j-f) on the characters of conductor 3^f) can contribute to Collatz must come through the diagonalizable spectral data and Fourier decay, not through resonant chains.

## The research question posed (not answered)

Whether the conductor-magnitude theorem can replace an inequality in the Fourier-mixing estimates used by Mazur, Lau, Banthia or Younso has not been examined: I have not read their Fourier estimates line by line (only Banthia's README and delegated summaries). The interaction sum C_a = sum over units r of (S_a(r) - U_a(r))(L_a(r) - U_a(r)) relayed to me has no sign or size result; a quantitative estimate or an obstruction would be required before any claim.

## Next reading

Banthia, "Fourier cancellation and entropy in the Collatz inverse tree" and the improved-density paper (named in the README, not opened); Valbuena's companion basins manuscript; Mazur Section 8.1 (Fourier-renewal mixing, exponent 6409); the flagged b = 280 versus b0 = 5125 point in Mazur, to be checked before being called anything.

## Addendum (2026-12-18, after reading the supplied PDFs)

Read first-hand from Pablo's PDFs: R. Banthia, "An improved explicit positive-density theorem for the Collatz problem", 11 Dec 2026 (pages 1-8 and 24-29 of 54; the rest unread), and A. Younso, hexagon 2612.01860v1 (pages 4-7 of 12). The Hughes PDF (2612.02698v1) was supplied but NOT opened by me; its entries remain second-hand.

Correction to my earlier row: the Banthia PDF is the K = 72/87/94/116/156 paper (densities 1/2^2^2^K, with the clocks floor(10.46 log n) and floor(3.4881 log n)), not the 2^-414806 paper; the latter is a later row in the README table and its manuscript has not been read. In the PDF, Theorems 1.2, 1.4, 1.5 (K = 87, 116, 156) are stated as Lean-verified in the author's repositories, while Theorems 1.1 and 1.3 (K = 72, 94) combine the paper proof with GPU level-26 Fourier certificates; none of this was replayed here.

Where our results touch what I read.

1. Banthia Section 6.3, equation (6.1): for tau >= 2 and 3 not dividing a, the sum of e_tau(a 2^x) over a full period 2*3^(tau-1) vanishes, proved in three lines by splitting into thirds. Because 2 is a primitive root mod 3^tau, that sum is the Ramanujan sum c_{3^tau}(a), and its vanishing is the case 3 not dividing a of the compiled `ramanujanSum_pow_succ` (RamanujanSumPrimePower). So our verified formula reproves (6.1); it adds nothing to the paper's argument there.
2. What the paper actually needs are INCOMPLETE sums over windows of length L = 2*3^l (WindowBound, same section), bounded by van der Corput differencing or a Vinogradov mean value. Our exact theorems are about complete sums. A completion expansion of the window into multiplicative characters would bring in exactly our Gauss-sum magnitudes: for 3 not dividing a only primitive characters (conductor 3^tau) contribute, each with |G| = 3^(tau/2). But that route gives a bound of size about 3^(tau/2) log(3^tau), which is only useful for windows with L larger than 3^(tau/2). From pages 4, 5 and 29, the hybrid row takes l = r = 2^93 and conductors tau up to about q + r with q about 2^98, so for most of that range 3^(tau/2) greatly exceeds L = 2*3^l. My preliminary conclusion: the conductor-magnitude theorem does not replace an inequality in this argument and does not improve it; it would only cover a low-conductor range, and I have not quantified even that. This is a reading of a few pages, not a proof of non-applicability.
3. Younso Section 4.1 and Banthia Proposition 3.1 both bound the Fourier coefficient of the Syracuse offset law at unit frequencies (a primitive character of modulus 3^n, bound of order (D0/n)^A). The recursion satisfied by those Fourier coefficients under the maps x -> x/2, x -> (3x+1)/2 is exactly the action of Q on characters: Q chi_k = chi_{uk} + e(kuc/N) chi_{3uk} with c = 1. Our node-basis coupling amplitudes (|G_j|/phi) are therefore the exact one-step transfer between the diagonalizing nodes. I have NOT shown that this yields, or improves on, their polynomial decay, which comes from a random-walk argument on pairs of letters with the geometric clock; whether a multi-step estimate follows from our exact one-step data is open.
4. As before, all of our Jordan/no-return work concerns c divisible by 3. The Collatz operator has no Jordan blocks at any level.

The sign question for C_a remains unaddressed. No quantification has been done, so no improvement is claimed.
