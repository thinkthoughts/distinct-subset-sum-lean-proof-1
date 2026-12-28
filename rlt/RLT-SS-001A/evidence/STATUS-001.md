# RLT-SS-001A — Status after APP-001 (S1, S2, S5, S6)

| Item | Commit |
| --- | --- |
| Registration | `5393b4667ccf1feb70b2659b69df28143880e5be` (unchanged) |
| Amendment-001 | `59f252c5bd81a2f340febbe9850037b091f815c5` |
| APP-001 + SEAL-001 | `53e47c30dd19bf47638d759a380c21ad1ae501ec` (ancestor of this evidence commit) |
| Upstream | `142302de`, 53/53 files verified after every run |

All conclusions below are AI-generated (Claude, `claude-opus-5-5`) unless marked otherwise. Each human-verdict field is UNREVIEWED.

## S1 — Lightweight freeze

| Criterion | Verdict | Evidence |
| --- | --- | --- |
| S1-P1 refs | VERIFIED_IN_SCOPE | Fork `main` and `jesus-p-salas` `main` are both at `142302de` (`S1/ls-remote.txt`, 2026-12-28T17:37:01Z) |
| S1-P2 version | VERIFIED_IN_SCOPE | arXiv lists v1 only: Tue, 8 Dec 2026 16:12:21 UTC |
| S1-P3 paper bytes | VERIFIED_IN_SCOPE | v1 PDF SHA-256 `b9f8e164…aa975` (424,863 bytes, 8 pages). This matches the pre-seal download. |
| S1-P4 bridge toolchain | VERIFIED_IN_SCOPE | `leanprover/lean4:v4.34.1` at `94b7e77e…` |
| S1-P5 Mathlib | VERIFIED_IN_SCOPE | Tag `v4.28.0` is at `8f9d9cff…`, matching the solver manifest. Tag `v4.34.1` is at `d13f23b7…`, matching the bridge dependency manifest. |
| S1-P6 manifest | VERIFIED_IN_SCOPE | 53 OK |
| A1.1 full input list | INCOMPLETE | Mathlib cache archive hashes and transitive package trees are deferred (heavy staging) |
| A1.2 dual fetch | BLOCKED | Deferred under APP-001 condition 2 |
| A1.3 version/owner deviations | VERIFIED_IN_SCOPE | P07 confirmed: the paper names `jesus-p-salas/…` in future tense and gives no artifact commit. The artifact commit (2026-12-08 19:51 −0800) came after the v1 submission (16:12 UTC) and after the reported 2026-12-06 build. |
| N1.1 | BLOCKED | Needs the lock bundle |

**Resource facts for the B4 gate.**
- The multiplication repository at `94b7e77e` has 13,414 `.lean` files, 11,299 of them under `IntegerMultBounds/MathlibTM2`.
- Its guarded build script defaults to an 80 GiB RSS budget and a 3 h timeout. Its comment records a 128 GB build machine and an unguarded build that grew past 200 GB.
- `check.sh` lowers the budget to 26 GiB. Whether the full build succeeds at 26 GiB is unknown.
- The registration's figure of 26 GiB / 6 h / 40 GB is therefore unverified. It may be too low for RAM.

**Scope fact.** The upstream `Statement` claims integer multiplication in O(n (log n)^(1−κ)) on Mathlib `FinTM2` machines, for some κ > 0. In `boundary` mode the bridge assumes that statement as a hypothesis, so C7 is conditional there. Only `full` mode discharges it with the 11k-file proof.

## S2 — Preliminary static analysis

| Criterion | Verdict | Evidence |
| --- | --- | --- |
| A2.1 claim map | VERIFIED_IN_SCOPE (textual) | All 18 anchors found once each (`S2/claim_map.json`) |
| A2.2 port, level T | VERIFIED_IN_SCOPE | 15/15 replacements applied once, all inside theorem proof bodies. No header or non-proof differences across 702 + 75 declarations (`S2/port_level_T.json`). S2-P1–P3 confirmed. |
| A2.2 port, levels E and D | INCOMPLETE | Deferred to S3/S4 (Amendment B1) |
| A2.3 human verdicts | BLOCKED | Awaiting the human reader. The N2 control packet has not been built. |
| N2.1a/b, N2.2a/b | BLOCKED | Need the human-reader packet |
| Keyword scan | VERIFIED_IN_SCOPE (preliminary) | No `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `@[extern]`, `unsafe`, `partial def` or `opaque` (S2-P4 confirmed). 53 `#print axioms` lines. |
| S2-P5 | **REFUTED** | Two additional `termination_by` clauses exist, in `DistinctSums.lean` at 3746 and 3766 (the definition `mergeExact` and its recursive correctness proof `merge_exact_spec`, used by `exactSort`), besides `TapeAdapter.lean:79`. They are structural measures on list lengths, now registered for S4 review. |
| S2-P6 | VERIFIED_IN_SCOPE | No copy-name collision |
| Bridge flags | Recorded | The ported modules compile with `-Dlinter.deprecated=false` and without `warningAsError` |

## S5 — Static correspondence (`S5/S5-READING.md`)

| Item | AI preliminary reading | Human |
| --- | --- | --- |
| C1 YES/NO | FAITHFUL; the uniqueness wording is FAITHFUL_IN_PART (no uniqueness theorem) | UNREVIEWED |
| C2 positional mask | FAITHFUL; the prefix P occupies two non-contiguous position blocks | UNREVIEWED |
| C3 promise | FAITHFUL to the full-input promise; excludes zero and repeated weights | UNREVIEWED |
| C4 counted bound | FAITHFUL_IN_PART; the ledger-to-execution link is S7 | UNREVIEWED |
| Promise uses | Anchors located (391, 6568, 155, 4370, 4899); tracing still open | UNREVIEWED |

S5-P1, S5-P2 and S5-P3 confirmed. A5.1 is INCOMPLETE until the human reading; A5.2 has two recorded observations (missing uniqueness theorem, non-contiguous prefix).

## S6 — Independent numerics (`S6/s6_results.json`)

| Criterion | Verdict | Evidence |
| --- | --- | --- |
| A6.1 rows < c | VERIFIED_IN_SCOPE | Two independent methods (mpmath intervals; exact rational atanh enclosure, width 2.8 × 10⁻⁴¹). H = 0.83858009999548495…, inside the paper's and Lean's intervals. Binding rows: join = 0.4328375870 (margin 4.13 × 10⁻⁷) and cover = 0.4328348500 (margin 3.15 × 10⁻⁶). |
| Lean certificate premises | VERIFIED_IN_SCOPE | All six integer premises hold exactly. They imply `entropy_bounds`, and every `exponent_budget` inequality holds over Lean's whole interval (join margin narrows to 1.19 × 10⁻⁷). S6-P4/P5 confirmed. |
| A6.2 rounding | VERIFIED_IN_SCOPE (17 ≤ n ≤ 4096) | Zero violations of `stageLogVolumes ≤ cn + 2E + 4`, of \|log₂C(m,j) − mH\| ≤ log₂(m+1) + 3, or of the ℓ hypothesis. The worst use of the allowance is 20.7 % (n = 33). Taking h = log₂C(m,j) is justified by S5 R5 (K = C(m,j)). |
| A6.3 independence | VERIFIED_IN_SCOPE | No artifact code used. Same AI session as the analysis; this is not an independent author. |
| S6-P3 printed values | **REFUTED as stated** | The left-lists row recomputes to 0.3151272185 and rounds to 0.315127, while the paper prints 0.315128. All five printed values equal the recomputed values rounded **up** to 6 decimals, so the paper appears to print conservative ceilings. This is a convention difference, not an error. |
| N6.1 | VERIFIED_IN_SCOPE (detected) | α + 10⁻⁵ makes cover = 0.4328532 > c |
| N6.2 | INCOMPLETE | The paper gives no formula for ≈ 0.686. Stage-shape analogues give 0.548 and 0.626, which do not match. |
| C9 retuned | VERIFIED_IN_SCOPE | All five rows < 0.452. The two highest are 0.4519571 and 0.4518940, with margins of about 4 × 10⁻⁵ and 6 × 10⁻⁵. |

## Deviations

| ID | Deviation | Handling |
| --- | --- | --- |
| D01 | The PDF was downloaded and hashed once before the seal; `e1_count.c` was run before the seal | Disclosed in SEAL-001. Neither is solver execution. |
| D02 | S2-P5 refuted (extra `termination_by`) | Prediction preserved; sites added to the S4 scope |
| D03 | S6-P3 refuted under round-to-nearest | Prediction preserved; the ceiling-rounding explanation is recorded |
| D04 | The `rounded_grid.note` in `s6_results.json` says K is unidentified; the later S5 reading identifies K = C(m,j) at line 7086 | Sealed script output left unchanged; resolved here |
| D05 | S6 ran 5 min 10 s, under its registered 10 min budget, as were S1 (3 s) and S2 (2 s) | None needed |

## Next approval gate

These are decisions for the registrant:

1. Human-reader packet for S2/S5, including the blinded N2.1/N2.2 controls and the sealed key.
2. S1 heavy staging (dependency lock bundle, A1.2/N1.1).
3. VPS preflight (Amendment B4), now with the resource facts above. At least 80 GiB RAM and an RLT-OPS-001 storage budget are plausible requirements for `check.sh full`.
4. S3 solver build (4.28 only) as a smaller first step, with S8-P0 to follow.
