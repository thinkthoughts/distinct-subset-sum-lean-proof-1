# SEAL-002 correction 04 — `tools/s3/fetch_packages.py`

- **Defect:** `lake exe cache get` fetches the ProofWidgets cloud release by looking up a git tag that points to the pinned revision. The depth-1 fetches carried no tags, so the lookup failed ("no release tag found for revision be3b2e63…"). Everything up to that point had passed: the toolchain dual fetch (SAME) and the package dual fetch (SAME, 9/9 at their manifest revs). Logs are kept as `evidence/EXPLORATORY/s1-lock-attempt4*.log`.
- **Correction:** after checking out each package at its pinned revision, also fetch the manifest's `inputRev` tag when it differs from the revision. A missing tag is ignored. Revs, trees and checkout are unchanged.
- **Sealing:** the new SHA-256 is in `seals/CORRECTION-002-04.sha256`, committed before the re-run.
