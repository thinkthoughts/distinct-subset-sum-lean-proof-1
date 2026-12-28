# RLT-SS-001A — Amendment 001

| Field | Value |
| --- | --- |
| Amends | `REGISTRATION.md` at registration commit `5393b4667ccf1feb70b2659b69df28143880e5be` |
| Date | 2026-12-28 |
| Requested by | Dan Hawkley (registrant) |
| Effect | Supersedes the cited clauses of the registration; every other clause stands. The registration text, `registration.json` and `UPSTREAM-MANIFEST.sha256` remain byte-identical to `5393b466`. |
| Upstream | Base `142302de9ce6f3c7ad69f348bb17d4f00057c064`, files unchanged |

Precedence rule: where this amendment and the registration differ, the amendment governs. Superseded clauses stay in the registration as historical record.

---

## Part A — Five registration corrections

### A1. N2.1 (S2 negative control) — direction of the planted statement change

**Defect.** N2.1 grouped two opposite mutations under "deliberately weakened statement". Replacing the promise `distinct` with `True` drops a hypothesis, which *strengthens* the theorem (correctness on every input, including colliding inputs). Such a statement is presumably false; a kernel would reject any proof of it, so it can never appear as a kernel-accepted statement awaiting correspondence review. Changing the exponent constant to 0.5 genuinely weakens the bound. The control as written therefore mixed a false strengthening with a provable weakening, and tested the reading procedure only for the second.

**Correction.** N2.1 is replaced by two separately labelled controls:

- **N2.1a (weakened, plausibly provable).** Variants that a kernel could accept, each carrying less information than the paper claims: (i) exponent constant `1/2` in `solve_draft_counted_exponential`; (ii) the NO clause of `solve_draft_spec` reduced to the implication `ans = none → ¬∃ …` alone; (iii) the YES clause with `selectedWeight weights k = target` removed. Expected classification: UNFAITHFUL or FAITHFUL_IN_PART, never FAITHFUL.
- **N2.1b (strengthened, presumably false).** Variants with the promise removed or replaced by `True`. Expected handling: the reader flags them as asserting more than the paper claims (classification UNFAITHFUL). Their kernel status stays UNASSESSED until S3 is approved; no attempt to prove them is authorized.

### A2. N2.2 (S2 negative control) — an eventual bound is faithful to O\*

**Defect.** N2.2 offered "bound for n ≥ 10⁶ only" as an example of a strictly weaker statement that must never be classified FAITHFUL. An O\*(·) claim is an eventual (asymptotic) claim. A bound holding for all n ≥ N₀ with explicit constants matches it, so classifying that variant UNFAITHFUL would itself be a reading error.

**Correction.** N2.2 is replaced by:

- **N2.2a (genuinely weaker, negative control).** (i) The cost bound stated for YES instances only (adds the hypothesis `∃ k < 2^n, selectedWeight weights k = target`); (ii) a bound on the join stage alone, omitting preprocessing; (iii) correctness stated only for `weights.length < 17`. Expected: never FAITHFUL.
- **N2.2b (positive control).** The counted bound restricted to `n ≥ 10⁶` with explicit constants. Expected: FAITHFUL or FAITHFUL_IN_PART with respect to the O\* claim, and never UNFAITHFUL on the ground of the threshold alone.

### A3. F1 (S8 planted fault) — the threshold fault is invisible to output comparison

**Defect.** For n < 17, `solveDraft` uses direct enumeration (`findDraftRow` over `binaryRecords`), which is correct at every n. Moving the `17 ≤ weights.length` threshold by one changes which branch runs on n = 16 or 17. Both branches are expected to return correct answers, so output baselines B1/B2 are expected to miss F1. Under A8.2 an undetected planted fault makes the suite INCOMPLETE, so the registration guaranteed its own incompleteness.

**Correction.**
- F1 is reclassified as a **branch-and-cost fault**. Its registered detectors are (a) branch identification (`17 ≤ length`) recorded per run, and (b) the work counter `solveDraftWork`/`draftAccounts`, compared with the independent counter of S7. Output comparison is registered as an **expected miss** for F1 and does not count against A8.2.
- A new output-visible fault **F6** is added: in a copy of `packExactWitness`, swap the radix factors of `outerRight` and `innerRight`. Expected detection: B1/B2 disagreement on YES instances with n ≥ 17.
- A8.2 now reads: every planted fault is detected by its *registered* detector; a fault missed by a detector registered as an expected miss is recorded and leaves A8.2 unaffected.

### A4. S8 — baseline and execution feasibility

**Defects.**
1. B1 (brute force in Python) on E4 (n = 32) needs 2³² subset sums per instance. That is far beyond the 2 h S8 budget.
2. The registration presumed `solveDraft` can be executed through Lean `#eval` within 120 s per run. `DistinctSums.lean` is wrapped in `noncomputable section` (P12), and executability at n = 17–32 is unestablished.
3. "Independent author" was undefined. The parties available to write baselines are the registrant and AI sessions, so independence has to be a recorded property, never assumed.

**Corrections.**
- **S8-P0 (new feasibility pilot, requires separate approval).** Establish whether `solveDraft` compiles and evaluates, and measure throughput at n ∈ {4, 16, 17, 20, 24, 32} under a 120 s / 2 GiB cap. Families are sized from these measurements *before* sealing. If evaluation is infeasible at some n, the families at that n are marked NOT_APPLICABLE for Lean execution, with reason.
- **B1** becomes brute-force enumeration in C, used for n ≤ 24 only.
- **B2** (Horowitz–Sahni meet-in-the-middle, C) is the reference for 25 ≤ n ≤ 40, including E4.
- **E4** answers are additionally checked by recomputing the recorded mask's sum directly.
- **Independence record.** Every baseline records its author identity (person, or AI model and session), the materials that author saw, and whether it saw the upstream solver. A baseline written by any AI session is never labelled independent of the AI analysis, and author-written controls (B3) stay a separate column.

### A5. S9 — sealing must precede execution

**Defect.** Sealing was placed in S9, the final stage, while A8.3 required S8 inputs to be "sealed (S9) before execution". Read literally, sealing would occur after the S3–S8 executions it is meant to precede.

**Correction.**
- A **per-stage seal (SEAL-k)** precedes every executing stage k. It consists of a commit containing, or hashing, every input, script, fixture, planted-fault patch, expected outcome and prediction for stage k. The seal commit must be an ancestor of every evidence commit for stage k, and no stage-k evidence may be produced before its seal commit is pushed.
- Material that must stay blind to a reviewer (expected outputs for planted faults, reviewer challenge sets) is sealed by SHA-256 in the repository, with its contents in the encrypted private archive (RLT-OPS-001).
- S9 keeps only independent VPS acceptance: reproduction, deviation adjudication and final acceptance, reported in three parts.

---

## Part B — Additional amendments

### B1. P01 strengthened — three levels of port correspondence

The 4.28 → 4.34.1 port is assessed at three distinct levels, each with its own verdict:

| Level | Question | Evidence | Stage |
| --- | --- | --- | --- |
| **T — textual** | Does `prepare_solver.py` change only text inside proofs, leaving every declaration header, `def` body, `structure`, `abbrev` and `instance` byte-identical? | Static diff of source text | S2 (approved) |
| **E — elaborated** | After elaboration in each toolchain, do the definitions and theorem types consumed by the bridge produce the same kernel terms, modulo universe and auxiliary names? | `lean4export` of both copies, structural comparison of definition values and theorem types | S3/S4 (deferred) |
| **D — dependency** | Do the constants those terms reference (Mathlib and core definitions such as `Nat.clog`, `List.find?`, `ZMod`, `Real.log`, `Real.binEntropy`) carry the same meaning in Mathlib `v4.28.0` and in the 4.34.1 Mathlib that the bridge resolves? | Transitive comparison of referenced constants; any change in a referenced definition is listed and assessed | S4 (deferred) |

Textual identity (T) never establishes E or D. A definition with identical source text can elaborate differently when a referenced constant, a coercion, a default instance or notation changes between Mathlib versions. Until E and D are assessed, the C7 runtime theorem is recorded as **proved about the 4.34.1 copy**, with its correspondence to the 4.28 solver of C1 **UNASSESSED**. The bridge's use of `-Dlinter.deprecated=false` without `warningAsError` for the two ported modules is also recorded, since deprecation warnings are a signal of exactly this drift.

### B2. E1 reconciled with the execution budget

A pre-registration count (exact enumeration in C, `tools/e1_count.c B n`, run 2026-12-28 before sealing; it counts only, with no solver involved) showed:

| n | entries | vectors | distinct-sums vectors | queries (each subset sum, and ±1, deduplicated) |
| --- | --- | --- | --- | --- |
| 0–4 | [−8, 8] | 88,741 | 6,193 | 123,933 |
| 5 | [−8, 8] | 1,419,857 | **0** | 0 |
| 5 | [−13, 13] | 14,348,907 | 7,680 | 368,640 |

The registered E1 (entries in [−8, 8], n ≤ 5) is **empty at n = 5**: a set of five integers with distinct subset sums needs a largest magnitude of at least 13. E1 is therefore redefined:

- **E1a:** all ordered vectors with entries in [−8, 8], 0 ≤ n ≤ 4, that have distinct subset sums; every subset sum and its ±1 neighbours as targets (6,193 vectors, 123,933 queries).
- **E1b:** all ordered vectors with entries in [−13, 13], n = 5, that have distinct subset sums; same targets (7,680 vectors, 368,640 queries).
- **Execution form:** batched runs, at most 120 s and 2 GiB each; the 2 h S8 total stays the governing budget.
- **Budget reconciliation:** E1 totals 492,573 queries. If S8-P0 measures throughput below the rate needed to fit E1 within 45 min of the 2 h total (about 183 queries/s), E1 runs a deterministic stratified subset (every vector, its targets subsampled with a sealed seed) and E1 is reported **INCOMPLETE for exhaustiveness**, with the attained fraction recorded. Exhaustiveness is never claimed for a subsampled run.
- **Coverage note:** E1 lies entirely in the n < 17 direct-enumeration branch. It speaks only to that branch; main-branch correctness rests on E2–E4.

### B3. Human adjudication kept separate from AI analysis

- Every correspondence record (S2, S5) has two separate fields: `ai_preliminary_reading` (author: the AI session, model named) and `human_verdict` (author: the registrant or another named human reader).
- `human_verdict` starts as UNREVIEWED and only a human reader sets it. AI output never fills, pre-fills or defaults that field.
- The N2.1/N2.2 control statements are presented to the human reader mixed among genuine statements and unlabelled. Their key is sealed by hash (A5) and kept out of the AI-prepared reading packet.
- Reports state which conclusions rest on AI analysis alone.

### B4. VPS resource confirmation before any full bridge build

The registered S3-full figures (6 h, 26 GiB RAM, 40 GB disk) are estimates. Before S3-full or S4-for-C7 can be approved:

1. A **VPS preflight** is run on the target machine and recorded: free disk on the build filesystem, total and available RAM, swap, cores, the RLT-OPS-001 reserve status, and the upstream `scripts/build-lean-guarded.py` hash and its memory-budget semantics read from source.
2. The upstream module count and dependency manifest are taken from the S1 lightweight freeze.
3. A storage budget is requested under RLT-OPS-001. If the run would leave less than the 20 GB long-term reserve, it needs an explicitly approved one-time budget with a 10 GB floor.
4. S3-full stays **BLOCKED** until 1–3 are recorded and the registrant approves the measured figures.

### B5. Preservation

`REGISTRATION.md`, `registration.json` and `UPSTREAM-MANIFEST.sha256` are unchanged by this amendment. All 53 upstream files stay byte-identical to `142302de`. Each later commit on this branch re-runs `sha256sum -c rlt/RLT-SS-001A/UPSTREAM-MANIFEST.sha256` and records the result.

---

## Part C — Stage status after this amendment

| Stage | Status | Scope |
| --- | --- | --- |
| S1 | APPROVED_WITH_CONDITIONS (lightweight) | Refs, paper bytes, manifests, single-file blob reads. No Mathlib cache, no full dependency clones, no lock bundle (A1.2 deferred). |
| S2 | APPROVED_WITH_CONDITIONS (preliminary static) | Statement extraction, claim map, port level T, static keyword scan. Levels E/D and N2 control execution with a human reader deferred. |
| S3 | BLOCKED | Builds deferred; S3-full also gated by B4. |
| S4 | BLOCKED | Cross-kernel checks and transitive inventory deferred. |
| S5 | APPROVED_WITH_CONDITIONS (static correspondence) | Source reading with line references; AI preliminary readings only. |
| S6 | APPROVED_WITH_CONDITIONS (independent numerics) | Certified numerics in independent code; no Lean execution. |
| S7 | BLOCKED | |
| S8 | BLOCKED (S8-P0 needs its own approval) | |
| S9 | BLOCKED | |

Approval of S1, S2, S5, S6 takes effect after this amendment is committed, and is recorded in `APPROVALS.md`. Each of those stages runs only after its seal commit (A5).
