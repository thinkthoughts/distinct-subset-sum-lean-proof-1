# RLT-SS-001A — Amendment 002

| Field | Value |
| --- | --- |
| Amends | Registration `5393b466`, Amendment-001 `59f252c5` |
| Against evidence | `ac6c0f483512a2b8ddf556822bad9ed17322090a` |
| Date | 2026-12-28 |
| Requested by | Dan Hawkley (registrant), with APP-002 |
| Unchanged | `REGISTRATION.md`, `registration.json`, `UPSTREAM-MANIFEST.sha256`, `AMENDMENT-001.md`, all upstream files, all APP-001 evidence |

## 1. Uniqueness: two separate questions

The APP-001 reading found that `solve_draft_spec` leaves uniqueness unstated. The amendment separates two claims:

- **U-STATED** — some upstream theorem states uniqueness. Status: **absent** (S5 R1). This is a fact about the artifact's statements.
- **U-ENTAILED** — uniqueness follows logically from upstream definitions and the existing specification under the `Distinct` hypothesis. This is a mathematical question, independent of whether anyone wrote it down.

U-ENTAILED is assessed by a **supplemental proof** `RLT.SS001A.Supplement` in `rlt/RLT-SS-001A/supplement/Uniqueness.lean`. It imports the upstream `DistinctSums` module unchanged, uses only public upstream declarations, and is authored by the RLT developer session (Claude), not by the upstream author. It never counts as an upstream result. Its theorem statements are sealed before proof work begins, and the proof may change but the sealed statements may not. Verdict vocabulary: `ENTAILED_PROVED` (kernel-checked, axioms recorded), `ENTAILED_UNPROVED` (attempt failed; no conclusion either way), `NOT_ENTAILED` (counterexample under the hypotheses).

The S5 C1 reading becomes: YES/NO correspondence as read in APP-001; uniqueness wording FAITHFUL_IN_PART **as stated**, with U-ENTAILED recorded separately.

## 2. Rounding: finite and symbolic verification kept apart

A6.2 is split:

- **A6.2-F (finite)** — the rounded stage budget, binomial entropy error bound and ℓ hypothesis checked at every integer n in a stated range. APP-001 result: VERIFIED_IN_SCOPE for 17 ≤ n ≤ 4096. This establishes nothing for n > 4096.
- **A6.2-S (symbolic)** — the statement of `rounded_stage_budget` is true for **all** real parameters satisfying its hypotheses. Independent method: exact elimination of linear forms with H-affine rational coefficients over Lean's entropy interval (`tools/s6_symbolic.py`), under the APP-001 S6 approval.
- **A6.2-E (entropy error, symbolic)** — the bound |log₂C(m,j) − mH| ≤ log₂(m+1) + 3 for every m. Independent symbolic verification is outside this amendment. Its Lean proof is covered only by kernel checking in S3/S4.

Reports never merge A6.2-F into A6.2-S.

## 3. Pre-seal observations are exploratory evidence

Anything observed before the seal for its stage is classed **EXPLORATORY**. That covers the APP-001 pre-seal items (D01) and the APP-002 environment probes, and the class is kept in `evidence/EXPLORATORY/`. Exploratory items may motivate registrations. They never satisfy an acceptance criterion and are never re-labelled as sealed results.

## 4. Two statuses for every criterion

Every result row now carries:

- **Developer status** — what this session (Claude) established, in the verdict vocabulary of the registration;
- **Independent acceptance status** — PENDING until an operator other than the developer session reproduces it from sealed inputs (S9 practice), then ACCEPTED / NOT_ACCEPTED / ACCEPTED_SCOPED.

Developer VERIFIED_IN_SCOPE never implies independent acceptance.

## 5. Blinded human-reader packet

- **Packet:** `reader/PACKET-001.md`. It holds 12 items in a secretly seeded random order, mixing genuine upstream statements with **fresh controls**. The controls are new mutations; none of them appears in Amendment-001 A1/A2. Items carry neutral IDs and no names or line numbers.
- **Control definitions, seed and key:** stored separately from the public branch. The plaintext is held in the developer workspace. An encrypted copy (AES-256, PBKDF2) is on branch `rlt-ss-001a-sealed`, and its passphrase is held only in the workspace. The public seal records SHA-256 of the plaintext key and of the controls file.
- **Reader instructions:** judge each item against the paper claim it lists, without consulting the Lean sources or the sealed branch; record verdicts in `reader/HUMAN-READING-001.md`; commit; then request the key.
- **Known limits (recorded):**
  - Variants of the same base statement appear side by side, so comparison can reveal mutations.
  - The sources are public, so blinding rests on the reader not consulting them.
  - The workspace holding the passphrase keeps files for up to 30 days. The reading should be completed within that window, or the passphrase escrowed with a third party the registrant names.
- **Control kernel status:** UNASSESSED. No attempt to prove any control is authorized.

## 6. S8-P0 executability and throughput pilot (definition)

| Item | Definition |
| --- | --- |
| Question | Does `solveDraft` evaluate (Lean interpreter, `lake env lean --run`), and at what throughput, at n ∈ {4, 16, 17, 20, 24, 32}? |
| Instances | Seeded and public (S8-P0 is not blind). **SI**: superincreasing random positive weights, distinct by construction, NO targets certified greedily. **RD**: random 3n-bit signed weights for n ≤ 24, distinctness and NO targets certified by exhaustive C enumeration. |
| Per run | One process per (family, n), wall limit 120 s. |
| Memory cap | 2 GiB is applied to RSS **above** the measured RSS of a no-op run that imports the same modules. Total peak RSS is also recorded. This interprets the registered "2 GiB per run" as evaluation memory, because Mathlib import alone may approach that figure. **This interpretation is a deviation awaiting the registrant's ratification.** |
| Checks | Returned YES masks are verified by direct summation; NO answers against generator certificates. These are spot checks for the pilot and are not S8 correctness evidence. |
| Output | Throughput (queries/s) per n, import overhead, peak RSS, answers, and the E1 decision: exhaustive if measured n = 4 throughput supports 492,573 queries in 45 min (≥ 183 q/s), otherwise the B2 subsample rule. |

## 7. Resources

- The 80 GiB figure in `build-lean-guarded.py` is the upstream default for a 128 GB machine. It is **not** a registered requirement.
- The solver-only work in APP-002 runs in a 7 GiB / 2-core / no-swap workspace. Its measured peak RSS and disk use are recorded as evidence for the B4 decision.
- The full bridge requirement stays **unknown until measured** by the VPS preflight (`tools/vps_preflight.sh`, read-only) and, if approved, a measured build.

## 8. Scope of S3/S4 in APP-002

Both stages are **solver-only**: the Lean 4.28 project `Lean/` (`DistinctSums`, `Arithmetic`) and its pinned Mathlib dependencies. The 4.34.1 bridge, the multiplication proof and claims C7–C9's bridge parts stay deferred.

S4 cross-kernel targets:
- `solve_draft_spec`, `solve_draft_counted_exponential`, `run_draft_ram_value`, `run_draft_ram_charges`, `draft_accounts_eq`, `exponent_budget`, `rounded_stage_budget`;
- the Arithmetic correctness theorems `karatsuba_correct` and `newton_quot_rem_correct`;
- the supplemental uniqueness theorems, reported in a separate row.

Backends: native Lean `#print axioms` plus a transitive cone walk; `leanchecker` (S3); `lean4export` (branch `bump_to_v4.28.0`, pinned by SHA) feeding Nanoda (`ammkrn/nanoda_lib`, pinned) and OxiLean (`cool-japan/oxilean`, pinned). Each backend outcome is recorded as returned; no backend stands in for another.
