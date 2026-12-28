# SEAL-001 — inputs for S1, S2, S5, S6

This seal precedes all execution under APP-001. The seal commit is an ancestor of every S1, S2, S5 and S6 evidence commit (Amendment-001 A5).

Sealed by `SEAL-001.sha256`:
- `tools/s1_freeze.sh`, `tools/s2_static.py`, `tools/s6_numerics.py`, `tools/e1_count.c`;
- `seals/PREDICTIONS-001.md`;
- `APPROVALS.md`, `AMENDMENT-001.md`, `REGISTRATION.md`, `registration.json`;
- `UPSTREAM-MANIFEST.sha256`, which transitively seals all 53 upstream inputs.

Run parameters (fixed):
- S1: `bash tools/s1_freeze.sh <repo> rlt/RLT-SS-001A/evidence/S1 /home/claude/scratch/s1`
- S2: `python3 -I tools/s2_static.py <repo> rlt/RLT-SS-001A/evidence/S2`
- S6: `python3 -I tools/s6_numerics.py rlt/RLT-SS-001A/evidence/S6 4096` (mpmath 1.3.0)
- S5: static reading of the sealed upstream sources; its output is `evidence/S5/S5-READING.md`.

Pre-seal observations, disclosed:
- During amendment preparation the v1 PDF was downloaded once to `/tmp`, and its SHA-256 was taken, before this seal. Its content was not analysed. S1-P3 cites that hash.
- During amendment preparation, `tools/e1_count.c` was run to size E1. It counts candidate test vectors only and runs no solver.
- During amendment preparation, the source was read at the declarations listed in the S5 reading, and the paper's stage table was read from a stored copy.

Blind material: none in this seal. The N2 control key is created only when S2's human-reader packet is approved.
