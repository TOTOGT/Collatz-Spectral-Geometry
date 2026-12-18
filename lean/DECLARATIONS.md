# The 21 Collatz-specific kernel-accepted declarations

Receipt: GitHub Actions run 50346003132 (workflow lean-verify, a private repository, name withheld), commit 19d9232c091d54844bb73a11470f46725f9a8e97, Lean leanprover/lean4:v4.32.0, Mathlib 81a5d257c8e410db227a6665ed08f64fea08e997.
Scope, precisely: the Lean kernel accepted each declaration below and its axiom dependencies are within {propext, Classical.choice, Quot.sound}. This does NOT establish that a statement matches its name or docstring (manual correspondence review is not done for any of them), nor independent review, nor anything about the Collatz conjecture. The BiasTheorem files formalize finite algebraic steps; the overshoot bounds and the limit law enter as hypotheses. The same run also accepted 38 declarations on an unrelated topic, which are not listed.

| Declaration | Module | Axioms reported | Correspondence review | Independent review |
|---|---|---|---|---|
| BiasTheorem.pair_term | BiasTheorem | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem.bracket_pos | BiasTheorem | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem.bracket_nonpos | BiasTheorem | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem.odd_excess | BiasTheorem | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem.const_geometric_odd | BiasTheorem | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem.const_coefficient | BiasTheorem | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem.coefficient_simplify | BiasTheorem | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem.mixture_ratio | BiasTheorem | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem.uniform_lower | BiasTheorem | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem.tv_projection | BiasTheorem | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem16.cert10 | BiasTheorem16 | propext | NOT DONE | NOT DONE |
| BiasTheorem16.lower_iterate_le | BiasTheorem16 | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem16.const_coefficient16 | BiasTheorem16 | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| BiasTheorem16.uniform_lower16 | BiasTheorem16 | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| NodalObstruction.lap_zero | NodalObstruction | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| NodalObstruction.not_eigen | NodalObstruction | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| NodalObstruction.no_eigenvalue | NodalObstruction | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| NodalObstruction.hyp_3 | NodalObstruction | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| NodalObstruction.hyp_9 | NodalObstruction | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| NodalObstruction.hyp_27 | NodalObstruction | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |
| NodalObstruction.hyp_81 | NodalObstruction | propext, Classical.choice, Quot.sound | NOT DONE | NOT DONE |

Counts: BiasTheorem 10, BiasTheorem16 4, NodalObstruction 7, total 21.


## Update 2026-12-18: receipt of this repository
Run 50383519557 (commit 3e54e7d) of this repository confirms the same 21 declarations axiom-clean (20 on propext, Classical.choice, Quot.sound; BiasTheorem16.cert10 on propext only). The inherited receipt is retained. Correspondence and independent review remain NOT DONE.
