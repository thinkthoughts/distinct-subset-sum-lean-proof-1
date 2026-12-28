# SEAL-002 correction 01 — `s1_lock_428.sh`

- **Defect:** the first sealed run stopped at `elan-init`, which rejects the `-q` flag. No package fetch, cache fetch or build had started. The log is kept as `evidence/EXPLORATORY/s1-lock-attempt1.log`.
- **Correction:** `-q` removed from the `elan-init` call. Nothing else changes.
- **Sealing:** the corrected script's SHA-256 is recorded in `seals/CORRECTION-002-01.sha256`, committed before the re-run. The original hash in `SEAL-002.sha256` stays as the record of the sealed version.
