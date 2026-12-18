# Export review before first public upload (2026-12-19)

Method: copies only; the private preservation repository was not modified by the export. Searched every exported file for credentials, tokens, passphrases, key material, email addresses, phone numbers and financial terms.

Result: no credentials, keys, passphrases, email addresses or phone numbers found. The matches were the English words "token" (the Lean gate's forbidden-token list) and GITHUB_TOKEN in a CI log capture ("contents: read").

Excluded deliberately: thin-matrix, decoder and disjoint-code material (a different topic); commercial and investor material; the large .npy arrays; records of conversations; anything under Fundraising or financial folders (not opened).

Judgement calls for the research lead before pushing:
1. Several notes mention that derivations were relayed by a "collaborator channel", "GPT" or "the founder" and audited by Claude. This is deliberate provenance (AI-assisted work is documented accurately) and contains no private conversation text, but it is the closest thing to internal process in the export. Keep, or edit by appended correction.
2. verification/CI-RECEIPT-lean-verify-5-*.md named a private repository in the first export; the name was removed from the working tree on 2026-12-19 (see the note below on Git history).
3. The three earlier crystal-geometry papers are listed in references/INVENTORY.md but not copied. Whether to publish them is a rights and framing decision.
4. No licence has been chosen. Until one is, all rights are reserved.
5. The repository contains the author's ORCID (already printed in the author's own public papers).

## Addendum 2026-12-19 (after the first push)
The first push (commit db2cd16 and its successors) went public before this review was finished, so the private repository name remains in the public Git history of this repository even though it is gone from the current files. It is a repository name only: no content, credential or record from that repository is exposed by it. If the research lead wants it gone from history, the repository is new and empty of other contributors, so deleting and recreating it, or rewriting history and force-pushing, is possible; that is the research lead's decision and was not done here.
