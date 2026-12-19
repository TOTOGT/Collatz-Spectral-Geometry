#!/usr/bin/env bash
# DRAFT, NEVER RUN. Needs ~12 cores, 16 GB RAM, 25 GB disk, ~1 h. Do not run on rented infrastructure without Pablo's decision.
set -euo pipefail
git clone https://github.com/lsernau/abc-lean && cd abc-lean
git checkout 6b1a33c1a32933e35fb9584b09ac00f74f4eea16
cat lean-toolchain lake-manifest.json 2>/dev/null | head -50   # compare with the relayed Lean v4.36.0 / Mathlib fc4f59e pins; do not assume
lake build 2>&1 | tee build.log
lake build Check 2>&1 | tee check.log
# comparator step: see comparator.json and the README; exact command not yet confirmed by me.
lake comparator --paranoid 2>&1 | tee comparator.log
sha256sum build.log check.log comparator.log > receipts.sha256
