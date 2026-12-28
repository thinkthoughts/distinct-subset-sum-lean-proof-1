# SEAL-002 adapter 01 — S4 backend invocation

Written after the sealed `tools` phase built the pinned backends, and committed **before** any backend run. It instantiates the rule sealed in the `s4_xcheck.sh` header:

- **Nanoda:** `nanoda_bin` with a JSON configuration, as its README documents. Permitted axioms are exactly {`propext`, `Classical.choice`, `Quot.sound`}; an unused unpermitted axiom is skipped, a used one is a hard error. Nat and String kernel extensions are on.
- **OxiLean:** `cargo build --release --locked -p oxilean-verify` (from `docs/runbooks/mathlib-verify.md`), then `oxilean-verify --quiet --limits corpus --json`. Exit codes per `docs/VERIFY.md`: 0 means none rejected, 1 means rejected, 2 means malformed input.
- **Registered S4 negative controls:**
  - N4.3: one corrupted theorem type in a copy of the export;
  - N4.1/N4.2: a synthetic axiom and `native_decide`, both checked with `#print axioms`.

Hashes are in `ADAPTER-002-01.sha256`.
