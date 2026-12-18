# Inventory of earlier Collatz materials

Hashes are SHA-256 of the file as it sits in the named local clone; git commit is the last commit touching it. "Latest authoritative edition" has NOT been established: the Zenodo editions have not been listed in this session, so each entry carries only the version found.

## Papers and documents (not copied into this repository; rights and edition to be decided by the research lead)

| Title (as printed) | Where | Date | Hash | Notes |
|---|---|---|---|---|
| The Collatz Conjecture as a Corollary of Crystal Geometry: A Supplement to the Principia Orthogona Crystal Paper (P. N. Grossi, G6 LLC) | DM3-lab/Collatz_Paper_Grossi2026.pdf, commit aa0118d | 2026-04-03 | 321c8eafbba082bc50e3071a24f956ad9afaeb77b4920dc81b23933fab6adace | first version, no DOI printed |
| same title | AXLE/Collatz_Paper_Grossi2026 (1).pdf, commit 649c38f | 2026-04-03 | 9020f1366287df494e78456b4f88aab00d7ca185cc3b56141ecad88e3a79c324 | prints Zenodo DOI 10.5281/zenodo.19378742 (DOI not resolved in this session) |
| Topographical Orthogonal Generative Theory: Collatz as DM3 System (a submission packet, "POLYMATHS") | AXLE/..., commit ee7f58a | 2026-04-06 | 0128e854978652410e7ec8ff6f51c8c11c1accfc959becd6b42544f58470b49f | PDF metadata title: "The Collatz Conjecture as a Corollary of Crystal Geometry" |

These papers frame Collatz as a corollary of a broader geometric theory. That framing is NOT carried into this repository: it was not examined in this session, its claims are not listed in RESULTS.md, and the programme here deliberately treats shared structure as shared functional form, not a shared invariant. Preserved as historical records; superseded in scope, not deleted.

## Lean developments

| File | Where | Date | SHA-256 | Notes |
|---|---|---|---|---|
| CollatzDescent.lean | geometry, commit 598eeec7 | 2026-10-30 | 40b0abdaebeb5c5390fd6d8cfbc3d4688c2590eab67f2276925e339a28d35fd8 | contains the word "sorry" 7 times (comments or open goals not assessed); its header records a correction to an earlier version |
| Orthogenesis/Collatz/CollatzChecks.lean | geometry, commit 79b31fef | 2026-09-26 | a6ecfaaac37a9c5e069502187a3123cf8a42205dbd0abffe0dfd791d48ff2e03 | gate comment: the conjecture it states is "trivially provable"; implication is Collatz itself; not assessed |
| Vol2NonArchimedeanCollatz.lean | geometry, commit e0f97ffc | 2026-09-28 | c0bca13135ab7758494250afabfac09daa48dd290049f79a64bf83c6435b0e5d | non-continuation theorem for a 2-adic power series; 1 "sorry" mention; not assessed |
| BiasTheorem.lean, BiasTheorem16.lean, NodalObstruction.lean | this repository `lean/` (from the preservation repository, commit 19d9232) | 2026-12-18 | see verification/MANIFEST.sha256 | KERNEL: run 50346003132, 21 declarations |
| PermutationObstruction.lean | this repository `lean/` | 2026-12-14 | see manifest | not in any CI run |
| DM3.CollatzToy.lean, NewDM3CollatzToy.lean, dm3Collatz.lean, DM3.Collatz.lean | DM3-lab (several paths) | | | listed, not assessed |

## Other

collatz.html, chH-collatz.html, collatz-engineering.html/.pdf (AXLE, geometry), Zenodo DOIs 10.5281/zenodo.20482870 and 10.5281/zenodo.22947908 (printed in chH-collatz.html): listed, not opened.

## Not done

Zenodo edition listing and DOI resolution; reading the three papers beyond their title pages; assessing the geometry Lean files. These are needed before any "latest authoritative edition" is declared.

## Addendum 2026-12-19: Zenodo editions (read by a fetch agent, not independently re-checked)
- 10.5281/zenodo.19378742: 'The Collatz Conjecture as a Corollary of Crystal Geometry', published 2026-04-02, v1 (md5 of PDF 8471a202d9f8d64a18de9660f672009a).
- 10.5281/zenodo.20482870: 'Version 2', 2026-06-01 (files include Collatz_Paper_Grossi2026_v2.pdf md5 bbedb3d980306f1743123f697a40286a). This is the newest edition found for that title; the full version list did not render, so 'latest' is NOT established.
- 10.5281/zenodo.19117400: 'Principia Orthogona, Volume One', 2026-03-17, v1; a newer version exists but was not read.
- 10.5281/zenodo.22947908: not examined.
