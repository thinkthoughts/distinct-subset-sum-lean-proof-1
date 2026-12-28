# SEAL-002 adapter 03 — S4 negative controls target the accepted export

N4.3 is registered against "each backend that accepts the original".

- **OxiLean:** accepted only the S4-R1 (Eq-first) export, so N4.3 corrupts that export with `tools/s4/corrupt_export.py` and runs OxiLean on it.
- **Nanoda:** accepted no export, so N4.3 is NOT_APPLICABLE for Nanoda.
- **N4.1/N4.2:** run as in `s4_backends.sh` (`tools/s4/NegControls.lean`, `#print axioms`).

Committed before execution.
