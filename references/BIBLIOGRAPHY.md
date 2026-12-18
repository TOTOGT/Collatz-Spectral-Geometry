# Bibliography and attribution register

Verified = the primary page was opened and the title, authors and abstract read on 2026-12-19 (fetch agent). Nothing is cited here for a claim it was not read to support.

| Work | Status of the check | What it is used for |
|---|---|---|
| T. Tao, "Almost all orbits of the Collatz map attain almost bounded values", arXiv:1909.03562 (v7 dated 2026-07-16) | VERIFIED (abstract): almost all orbits in logarithmic density attain almost bounded values; does not claim the conjecture | context: a density result, not a statement about every integer |
| E. Yolcu, S. Aaronson, M. J. H. Heule, "An Automated Approach to the Collatz Conjecture", arXiv:2105.14697 (v3 2022-12-31) | VERIFIED (abstract): rewriting-system recasting; proofs of weakenings only | context |
| E. Y. Chang, "Exploring Collatz Dynamics with Human-LLM Collaboration", arXiv:2603.11066 (v6) | VERIFIED (abstract): survey of attack surfaces; states it is not a proof; mentions a spectral gap for a Syracuse transfer operator, NOT read in detail | related AI-assisted work; relationship to our operator not examined |
| E. Y. Chang, "A Structural Reduction of the Collatz Conjecture to One-Bit Orbit Mixing", arXiv:2603.25753 | VERIFIED (abstract): reduction only | related |
| J. C. Hateley, "The Collatz Conjecture and the Spectral Calculus for Arithmetic Dynamics", preprints.org 202511.1440 (v6) | PARTLY READ: the abstract reduces the conjecture to excluding Block-Escape orbits, the introduction claims completion; the claim is the author's and is NOT verified here | related spectral approach; not relied on, not endorsed |
| J. C. Lagarias, "The 3x + 1 problem and its generalizations", Amer. Math. Monthly 92 (1985) 3-23; and the book "The Ultimate Challenge: The 3x + 1 Problem" (AMS, 2010) | NOT re-fetched here; standard survey, cited for background only | history and generalisations (3x - 1 cycles) |
| Banthia, repository anotb/collatz-density-local (pinned commit 13d5a77337e26bec24e11c0b70c441deddf3a15c) | PARTLY READ in earlier sessions: README and Level/FixedTime/Word.lean only; the 43-page manuscript and the rest of the Lean development were NOT read | the earlier arithmetic notes compare against it; our terminal residue condition is Banthia's validity criterion in forward form (no independent contribution claimed on that point) |
| "Lau" (named in the research directive as a relevant author) | NOT VERIFIED: no Collatz work by an author of that name was found in any source opened. The only occurrence in the preservation corpus is in the reference list of an unrelated paper (Charton, Hong, Lau, Ono, ...). | no attribution is made; to be checked against a primary source before any is |

Lean and Mathlib are the work of their authors and are used under their licences. The Ramanujan sum and Chinese remainder arguments are classical. Tao's work and the Lagarias survey are the reference points for what is known; this repository claims no result beyond them except where RESULTS.md says so, with its status.

## Separate engineering reference (PDE programme, not part of the Collatz mathematics)

| Work | Status of the check | Use |
|---|---|---|
| Philip Mocz, Noether (github.com/pmocz/noether) | NOT OPENED by the preparing environment. A relayed description says it contains a neural flux limiter with formally established positivity, monotonicity and a causal flux bound, and a quantified miss of the intended diffusion limit. That description is unverified here. | possible engineering reference for the heat-equation programme; no Collatz result depends on it; no neural-network work is planned in this repository |
