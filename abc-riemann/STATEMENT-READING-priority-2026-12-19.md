# Statement reading, six priority targets (abc-lean 6b1a33c, root Statements.lean and Challenge.lean)

This is a reading of the Lean text, not a proof of correspondence. Nothing was compiled. "Looks standard" means: I read it and found no discrepancy with the usual informal statement. An error I did not see is possible.

Challenge.lean (read first-hand, 28090 chars): each target is `theorem Statements.X.proof : Statements.X := sorry`, as its header says, for `lake comparator`. The sorries are specifications, not gaps in a proof.

1. riemannHypothesis := `_root_.RiemannHypothesis` (Mathlib). Definition at the Mathlib pin NOT read by me. Pin hash itself not checked.
2. generalizedRiemannHypothesis: for every N with NeZero N and every DirichletCharacter C N, zero of `LFunction` with 0<Re s<1 implies Re s=1/2. Non-primitive characters allowed; their extra Euler-factor zeros lie on Re s=0, outside the strip, so this does not weaken the statement. Looks standard. Relies on Mathlib's `DirichletCharacter.LFunction` being the right continuation (not read).
3. extendedRiemannHypothesis: for number field K and any zeta function ζ differentiable on {1}ᶜ agreeing with Mathlib's dedekindZeta for Re s>1, zeros in 0<Re s<1 have Re s=1/2. Continuation is unique (connected domain), so the hypothesis does not leave freedom. Looks standard.
4. abc_explicit: for all n:N, coprime positive a,b, a+b=c: c <= exp(2^(2^(12n+89))) * rad(abc)^(1+1/(n+1)). A fully explicit-constant abc. Looks like a correct formalization of that inequality. Its truth is the whole claim.
5. abc_finite: for every eps>0 the set of coprime positive triples with rad(abc)^(1+eps) < c is finite. Standard.
6. erdos_szemeredi: for every eps>0 there is c>0 with c*|A|^(2-eps) <= max(|A+A|,|A*A|) for every nonempty finite A of integers. Standard form of the Erdos-Szemeredi conjecture over Z.
(Foundation-0 sharpened bound: not on this pin, not read.)

Caution: these are famous open problems. A kernel-checked proof from only the three standard axioms would be extraordinary, and the prior for an unreviewed single-commit release containing one is low until an independent replay passes. This note does not move that prior. It only records that the stated targets are what they appear to be.
