# SEAL-002 correction 02 — `s1_lock_428.sh`

- **Defect:** `elan toolchain install` queries `api.github.com`, and the network policy answers with HTTP 403 (elan: "failed to parse latest release tag"). elan itself installed; no toolchain was installed, and nothing was fetched or built. The log is kept as `evidence/EXPLORATORY/s1-lock-attempt2.log`.
- **Correction:**
  1. Fetch 2 of the toolchain becomes an independent download of the same release through `https://releases.lean-lang.org/lean4/v4.28.0/lean-4.28.0-linux.tar.zst`, which redirects to the GitHub release asset.
  2. The two tarballs are compared byte for byte.
  3. Fetch 2 is placed in elan's toolchain directory `~/.elan/toolchains/leanprover--lean4---v4.28.0`.
  4. Binaries from fetch 1 and the installed fetch 2 are compared.
- **Limitation:** both URLs resolve to the same GitHub asset, so this checks transport integrity only. It establishes no independent provenance.
- **Sealing:** the new SHA-256 is in `seals/CORRECTION-002-02.sha256`, committed before the re-run.
