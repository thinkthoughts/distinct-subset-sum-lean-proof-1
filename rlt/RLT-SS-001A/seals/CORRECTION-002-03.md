# SEAL-002 correction 03 — `s1_lock_428.sh`

- **Defect:** the workspace has no `zstd` binary, so `tar --zstd` failed. Both toolchain tarballs had been downloaded and were byte-identical (SHA-256 `ceb3a3f8…60bd`), but nothing was extracted or installed. The log is kept as `evidence/EXPLORATORY/s1-lock-attempt3.log`.
- **Correction:** decompress with the Python `zstandard` package, installed from PyPI, and record its version in the evidence. Nothing else changes.
- **Sealing:** the new SHA-256 is in `seals/CORRECTION-002-03.sha256`, committed before the re-run.
