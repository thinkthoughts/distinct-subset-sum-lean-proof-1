# S5 — Static correspondence reading (AI preliminary)

- **Author:** Claude (Anthropic, `claude-opus-5-5`), in the same AI session that prepared the registration and Amendment-001. This is not an independent reading.
- **Status:** every `human_verdict` is UNREVIEWED. The `ai_preliminary_reading` labels below carry no weight as adjudication (Amendment-001 B3).
- **Sources:** `Lean/DistinctSums.lean` at upstream `142302de`, sealed through `UPSTREAM-MANIFEST.sha256`. Line numbers refer to that file.

## R1. YES/NO statement — `solve_draft_spec` (8000–8004)

**Hypotheses.**
- `weights : List ℤ`
- `target : ℤ`
- `distinct : Distinct (fun i : Fin weights.length => weights[i])`

**Conclusion.** With `ans := solveDraft weights target`:

1. **Soundness:** `∀ k, ans = some k → k < 2^n ∧ selectedWeight weights k = target`.
2. **Completeness:** `ans = none ↔ ¬∃ k < 2^n, selectedWeight weights k = target`.

**Reading.**
- The theorem states soundness and completeness. It leaves uniqueness unstated (S5-P1 confirmed).
- Uniqueness of the returned mask follows mathematically from `Distinct` once `selectedWeight` is tied to `weight`. The development has such links (`weight_mask_function`, `binary_records_correct`), but no theorem in the claim map states uniqueness.
- The README says "returns the unique subset". The paper's YES/NO claim is fully covered; the uniqueness wording rests on an unformalized corollary.
- `ai_preliminary_reading`: **FAITHFUL** for YES/NO, **FAITHFUL_IN_PART** for the "unique witness" wording. `human_verdict`: UNREVIEWED.

## R2. The promise — `Distinct` (153), `weight` (39)

- `Distinct w := Function.Injective (weight w)`, and `weight w mask = ∑ i, w i * bit (mask i)`. It is instantiated with the positional function `i ↦ weights[i]`.
- The promise therefore states that all 2^n subset sums of the full ordered input are distinct. It excludes:
  - every zero weight, since the empty mask and `{i}` would collide;
  - every repeated weight, since two singletons would collide;
  - every other collision.

  It allows negative weights. Index order leaves the property unchanged (S5-P3 confirmed).
- The paper's weaker prose promise (injectivity on P ∪ A only) has no Lean counterpart. The Lean theorem keeps the full-input promise (P11 confirmed). Only the full-input version is in scope.
- `ai_preliminary_reading`: **FAITHFUL** to Theorem 1's promise. `human_verdict`: UNREVIEWED.

## R3. Small branch, n < 17 (`solveDraft` 7993–7998; proof 8037–8051)

- The small branch uses direct enumeration: `findDraftRow` over `binaryRecords weights`. Its proof uses `binary_records_correct` and `find_draft_row_spec` and never uses `distinct`. That branch is therefore correct on every input (S5-P2 confirmed).
- The threshold 17 matches the hypothesis `hn : 17 ≤ n` of `solve_auto_exact_spec` (7436).
- Consequence for S8: E1 lies entirely in this branch. It is also why the threshold fault F1 is invisible to output comparison (Amendment-001 A3).

## R4. Witness reconstruction, n ≥ 17

**Order preservation.**
- `build_draft_split_spec` (7591) proves that the six blocks of `buildDraftSplit`, concatenated as `leftOuter ++ leftInner ++ rightOuterOutside ++ rightInnerOutside`, equal `weights`.
- `ExactSplit.inputWeights` (7872) is that same concatenation.
- `solve_draft_spec` rewrites with `hs : s.inputWeights = weights`.

**Mask packing.**
- `packExactWitness` (7876) packs four partial masks in radix form. The low bits come from `leftOuter`, then `leftInner`, `rightOuterOutside` and `rightInnerOutside`, in input order.
- `pack_exact_witness` (7881) gives range and weight; `_inj` (7895) and `_surj` (7913) make packing a bijection onto masks below 2^n.

**Block layout.** In input order, the blocks are `outerPrefix | leftOuterOutside | innerPrefix | leftInnerOutside | rightOuterOutside | rightInnerOutside`, where `leftOuter = outerPrefix ++ leftOuterOutside` (`ExactSplit.bucket`, 4343). So the "prefix" P of the paper is two non-adjacent position blocks of sizes ⌊m/2⌋ and m − ⌊m/2⌋, not a contiguous prefix of the input. Under a full-input promise any fixed partition is admissible, so this is a presentational difference only. It is recorded for the human reader.

**Assessment.** `ai_preliminary_reading` for C2 (positional mask, bit 0 = first item, read from `selectedWeight` at 1703): **FAITHFUL**. `human_verdict`: UNREVIEWED.

## R5. Where the promise is consumed

- The promise is transferred by `distinct_exact_split_of_input` (7934) and `exact_distinct_of_distinct` (4690). It is consumed by `solve_auto_exact_spec` (7437) and `solve_packed_exact_spec` (4899).
- The paper names three uses. Their candidate Lean anchors, found by static search and not traced through the proof:

| Paper use | Candidate anchor | Line |
| --- | --- | --- |
| Lemma 1, nonzero ternary differences | `collision_gives_divisor` | 391 |
| | `ternary_score_nonzero` | 6568 |
| Exact join, at most one candidate per lookup | `leftKey_injective` | 155 |
| | `exact_distinct_of_distinct` → `ExactDistinct` | 4370 |
| NO certificate | completeness direction of `solve_packed_exact_spec` | 4899 |

- **Prime threshold.** The theorem at 7086 bounds the selected prime by `K = weights.length.choose j` over the prefix weights, so K = C(m, j), matching the paper's `K/2 ≤ p`. The S6 grid check's identification h = log₂ C(m, j) rests on this line.
- The anchors are located, but whether each proof uses the promise the way the paper argues stays open. That is S2 human-reading work plus S3/S4 kernel work.

## R6. The counted bound (`solve_draft_counted_exponential`, 8381)

- The bound has no hypothesis on the instance's answer, so it holds for YES and NO alike (paper claim covered).
- It bounds `solveDraftWork`, a ledger function defined beside `solveDraft`, not the execution itself. How that ledger relates to `runDraftRAM` and to real work is S7 (P02), which is still blocked.
- `allowance` multiplies the capacity account (`draft_accounts_eq`). The exponent survives only if the allowance is polynomial in the input length (P03/P04).
- `ai_preliminary_reading`: **FAITHFUL_IN_PART**. The exponent and both outcomes are covered; the correspondence of the ledger to execution is unassessed. `human_verdict`: UNREVIEWED.

## Items for the human reader

1. Whether the missing uniqueness statement matters for C1.
2. Whether the non-contiguous prefix layout needs mention against the paper's Section 2.
3. The trace-through of the three promise uses in R5.
