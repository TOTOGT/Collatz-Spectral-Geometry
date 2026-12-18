# PHAT LƎ∀N SLU records

`check_slu.py` validates the jsonl records in `../slu`: JSON validity, required fields, enum membership, unique ids, resolvable dependencies. The status fields are separate dimensions: source_fidelity, mathematical_validity, formal_verification, assumption_integrity, reconstruction_integrity, failure_class. `KERNEL_ACCEPTED_AXIOM_CLEAN` can be set only together with a kernel receipt (run id, commit, axioms). Kernel acceptance, statement correspondence and independent review are never merged.

The records currently carry id, statement, status fields and a free-text note. The full per-object template (plain-language explanation, worked example, boundary cases, Lean location, dependency closure, reproduction command, links to corrections) is the target; most existing records hold only part of it, and filling the rest in is tracked in docs/COMPLETION-LEDGER.md.
