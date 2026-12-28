# RLT-SS-001A — Status after APP-002

| Item | Commit |
| --- | --- |
| Base evidence | `ac6c0f483512a2b8ddf556822bad9ed17322090a` |
| Amendment-002 + APP-002 + SEAL-002 | `c5980ff8f46f9fd8428a89c524693da9b8967671` (ancestor of every APP-002 evidence commit) |
| Pre-run corrections and adapters | `2c0434d3` (C01), `bc02d047` (C02), `d7812b86` (C03), `91a76867` (C04), `eecc8f54` (A01), `5a9e60ae` (A02), `189720a7` (A03) |
| Sealed key bundle | branch `rlt-ss-001a-sealed`, `33b9e0d31c788624d1a822eed14df3525094ff09` |
| Upstream | `142302de`, 53/53 files verified |

- **Developer status** is this session's result (Claude, `claude-opus-5-5`, AI-generated).
- **Independent acceptance** is PENDING for every row until an operator other than the developer session reproduces it from sealed inputs (Amendment-002 §4).
- **Human verdicts** stay UNREVIEWED.

## 1. Blinded human-reader packet (item 1)

| Criterion | Developer | Independent |
| --- | --- | --- |
| Packet `reader/PACKET-001.md` | PREPARED: 12 items in a secret random order (genuine statements plus six fresh controls, one of them positive) | PENDING (human reading) |
| Key and controls stored apart from the public branch | DONE: plaintext in the developer workspace; AES-256 copy on `rlt-ss-001a-sealed`; SHA-256 values in SEAL-002 | PENDING |
| Control kernel status | UNASSESSED (no proof attempted) | — |

## 2. S1 lock, Lean 4.28 solver-only (item 2) — `S1-LOCK/`

| Criterion | Developer | Independent |
| --- | --- | --- |
| L1 toolchain dual fetch | VERIFIED_IN_SCOPE: both tarballs identical (`ceb3a3f8…60bd`), binaries identical. Both URLs resolve to the same GitHub asset, so this checks transport only. | PENDING |
| L2 package dual fetch (A1.2) | VERIFIED_IN_SCOPE: 9/9 packages at their manifest revs, with identical revs and trees in copies A and B | PENDING |
| L3 Mathlib cache | VERIFIED_IN_SCOPE: 8,010 `.ltar` hashes listed; single fetch | PENDING |
| L4 disk | VERIFIED_IN_SCOPE: about 16 GB staged (two 6.5 GB copies, elan 2.7 GB, cache 0.4 GB) | PENDING |
| N1.1 | INCOMPLETE: not run | — |

## 3. S3 solver-only build (item 3) — `S3/`

| Criterion | Developer | Independent |
| --- | --- | --- |
| A3.1 build | VERIFIED_IN_SCOPE: `lake build DistinctSums Arithmetic` exit 0 in copy A (120 s) and copy B (117 s), zero warnings; DistinctSums takes 109 s | PENDING |
| A3.2 olean agreement | VERIFIED_IN_SCOPE: `DistinctSums.olean` and `Arithmetic.olean` byte-identical across A and B | PENDING |
| A3.3 `leanchecker` | VERIFIED_IN_SCOPE (module-only): exit 0 for both modules. Imported Mathlib declarations came from the CI cache and were not replayed (`--fresh` not used). | PENDING |
| N3.1 (`sorry` + warningAsError) | DETECTED: exit 1, "declaration uses `sorry`" | PENDING |
| N3.2 (flipped statement) | DETECTED: exit 1, errors at the mutated theorem | PENDING |
| Peak tree RSS | 4.34 GiB (build), 3.06 GiB (`leanchecker`) | — |

## 4. S4 solver-only cross-kernel and inventory (item 4) — `S4/`, `S4-R1/`, `S4-CONTROLS/`

**Native inventory.**

| Criterion | Developer | Independent |
| --- | --- | --- |
| A4.1 axioms, 9 targets | VERIFIED_IN_SCOPE: `#print axioms` and the cone walk both give {`propext`, `Classical.choice`, `Quot.sound`} for every target | PENDING |
| A4.2 trust-relevant constants in cones (2,449–29,655 constants) | VERIFIED_IN_SCOPE: none `partial`, none `unsafe`; no `ofReduceBool`, `ofReduceNat` or `trustCompiler` | PENDING |
| Compiler annotations and literal operations | Recorded, not adjudicated: 4–6 `implemented_by` and 53–61 `extern` (compiler-only); 12–14 kernel literal operations | PENDING |
| `opaque` constants | Recorded, not adjudicated: 1–23 per cone (Mathlib `irreducible_def` wrappers `Real.wrapped…`, `String.Internal.append`, `Lean.opaqueId`). Opaque constants add no axioms. | PENDING |

**Primary cross-kernel run.** Export by pinned lean4export: 195 MB, format 3.1.0.

| Backend | Developer outcome | Independent |
| --- | --- | --- |
| Nanoda | **ERROR** (exit 101): panic while adding `Quot` ("improperly formed `Eq` type") | PENDING |
| OxiLean | **REJECTED as returned** (exit 1): 12,927 verified, 16,291 rejected. One root ("`Eq` must be declared … before quotients"); the rest cascade from it. | PENDING |

**Root cause.** In the target-filtered export, `Quot` (line 306) precedes the `Eq` inductive (line 1176). This is a fact about export order; it gives no verdict on the solver proofs.

**S4-R1 supplementary run.** Registered before execution (A02): the same export with `Eq` listed first. Reported as its own row; it never replaces the primary row.

| Backend | Developer outcome | Independent |
| --- | --- | --- |
| OxiLean | **ACCEPTED**: 29,218 verified, 0 unsupported, 0 rejected | PENDING |
| Nanoda | **ERROR** (exit 101): "expected earlier quotient primitive Quot.mk when checking Quot.lift" (`Quot.lift` precedes `Quot.mk`). Stopped there; no further reordering attempted. | PENDING |

**Negative controls.**

| Control | Developer | Independent |
| --- | --- | --- |
| N4.3 (corrupted `solve_draft_spec` type) | DETECTED by OxiLean: exactly one rejection, `TypeMismatch` on that declaration. NOT_APPLICABLE for Nanoda, which accepted no export. | PENDING |
| N4.1 (planted axiom) | DETECTED: `#print axioms` names `rlt_planted_axiom` | PENDING |
| N4.2 (`native_decide`) | DETECTED: `#print axioms` names `Lean.ofReduceBool` and `Lean.trustCompiler` | PENDING |

## 5. Supplement: uniqueness (Amendment-002 §1) — `SUPP/`

| Question | Developer | Independent |
| --- | --- | --- |
| U-STATED | Absent upstream (unchanged from APP-001) | — |
| U-ENTAILED | **ENTAILED_PROVED** (native kernel): sealed statements match; compiles with warningAsError; `leanchecker` accepts. Axioms {`propext`, `Classical.choice`, `Quot.sound`} for `weight_testBit`, `selected_weight_injective` and `solve_draft_unique`. Uses only public upstream declarations. | PENDING |
| Cross-kernel for the supplement | INCOMPLETE: not exported | — |

## 6. S6 rounding, finite and symbolic kept apart — `S6/`

| Criterion | Developer | Independent |
| --- | --- | --- |
| A6.2-F finite (APP-001) | VERIFIED_IN_SCOPE for 17 ≤ n ≤ 4096 only | PENDING |
| A6.2-S symbolic | VERIFIED_IN_SCOPE: the statement of `rounded_stage_budget` holds for all real parameters over Lean's H interval; n-coefficients equal the APP-001 row values. Prediction Y1 was not blind (X04). | PENDING |
| A6.2-E entropy error, symbolic | INCOMPLETE: no independent symbolic check; the Lean proof is kernel-checked within S3/S4 only | — |

## 7. S8-P0 pilot (item 5) — `S8P0/`

Lean interpreter (`lake env lean --run`), 120 s limit per run, 2 GiB cap above the no-op import baseline.

| Run | Exit | Answers (agree/total) | Eval q/s | Peak RSS | Developer |
| --- | --- | --- | --- | --- | --- |
| SI-4 / RD-4 | 0 / 0 | 800/800, 800/800 | 30,350 / 31,008 | 3.40 GiB | EXECUTES |
| SI-16 / RD-16 | 1 / 1 | 0/12, 0/12 | — | 3.40 GiB | **RESOURCE_EXHAUSTED (interpreter stack, "deep recursion")** |
| SI-17 / RD-17 | 0 / 0 | 12/12, 12/12 | 1.17 / 0.31 | 3.43 GiB | EXECUTES |
| SI-20 / RD-20 | 0 / 0 | 12/12, 12/12 | 1.03 / 0.32 | 3.43 GiB | EXECUTES |
| SI-24 / RD-24 | 0 / 0 | 12/12, 12/12 | 0.57 / 0.16 | 3.45 GiB | EXECUTES (RD-24 79 s) |
| SI-32 | 1 | 0/12 | — | 3.45 GiB | **RESOURCE_EXHAUSTED (interpreter stack)** after 25 s |

- No-op import: 3.40 GiB peak RSS, 2.8 s.
- 1,672 of 1,672 answered queries agree with the generator certificates; 36 queries are unanswered (stack exhaustion).
- E1 decision (Amendment-001 B2): measured n = 4 throughput of about 30,000 q/s exceeds 183 q/s, so **E1 may run exhaustively**, subject to approval of full S8.
- Pilot answers are spot checks, not S8 correctness evidence.
- Independent acceptance: PENDING.

## 8. Predictions (SEAL-002)

| ID | Outcome |
| --- | --- |
| L1–L4 | Confirmed |
| B1–B6 | Confirmed |
| X1, X3, X4 | Confirmed |
| X2 | Confirmed as stated; `opaque` constants were also found |
| X5 | No prediction made; outcomes above |
| **P1** | **REFUTED in part:** stack exhaustion at n = 16 and n = 32 |
| P2 | Confirmed for answered queries |
| **P3** | **REFUTED:** no-op import 3.40 GiB |
| P4 | Confirmed |
| P5 | Confirmed (no run hit 120 s), but three runs ended by stack exhaustion |
| U1 | Confirmed |
| Y1 | Confirmed (not blind) |

## 9. Deviations

| ID | Deviation | Handling |
| --- | --- | --- |
| D06 | Four sealed S1-lock attempts failed: the elan `-q` flag, `api.github.com` blocked, no `zstd`, depth-1 fetch without tags. | Corrections C01–C04, each committed before its re-run; logs kept in `EXPLORATORY/` |
| D07 | `s3_build.sh` exits 1 when `grep -c` counts zero warnings | Build exit codes are recorded separately; verdicts unaffected |
| D08 | `leanchecker` ran module-only; Mathlib oleans came from the CI cache | Stated in A3.3 |
| D09 | S4 backend invocation (A01), S4-R1 (A02) and the N4.3 retarget (A03) were written after the sealed `tools` phase | Each committed before execution; primary outcomes preserved |
| D10 | The first S8-P0 run aborted on a relative output path. The re-run used the absolute path to the same directory with an unchanged tool; the aborted run's `noop` logs were overwritten. | Recorded here |
| D11 | The S8-P0 memory cap is measured above the 3.40 GiB import baseline | **Awaits ratification** (Amendment-002 §6) |
| D12 | Preflight script defects fixed (C05). It is a deliverable, not a stage. | First output kept in `EXPLORATORY/` |
| D13 | The developer saw the order of a discarded packet (X06). The developer also holds the key. | The reader is the blinded party |

## 10. Next approval gate

These are decisions for the registrant:

1. **Human reading** of `reader/PACKET-001.md`, committed to `reader/HUMAN-READING-001.md`, then key release. The passphrase sits in a workspace with up to 30 days' retention; a third-party escrow can be named.
2. **Ratify or reject** the S8-P0 memory-cap interpretation (D11).
3. **S8-P0-R1** registration: a larger interpreter stack, or a compiled `lake` executable, to cover n = 16 and n = 32.
4. **S4-R2** registration for Nanoda: an export with all quotient primitives ordered after `Eq`, or a full-environment export. Also a cross-kernel export of the supplement.
5. **VPS preflight:** run `bash tools/vps_preflight.sh <build-dir> > preflight.txt` on the VPS (read-only). Measured solver-only peaks here: 4.34 GiB build RSS, about 16 GB staging. The bridge requirement stays unmeasured.
6. **Independent VPS acceptance** (S9 procedure) of the S1-lock, S3, S4, S8-P0 and supplement rows.
