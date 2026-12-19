# Phase IX milestone: the stationary law on the ternary tower and its exponential mass bound

Date: 2026-12-19. Status: compile-checked in the public repository's CI (lean-verify run #43, commit 71cd0a3); the
rate-sandwich module (RateSandwich) is a local draft, not yet compiled. Independent mathematical review and
statement-correspondence review are outstanding. This note makes no novelty claim and no claim about the
convergence of Collatz orbits.

Authorship and provenance: work by Pablo Nogueira Grossi with AI collaborators (ChatGPT for mathematical
coordination and CI inspection, Claude for implementation). Copyright retained, no licence granted.

## The object

For each m, X_m = Z/3^m with the two branches A x = x/2 (a bijection, since 2 is invertible) and B x = (3x+1)/2.
A weight p on X_m is stationary when, for every test function h,
sum_x p(x) (h(Ax) + h(Bx))/2 = sum_x p(x) h(x). The reduction X_{m+1} -> X_m commutes with A and B, and B on level m+1
factors through the reduction.

## What the Lean files establish (all in lean/RamanujanJordan, wired into the CI)

| Statement | Module | CI receipt |
|---|---|---|
| Uniqueness of the stationary mass-1 weight at every level (elementary maximum principle, tower induction) | StationaryUnique, Pushforward, StationaryTower, CollatzTower | runs #36, #37, #40 |
| Existence at every level by a finite geometric-sum lift, and marginal consistency (reduction of the level m+1 law is the level m law) | StationaryExistence, CollatzTower | run #40 |
| Class-level unrolled bound with period 6 (maximum over a class) | ClassUnroll | run #40 |
| Residue arithmetic of the certificate: three finite inequalities, the supersolution inequality (sum over 6 steps)/(1-2^-6) <= (11/21) w9 | MassStep | run #43 |
| Injectivity of the odd branch, predecessor relation 2x = 3z+1, predecessor mass equals the lower-level fibre sum | PredecessorMass | run #43 |
| End-to-end bound: every stationary mass-1 weight on Z/3^(n+2) has all values <= (22/63)(11/21)^n | StationaryMassBound | run #43 |
| (1/2)^a <= M_a, with M_{a+1} >= M_a/2, and the packaged window | RateSandwich | NOT yet compiled |

Receipts are compile receipts with the audit line read from the run summary (no axiom beyond the permitted three);
they are not independent kernel receipts and not statement-correspondence checks.

## The mathematics in one paragraph

Write p for the level-(m+1) stationary law. Stationarity gives p(x) = (p(2x) + r(x))/2 where r(x) is the mass of
the B-predecessors of x. By marginal consistency and the injectivity of the odd branch, r(x) is the level-m mass at
the single z with (3z+1)/2 = x, if any, and is zero unless x = 2 mod 3. Unrolling six steps and maximizing over a class
of x mod 9 gives p(x) <= (sum_{k<6} 2^-(k+1) R(2^k x)) / (1 - 2^-6). With w9 = (0,8,16,0,11,4,0,2,22) on residues mod 9,
the weights give the supersolution inequality with ratio 11/21 (exact equality on every unit class, checked
separately), and the base case pi_2 = w9/63 (the exact level-2 law). Induction gives M_a <= (22/63)(11/21)^(a-2).
The lower bound comes from 2 pi_{a+1}(beta z) >= pi_a(z).

## What is not claimed

The exponential rate window is (1/2)^a <= M_a <= (22/63)(11/21)^(a-2). That the limit lambda = lim M_a^(1/a) exists
needs submultiplicativity M_{a+b} <= M_a M_b, which is hand-derived and numerically checked but not formalized.
Whether lambda = 1/2 is open. Tighter certificates (up to j = 11, ratio about 0.5002108) exist as Python integer
certificates with recorded hashes; they are not formalized in Lean and a kernel check of j = 11 is not feasible without
native_decide, which this project excludes.

## Addendum, 2026-12-19, after CI run #44 (commit afd9ff3, run id 50510511464)

RateSandwich compiled in the public CI with 12 axiom-clean theorems (audit line read from the run page). The table row
"(1/2)^a <= M_a, with M_{a+1} >= M_a/2, and the packaged window" therefore moves from "NOT yet compiled" to a compile
receipt of the same kind as the others (not independently reviewed, statement correspondence not checked by a second
reader). The compiled window is (1/2)^(n+2) <= M_(n+2) <= (22/63)(11/21)^n for all n (rate_window). The original
paragraph above is kept as written as the record of the state before the run.

Hand-derived consequence, not formalized: from the window alone, 1/2 <= liminf M_a^(1/a) <= limsup M_a^(1/a) <= 11/21.
This needs no submultiplicativity. Existence of the limit lambda does need it, and that is not formalized.
