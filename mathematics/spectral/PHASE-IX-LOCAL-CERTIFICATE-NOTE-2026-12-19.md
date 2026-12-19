# Local supersolution certificates for the class-level rate (Phase IX), 2026-12-19

Status: hand proof of the comparison principle; exact integer arithmetic for j = 2..11; Lean drafts never compiled.
No independent review. No claim about the Collatz conjecture, no priority claim, lambda = 1/2 stays open.

## The idea (relayed from GPT, re-derived here)
The class operator is (F_j w)(c) = (sum_{k<L} 2^-(k+1) R_w(delta^k c)) / (1 - 2^-L), L = 2*3^(j-1), delta c = 2c.
Instead of evaluating that periodic sum for every class, exhibit an integer vector u with
(1) u(delta c) + R_w(c) <= 2 u(c) for every class c (one successor per class), and
(2) u(c) <= rho w(c).
Comparison principle: iterating (1) gives sum_{k<n} 2^-(k+1) R(delta^k c) + 2^-n u(delta^n c) <= u(c); at n = L (delta^L = id)
this is sum <= (1 - 2^-L) u(c), so F_j w <= u <= rho w. No sign condition on u or R is needed.
The work to check a certificate is one comparison per class: linear in the number of classes, no truncated series.

## What was done
- Lean draft LocalCertificate.lean: partial_bound, comparison, supersolution, and cert_mod9_step_local, which re-proves the
  statement of MassStep.cert_mod9_step from six local equalities 2(11/21)w9(c) = (11/21)w9(2c mod 9) + Rg Gf c
  (u = (11/21) w9 is the exact solution F_2 w9, so the local inequalities hold with equality). Never compiled.
- experiments/local_supersolution_certificate.py (+ log): for j = 2..11 builds integer (w, u) and checks (1) and (2)
  exactly over all 2*3^(j-1) unit classes. u = ceil(S/2^54) + 2 where S is the truncated series; the +2 absorbs the
  rounding (each unit of slack contributes 2e(c) - e(2c) >= 2*2 - 3 = 1 > the truncation tail < 6e-5). The checker does not
  depend on how u was found. Rates agree with the earlier certificates: rho_11 <= 0.500210795 (earlier 0.5002108).
  Check time at j = 11 (118,098 classes): 0.08 s in Python.
- Lean cost probes LocalProbeJ3 (27 classes) and LocalProbeJ4 (81 classes): the same two checks as closed Boolean
  statements proved by decide. Never compiled; the CI "Built ... (time)" lines are the first Lean-side measurement.

## What is NOT done
- Kernel cost for j = 11 is not measured; it was never shown infeasible, only judged so without measurement. The costs that
  matter are source size (118,098 pairs of 40-bit integers, about 3 MB of numerals) and evaluation of a list traversal in
  the kernel, not the arithmetic. native_decide stays excluded.
- The link from the tower's stationary laws to F_j for j > 2 (the general-j analogue of PredecessorMass.hR9, with the max
  over unit lifts and the predecessor class (2c-1)/3 mod 3^(j-1)) is not formalized. Without it a Lean-checked j = 11
  certificate would not give a Lean-checked bound on M_a.
- Strict decrease of rho_j and the exact eigen-equation F_2 w = (11/21) w beyond j = 2 are not addressed.
