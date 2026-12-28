# RLT-SS-001A — Registration

**Independent Verification of Jesus Salas's Deterministic Distinct Subset Sum Algorithm (arXiv:2612.13445v1)**

| Field | Value |
| --- | --- |
| Registration ID | RLT-SS-001A |
| Programme | Reading Level Test (RLT), independent verification |
| Registrant | Dan Hawkley (thinkthoughts) |
| Registered | 2026-12-28 |
| Repository | `thinkthoughts/distinct-subset-sum-lean-proof-1` (fork) |
| Branch | `rlt-ss-001a` |
| Upstream base commit | `142302de9ce6f3c7ad69f348bb17d4f00057c064` (fork `main`, identical to `jesus-p-salas/distinct-subset-sum-lean-proof-1` `main` at registration time) |
| Upstream commit message | "Publish Lean artifact for arXiv:2612.13445v1", 2026-12-08 |
| Status | **REGISTERED — AWAITING APPROVAL.** Stages S1–S9 are unauthorized until the registrant records approval. |

## 0. Scope of this commit

This commit adds only files under `rlt/RLT-SS-001A/`:

- `REGISTRATION.md` — this document.
- `registration.json` — machine-readable stages, criteria, controls and verdict vocabulary.
- `UPSTREAM-MANIFEST.sha256` — SHA-256 of every file tracked at the upstream base commit (53 files), computed from the working tree before this registration was written.

Every upstream file remains byte-identical to `142302de`. Registration work consisted of a text-only reading of the repository and the paper. No `lake`, `lean`, `python`, `dotnet` or solver invocation took place, no dependency was fetched, and no proof, experiment or benchmark ran.

Acceptance check for the scope rule: `git diff --stat 142302de..rlt-ss-001a` lists only paths under `rlt/RLT-SS-001A/`, and `sha256sum -c rlt/RLT-SS-001A/UPSTREAM-MANIFEST.sha256` reports 53 OK.

## 1. Subject

### 1.1 Paper

*A Deterministic O\*(2^0.432838n) Algorithm for Subset Sum with Distinct Subset Sums*, Jesus Salas (independent researcher), arXiv:2612.13445v1, labelled a preliminary research note.

Headline claim (paraphrased): for n integers whose 2^n subset sums are pairwise distinct, and any target t, a deterministic algorithm returns the unique subset summing to t or reports that none exists, in O\*(2^0.432838n) time including preprocessing, on both YES and NO instances, in a bit-cost random-access model.

Parameters reported by the paper: s = 67/250, α = 117709/500000, m = ⌊αn⌋, j = ⌊sm⌋, H = H₂(s) ≈ 0.83858. The headline exponent is the maximum over five stage rows; the paper lists the kept-records-and-exact-join row 1/2 − α(H − s)/2 as 0.432838 and the cover row α(1 + H) as 0.432835.

Paper version freezing is a Stage 1 obligation (§4, S1): the v1 PDF bytes and their SHA-256 are still to be recorded. The registration reading used a stored copy of the PDF retrieved 2026-12-15.

### 1.2 Formal artifact

| Component | Toolchain | Role |
| --- | --- | --- |
| `Lean/DistinctSums.lean` (9,783 lines) | Lean 4.28.0, Mathlib `v4.28.0` (`8f9d9cff…`) | Solver, correctness, counted stage bounds, mixed-level RAM trace |
| `Lean/Arithmetic.lean` (876 lines) | same | Karatsuba multiplier, Newton quotient/remainder, tariffs |
| `LeanBridge/*.lean` (17 files) | Lean 4.34.1 via upstream project | Bit-cost RAM bridge to an external multiplication proof |
| `LeanBridge/prepare_solver.py` | Python 3 | Rewrites proof text of the two 4.28 files into a 4.34-compatible copy |
| `LeanBridge/check.sh` | Bash | Clones `platypii/integer-mult-bounds-lean` at `94b7e77e6710fe394b1a603a8f940f2f08928f45`, runs the port, compiles the bridge |
| `experiments/` | Python 3 stdlib, .NET 9 | Prototype pilot, prime audit, factored meet-in-the-middle control, evidence TSVs |

### 1.3 Claims under investigation

| ID | Claim (paper or README wording, paraphrased) | Exact Lean anchor |
| --- | --- | --- |
| C1 | YES/NO correctness on raw ordered input under the distinct-sums promise | `DistinctSums.Executable.solve_draft_spec` (`Lean/DistinctSums.lean:8000`) |
| C2 | Witness is the positional mask, bit 0 = first input item | `solveDraft`, `selectedWeight`, `packExactWitness` |
| C3 | Precondition equals full-input distinct subset sums | `DistinctSums.Distinct` (`:153`) = `Function.Injective (weight w)` |
| C4 | Counted work is O(poly · 2^0.432838n) for both branches | `solve_draft_counted_exponential` (`:8381`) |
| C5 | The RAM trace computes the same answer as the solver | `run_draft_ram_value` (`:9659`) |
| C6 | Trace charges are bounded by the counter ledger | `run_draft_ram_charges`, `draft_accounts_eq` |
| C7 | Trace cost is O(W · poly(L) · 2^0.432838n) with a verified multiplication backend | `AlteaLeanBridge.upstream_word_solver_exponent` (`LeanBridge/UpstreamProof.lean:53`), plus `upstream_indexed_solver_exponent`, `upstream_measured_solver_exponent` |
| C8 | Axiom footprint is `propext`, `Classical.choice`, `Quot.sound` | `#print axioms` lines in `UpstreamProof.lean`, `Audit.lean` |
| C9 | Retuned split m = ⌊0.1684n⌋ gives stage estimates under 0.452 with Karatsuba | `AlteaLeanBridge.retuned_karatsuba_numbers` |
| C10 | Pilot: two batches of 32 items, 57 bits; prototype work slightly below the factored meet-in-the-middle control | `experiments/Evidence/*.tsv`, `experiments/baseline/` |

Claims C1–C10 are the registered scope. Any further claim found during S2 enters the claim map with a new ID and an `UNREGISTERED_AT_START` flag.

## 2. Verification layers

Each stage verdict names the layer it addresses. A verdict in one layer carries no weight in another.

| Layer | Question | Typical evidence |
| --- | --- | --- |
| **L1 Mathematical correctness** | Does the algorithm, as described in the paper, decide distinct-sums Subset Sum correctly, and does the exponent analysis hold? | Pen-and-paper review, independent numerical recomputation |
| **L2 Formal proof validity** | Do the named Lean theorems typecheck in pinned kernels, with a recorded transitive axiom set? | Native Lean replay, `leanchecker`, Nanoda, OxiLean, axiom inventory |
| **L3 Specification correspondence** | Do the Lean statements say what the paper claims (problem, promise, witness, exponent, model)? | Statement-by-statement reading, negative-control statements |
| **L4 Resource accounting** | Do counters, traces and tariffs account for the work the executable algorithm performs? | Counter-to-code audit, instrumented replay, planted miscount controls |
| **L5 Machine execution** | What does compiled code actually do on a real machine (outputs, time, memory)? | Exhaustive small tests, baselines, VPS measurements |

**Fixed non-claims.** Regardless of outcome, RLT-SS-001A makes no statement about:

- unrestricted Subset Sum (instances with colliding subset sums), which stays outside scope;
- native machine-level performance as an asymptotic fact — L5 measurements are finite observations at the registered sizes;
- P vs NP, ETH or lower bounds of any kind;
- novelty or priority relative to Austrin–Kaski–Koivisto–Nederlof (randomized 0.3399 on the same promise, as the paper itself notes), Li–Ye, Jain or Horowitz–Sahni;
- the correctness of the external multiplication proof beyond its role as a pinned, kernel-checked dependency.

## 3. Preliminary observations from the registration reading

These come from reading source text only. They are **hypotheses to be tested**, registered so later stages cannot quietly drop them. None is a finding.

| ID | Observation | Stage | Layer |
| --- | --- | --- | --- |
| P01 | Correctness (C1) is proved in Lean 4.28; the runtime theorem (C7) is proved in Lean 4.34.1 over a **rewritten copy** produced by `prepare_solver.py`. Correspondence between the two copies needs proof that only proof terms changed and every definition is identical. | S2, S3 | L2, L3 |
| P02 | `runDraftRAM` builds its trace from counts that the solver code itself returns (e.g. `(binaryRecords _).2`, `.words (baseWords …)`). The README states that the paper, not Lean, explains how counters account for the functional algorithm's ordinary operations. | S7 | L4 |
| P03 | `W` (ordinary word-operation tariff) is a universally quantified parameter `1 ≤ W`. The headline O\* bound needs W ≤ poly(L) as a model assumption. | S2, S7 | L3, L4 |
| P04 | The multiplication backend is existential (`∃ multiplier A`), inherited from the upstream existential machine; constants and machine preprocessing are outside the stated bound. | S2, S7 | L3, L4 |
| P05 | The 0.432838 exponent depends on a quasi-linear multiplication tariff. With Karatsuba at the original split the paper reports ≈ 0.686. | S6, S7 | L1, L4 |
| P06 | The paper's stage rows sit within roughly 10⁻⁶ of the headline (0.432835 vs 0.432838, as reported), so rounding and entropy interval bounds are material to the exponent. | S6 | L1, L2 |
| P07 | The paper cites the artifact at `jesus-p-salas/distinct-subset-sum-lean-proof-1` with future tense ("will host") and gives no commit; the commit hash it does give (`94b7e77e…`) belongs to the multiplication dependency. Commit `142302de` (2026-12-08) post-dates the reported local build (2026-12-06). | S1 | L3 |
| P08 | `TapeAdapter.lean` runs machines by well-founded recursion on `Nat.find` with an erased termination proof (`haltRank`). Its use inside cost theorems needs review. | S4, S7 | L2, L4 |
| P09 | `check.sh full` executes `scripts/build-lean-guarded.py` from the third-party upstream clone, with a default 26 GiB budget. This crosses a trust boundary and needs isolation. | S3, S9 | L5 |
| P10 | `solveDraft` uses direct 2^n enumeration for n < 17; the small branch's correctness proof does not consume the promise. | S5 | L1, L3 |
| P11 | The paper states a weaker promise (injectivity on P ∪ A only) in prose; the Lean theorem keeps the full-input promise. Only the full-input version is in scope for L2. | S5 | L3 |
| P12 | `noncomputable section` wraps `DistinctSums.lean`. Executability of `solveDraft` under `#eval` or compilation is to be established, never assumed. | S3, S8 | L5 |
| P13 | The paper's pilot is two batches at n = 32. No asymptotic inference is permitted from it. | S8 | L5 |

## 4. Stages

Each stage has its own approval gate. A stage starts only after the registrant records approval for it in `APPROVALS.md` (to be created at approval time). Outputs land under `rlt/RLT-SS-001A/evidence/S<k>/` unless S9 directs them to the sealed archive.

### S1 — Freeze upstream commits, dependencies, toolchains and paper version

**Objective.** Fix every input so all later stages refer to the same bytes.

**Procedure.**
1. Record fork and upstream refs (`git ls-remote`), confirm `142302de` on both.
2. Download arXiv:2612.13445**v1** PDF and source tarball; record SHA-256, size, arXiv listing date and version history. Record any later version as a separate, unanalysed artifact.
3. Record Lean toolchains (4.28.0; 4.34.1 as resolved by the upstream project), elan version, every `lake-manifest.json` package rev for both projects, Mathlib cache archive hashes, the multiplication repo at `94b7e77e…` with its own manifest, Python and .NET SDK versions.
4. Produce a dependency lock bundle: tarballs of every git dependency at its pinned rev, hashed.

**Acceptance criteria.**
- A1.1 `freeze.json` lists every input with a SHA-256 or a full 40-character git rev.
- A1.2 Two independent fetches of each git dependency yield identical tree hashes.
- A1.3 The v1 PDF hash is recorded; a mismatch between README link, paper text and repository on version or owner is logged as a deviation (P07).

**Negative control.** N1.1 Substituting a one-commit-later Mathlib rev is detected by the freeze check.

### S2 — Map paper claims to exact Lean declarations and assumptions

**Objective.** A claim-to-declaration map at the level of fully qualified names, statement text and hypotheses.

**Procedure.**
1. For C1–C10, extract the elaborated statement (`#check` with `pp.all` options in S3's replay environment, text extraction here), every hypothesis, every implicit model parameter (W, allowance, A, C, tariffs).
2. Map each paper theorem, lemma and table row to a declaration or record `NO_FORMAL_COUNTERPART`.
3. For P01, diff every `def`, `structure`, `abbrev` and `instance` between the 4.28 sources and the `prepare_solver.py` output, showing that the rewrite touches only proof terms.
4. Classify each claim's correspondence: FAITHFUL, FAITHFUL_IN_PART, UNFAITHFUL, DISPUTED, UNREVIEWED.

**Acceptance criteria.**
- A2.1 Every C-claim has either a declaration with quoted statement or an explicit `NO_FORMAL_COUNTERPART`.
- A2.2 The port diff is complete and machine-checked (token-level diff of non-proof declarations is empty, or each difference is listed).
- A2.3 Correspondence verdicts are given by the registrant as human reader for C1, C3, C4, C7; AI-produced readings are labelled as such and never count as the independent reading.

**Negative controls.**
- N2.1 A deliberately weakened statement (promise replaced by `True`, or exponent constant changed to 0.5) is classified UNFAITHFUL by the procedure.
- N2.2 A kernel-checked but strictly weaker statement (e.g. bound for n ≥ 10⁶ only) is never classified FAITHFUL.

### S3 — Independently replay the solver and arithmetic bridge

**Objective.** Rebuild both projects from the frozen bundle in a clean environment.

**Procedure.**
1. Clean container per toolchain, network disabled after dependency staging from the S1 bundle.
2. Build `Lean/` (4.28.0) with `-DwarningAsError=true` where the upstream build allows it; record warnings.
3. Run `check.sh boundary`, then `check.sh full`, with `build-lean-guarded.py` reviewed and hashed beforehand (P09).
4. Run `lake env leanchecker` on `DistinctSums`, `Arithmetic` and `UpstreamProof`.
5. Record wall time, peak RSS, disk use and every `#guard` result in `Audit.lean`.

**Acceptance criteria.**
- A3.1 Both builds finish with exit 0 and every `#guard` passes.
- A3.2 `.olean` hashes from two clean replays agree, or the non-determinism is located and explained.
- A3.3 `leanchecker` reports success for all three modules.

**Negative controls.**
- N3.1 A copy of `DistinctSums.lean` with one proof replaced by `sorry` fails under `warningAsError`.
- N3.2 A copy with a flipped inequality in `solve_draft_spec`'s statement fails to typecheck.

Controls run on copies in a scratch directory outside the repository; upstream paths stay untouched.

### S4 — Transitive axiom inventories and OxiLean/Nanoda verification

**Objective.** Establish the axiom footprint and cross-kernel status of the headline declarations without substituting checkers for one another.

**Procedure.**
1. Transitive axiom inventory for C1, C4, C5, C6, C7 (and their three variants), C9: every axiom, `opaque`, `implemented_by`, `extern`, `partial`, `unsafe`, `Lean.ofReduceBool`/`native_decide` use in the dependency cone, including Mathlib and the multiplication proof.
2. Export the same declarations with `lean4export` at the pinned toolchains.
3. Check each export with Nanoda (identified build, digest independently measured) and OxiLean.
4. Record each backend separately: ACCEPTED, REJECTED, UNSUPPORTED (with diagnostic), RESOURCE_EXHAUSTED, ERROR.

**Acceptance criteria.**
- A4.1 Axiom inventory for each target equals `{propext, Classical.choice, Quot.sound}`, or every extra item is listed and assessed.
- A4.2 Inventory covers literal and dependency closure (per RV-DEV-017/018 practice); any unassessed dependency keeps the stage INCOMPLETE.
- A4.3 Each backend outcome is recorded as returned. An UNSUPPORTED or failed backend stays recorded as such; native Lean acceptance never fills its place, and backend agreement never counts as correctness beyond kernel acceptance.

**Negative controls.**
- N4.1 A synthetic export containing an added `axiom` is flagged by the inventory.
- N4.2 A synthetic export using `native_decide` is flagged.
- N4.3 A corrupted export (one byte changed in a proof term) is rejected or errors in each backend that accepts the original.

### S5 — Audit YES/NO correctness, witness reconstruction and the distinct-subset-sums precondition

**Objective.** Confirm that C1–C3 say the right thing, and probe the promise boundary.

**Procedure.**
1. Read `solve_draft_spec`: YES ⇒ mask in range with exact sum; NO ⇔ no in-range mask sums to target. Confirm uniqueness follows from `Distinct`.
2. Confirm `Distinct` quantifies over all 2^n subsets of the ordered input (P11), and that index order, duplicate weights, negative weights and zero weights are handled as stated.
3. Inspect the small branch (P10) and the n = 17 threshold.
4. Trace witness reconstruction `packExactWitness` back to input order.
5. Review the three uses of the promise named in the paper (Lemma 1 zero differences, exact join uniqueness, NO certificate).

**Acceptance criteria.**
- A5.1 Each of the five items has a written reading with line references.
- A5.2 Any mismatch between the paper's informal promise and `Distinct` is recorded as a correspondence finding.

**Negative controls.**
- N5.1 Behaviour on promise-violating inputs is *observed* in S8 and labelled `OUT_OF_PROMISE`; it is never counted against C1 and never counted in its favour.

### S6 — Independently verify the numerical exponent and rounding bounds

**Objective.** Recompute every stage row and margin with exact or certified interval arithmetic, independently of the author's Lean proof.

**Procedure.**
1. Recompute H₂(67/250) with certified intervals (e.g. `mpmath` interval arithmetic or exact rational bounds on ln).
2. Recompute all five stage rows at the original split and the retuned split, plus the Karatsuba aggregate (≈ 0.686 reported).
3. Verify floor-rounding effects of m = ⌊αn⌋, j = ⌊sm⌋, `outsideLeft` and `Nat.log2` terms for all n in a registered range (17 ≤ n ≤ 4096) and symbolically for large n.
4. Compare with the Lean constants `432838/1000000`, `117709/500000`, `67/250`.

**Acceptance criteria.**
- A6.1 Each stage row has a certified enclosure; the maximum enclosure upper bound is ≤ 0.432838.
- A6.2 Every rounding loss is absorbed into the polynomial factor with an explicit bound, or reported as an exponent deficit.
- A6.3 The recomputation uses code and libraries independent of the artifact.

**Negative controls.**
- N6.1 Perturbing α upward by 10⁻⁵ produces a computed exponent above 0.432838.
- N6.2 Replacing the quasi-linear tariff with Karatsuba reproduces an exponent near the paper's 0.686.

### S7 — Executable algorithm vs counters, tariffs and claimed runtime

**Objective.** Determine what the formal runtime theorem measures, and how closely that tracks the work an implementation performs.

**Procedure.**
1. For every `.words k` and counter in `runDraftRAM` and `draftAccounts`, locate the computation it charges and classify: STRUCTURAL (count derived from the same traversal), DECLARED (count supplied as a formula), UNCHARGED (work present without a charge).
2. Check P02: list each functional operation in `solveDraft` (list construction, sorting, `find?`, `ZMod` arithmetic, `List.map`, binary search) and show where it is charged, with its tariff.
3. Check that the trace in `runDraftRAM` belongs to the same program whose value is `solveDraft` (C5) and that the cost theorem quantifies over that same trace.
4. Assess model assumptions P03, P04, P08: word size, W, address-width charges, existential backend, erased termination.
5. Instrumented replay (approval required, runs under S8 budgets): an independent re-implementation of the counters in a separate language, compared with Lean `#eval` counter values on the S8 instances.

**Acceptance criteria.**
- A7.1 Every charge site classified; every UNCHARGED operation listed with an estimate of its cost.
- A7.2 Lean counter values and independent counter values agree exactly on every S8 instance where both are available.
- A7.3 The report states the runtime claim in each layer separately: L2 (what Lean proves about the trace), L4 (whether the trace is a faithful ledger), L5 (measured).

**Negative controls.**
- N7.1 A planted counter omission (one `.words` term deleted in a copy) produces a disagreement with the independent counter.
- N7.2 A planted over-charge is detected likewise.

### S8 — Exhaustive small-instance tests, independent baselines, planted-fault controls

**Objective.** Finite execution evidence (L5) at registered sizes.

**Registered test families.**

| Family | Instances | Purpose |
| --- | --- | --- |
| E1 Exhaustive tiny | all weight vectors with entries in [−8, 8], n ≤ 5, every reachable target ± 1 | small-branch correctness |
| E2 Threshold | n ∈ {16, 17, 18}, 200 random distinct-sums instances each, 4 targets per instance (2 YES, 2 NO) | branch switch |
| E3 Structured distinct | powers of two, Conway–Guy sequence, shifted powers, n ≤ 24 | adversarial promise-satisfying inputs |
| E4 Upstream fixture | `experiments/Evidence/lattice-scale-inputs.jsonl` as frozen | reproduction of the author's ledger |
| E5 Out-of-promise | inputs with one collision, n ≤ 20 | `OUT_OF_PROMISE` observation only |

**Independent baselines.** B1 brute-force enumeration (Python, independent author); B2 Horowitz–Sahni meet-in-the-middle (C, independent author); B3 the author's factored MITM control, rebuilt from source, reported separately from B1/B2.

**Planted-fault controls (on copies only).** F1 off-by-one in the n ≥ 17 threshold; F2 wrong bit order in witness packing; F3 dropping one residue from the cover; F4 a prime with insufficient score; F5 a counter omission (shared with N7.1). Each must be detected by B1/B2 disagreement or by counter disagreement.

**Acceptance criteria.**
- A8.1 Zero disagreements between `solveDraft` and B1 on all in-promise instances of E1–E4.
- A8.2 Every planted fault F1–F5 detected; an undetected fault makes the test suite INCOMPLETE.
- A8.3 Instance sets, seeds and expected outputs are sealed (S9) before execution.
- A8.4 Measured times are reported as finite observations at each n, with no fitted asymptotic exponent presented as verification.

### S9 — Independent VPS acceptance procedures and sealed evidence

**Objective.** A procedure an independent operator can run on the registrant's VPS to reproduce S3–S8 from sealed inputs.

**Requirements.**
1. Sealed inputs: `freeze.json`, dependency bundle, instance sets and expected outputs, planted-fault patches, independent baselines, each with SHA-256, committed (or archived, for large items) before any execution.
2. Isolation: non-root user, network off after staging, per-run cgroup memory and CPU limits, third-party build scripts (P09) executed only inside the sandbox.
3. Acceptance script that verifies seals, runs each stage, and emits a status matrix with one row per acceptance criterion.
4. Evidence archive encrypted and stored per RLT-OPS-001 (offsite copy plus registrant-controlled disk), with retention per the standing policy.
5. Reproduction, deviation adjudication and final acceptance are reported as three separate parts.

**Acceptance criteria.**
- A9.1 An operator other than the developer session completes the procedure from sealed inputs alone.
- A9.2 Status matrix shows each criterion as PASS, FAIL, INCOMPLETE, UNSUPPORTED or NOT_APPLICABLE, with no criterion silently omitted.
- A9.3 Developer results and acceptance results are kept in distinct files with distinct signatures or digests.

## 5. Verdict vocabulary

| Verdict | Meaning |
| --- | --- |
| VERIFIED_IN_SCOPE | Criterion met within the registered layer and scope |
| CONTRADICTED | Independent evidence establishes a defect |
| INCOMPLETE | Evidence missing, unresolved or unassessed |
| UNSUPPORTED | A tool or backend cannot process the input; recorded with its diagnostic |
| RESOURCE_EXHAUSTED | Timeout or memory limit reached; kept distinct from FAIL |
| NOT_APPLICABLE | Criterion has no object in this artifact, with reason |
| BLOCKED | Waiting on an approval or prerequisite |

Correspondence verdicts (S2, S5): FAITHFUL, FAITHFUL_IN_PART, UNFAITHFUL, DISPUTED, UNREVIEWED. A kernel-accepted statement never receives FAITHFUL automatically.

## 6. Resource requirements (proposed, for approval)

| Item | Estimate | Proposed budget |
| --- | --- | --- |
| Lean 4.28 + Mathlib cache and build | ~6–8 GB disk, 8 GB RAM | 1 h wall, 16 GiB RAM |
| Bridge 4.34.1 `full` (thousands of upstream modules) | upstream default 26 GiB build budget; tens of GB disk | 6 h wall, 26 GiB RAM, 40 GB disk, one-time storage approval required under RLT-OPS-001 |
| Exports + Nanoda + OxiLean | export size unknown before S1 | 2 h per backend, 16 GiB RAM, timeout per declaration 30 min |
| S6 numerics | negligible | 10 min |
| S8 tests | E1–E5 at n ≤ 24 | 2 h total, 120 s / 2 GiB per Lean `#eval` run |
| Evidence | — | 2 GB cap in repository-adjacent archive; large artifacts referenced by hash |

The full bridge build may exceed the current VPS headroom. If the 20 GB reserve cannot be maintained, S3-full and S4 for C7 stay BLOCKED pending a storage approval.

## 7. Limitations

- The registration reading is text-only. Observations P01–P13 may be mistaken.
- L2 results establish what the kernel accepts about the stated declarations; L3 judgements rest on human reading and stay open to dispute.
- The cost theorems live in a model chosen by the author (mixed-level RAM, explicit charges, existential backend). RLT-SS-001A can assess that model's internal coherence and its fit to the paper; whether it reflects physical machines is an L5 question answered only at finite sizes.
- The external multiplication proof is treated as a pinned dependency whose kernel acceptance is checked in S4; its mathematical content is outside this investigation.
- Small-instance testing reaches sizes far below where the asymptotic advantage could appear, and so speaks to correctness, not to runtime.
- AI assistance (Claude) prepared this registration; AI-authored readings are labelled and never count as independent review.

## 8. Upstream preservation and communication

- Upstream files stay byte-identical; the manifest check is part of every stage's acceptance.
- Faults and probes are applied to copies outside the repository tree.
- `main` stays unchanged; no merge, pull request, upstream issue, release or author contact without separate approval.

## 9. Approval gate

The registrant records one of the following for each stage in `APPROVALS.md`: APPROVED, APPROVED_WITH_CONDITIONS (listed), DEFERRED, REJECTED. Suggested order: S1 → S2 → S6 → S5 → S3 → S4 → S7 → S8 → S9 (S2, S5, S6 need no builds).
