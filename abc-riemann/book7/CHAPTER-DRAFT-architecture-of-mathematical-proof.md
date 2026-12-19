# The Architecture of Mathematical Proof: ABC, Riemann and the 292 Declarations (DRAFT)

STATUS BOX. Mathematics claimed by upstream: unverified by us. Formal check: not run by us. What we read: Check.lean (292 axiom guards, all three standard axioms), Challenge.lean (comparator specs), six priority statements. What we did not: any build, any proof body.

1. The claim. One commit, Lean, Mathlib, three standard axioms, claimed to prove RH, GRH, ERH, abc with an explicit constant, Erdos-Szemeredi and many consequences. Authorship: Alpoge et al. (proof), Sernau (simplification), Lean text by Claude.
2. How a Lean claim is trusted: statement (Statements/Challenge) vs proof (Theorems) vs kernel vs axiom guard vs comparator. What each does and does not establish. The same distinction our own project learned: "compiles" is not "proves what it says".
3. The corpus: 287 comparator targets and 5 extras, 292 guards.
4. What a replay would establish and what it would not (it would not settle that Mathlib's definitions are the intended ones).
5. Distribution: independent verification tasks (see register). 
6. Open: everything above marked unverified.
