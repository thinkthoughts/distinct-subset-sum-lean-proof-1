# SEAL-002 — inputs for APP-002

This seal precedes all APP-002 execution, and its commit is an ancestor of every APP-002 evidence commit. `SEAL-002.sha256` covers the public files:

- `AMENDMENT-002.md`, `APPROVALS.md`, `seals/PREDICTIONS-002.md`;
- `tools/measure.py`;
- S1: `tools/s1_lock_428.sh`, `tools/s3/fetch_packages.py`;
- S3: `tools/s3_build.sh`, `tools/s3/make_controls.py`;
- S4: `tools/s4/AxiomInventory.lean`, `tools/s4_xcheck.sh`;
- S8-P0: `tools/s8p0/*` (generator seed `20261228`, public);
- S6 symbolic check: `tools/s6_symbolic.py`;
- `tools/vps_preflight.sh`;
- supplement: `supplement/STATEMENTS.lean.txt`, `tools/check_statements.py`;
- reader packet: `tools/reader_packet.py`, `reader/PACKET-001.md`, `reader/HUMAN-READING-001.md` (blank template).

## Private material, sealed by hash only

| Item | SHA-256 |
| --- | --- |
| Answer key `key-001.json` (contains the shuffle seed) | `92b9df7a79af6a082e7e2736372524320f78e7d416cb274d9d1abfbaf6036a40` |
| Control definitions `controls-001.json` | `8ca9ff2d3614af2108f8b9ff3b7c6c71950bdcdb5e6bb1fa8c2f5a4f4b2944d7` |
| Plain bundle `bundle-001.tar` | `3666937173fdd5770d564fc47faab93443e131ffef466e5dfada24c07d6d4ca0` |
| Encrypted bundle `bundle-001.tar.enc` | `030703dc8b0cb335bcaccad700ae104b0d46d8a1dd98d50dcabe68acc1b543ba` |

- The encrypted bundle is on branch `rlt-ss-001a-sealed`, commit `33b9e0d31c788624d1a822eed14df3525094ff09`.
- The plaintext and passphrase are held in the developer workspace only (`/home/claude/sealed/`).
- The workspace retains files for up to 30 days. If the reading cannot be finished in that time, the registrant may name a third-party escrow for the passphrase.

## Fixed run parameters

| Stage | Command |
| --- | --- |
| S1 lock | `bash tools/s1_lock_428.sh <repo> evidence/S1-LOCK /home/claude/build` |
| S3 | `bash tools/s3_build.sh /home/claude/build evidence/S3 {buildA, buildB, checker, controls}` |
| S4 | `bash tools/s4_xcheck.sh /home/claude/build evidence/S4 {inventory, tools, export}`, then the Nanoda and OxiLean invocations set by the sealed rule in the `s4_xcheck.sh` header |
| S8-P0 | `gcc -O2 tools/s8p0/certify.c`; `python3 -I tools/s8p0/gen.py`; `python3 -I tools/s8p0/run.py <copyA/Lean> <instances> evidence/S8P0 tools` |
| S6 A6.2-S | `python3 -I tools/s6_symbolic.py evidence/S6/s6_symbolic.json` |
| Supplement | proofs written in `supplement/Uniqueness.lean`; statements checked with `tools/check_statements.py`; compiled against copy A |

The `rlt-ss-001a` branch also carries `REGISTRATION.md`, `registration.json`, `UPSTREAM-MANIFEST.sha256` and `AMENDMENT-001.md` from their earlier commits, unchanged; SEAL-001 already covers them.
