# RLT-SS-001A — SEAL-001 predictions

These predictions were written before any S1, S2, S5 or S6 execution. Each is stated so a result can confirm or refute it. A refuted prediction is reported as refuted, never edited.

## S1 (lightweight freeze)

- **S1-P1:** fork `main` and upstream `jesus-p-salas/…` `main` both resolve to `142302de9ce6f3c7ad69f348bb17d4f00057c064`.
- **S1-P2:** the arXiv listing shows a single version, v1, dated Tue 8 Dec 2026.
- **S1-P3:** the downloaded v1 PDF has SHA-256 `b9f8e164c842f7357834b18cf5f1f153fd753ea7d976e2a1c78ddfa48007f1da`. This hash comes from a registration-time download whose bytes were never analysed.
- **S1-P4:** the multiplication proof at `94b7e77e…` declares toolchain `leanprover/lean4:v4.34.1`.
- **S1-P5:** the Mathlib tag `v4.28.0` resolves to `8f9d9cff6bd728b17a24e163c9402775d9e6a365`, matching `Lean/lake-manifest.json`.
- **S1-P6:** the upstream manifest check reports 53 OK.

## S2 (preliminary static)

- **S2-P1:** every replacement in `prepare_solver.py` applies exactly once. There are 13 replacements for `DistinctSums.lean` and 2 for `Arithmetic.lean`.
- **S2-P2:** every replacement lies inside a theorem or lemma proof body.
- **S2-P3:** port level T shows zero differences in declaration headers and non-proof declarations.
- **S2-P4:** the comment-stripped scan finds zero `sorry`, `admit`, `axiom` declarations, `native_decide`, `implemented_by`, `@[extern]` and `unsafe`. The registration-time grep saw none.
- **S2-P5:** the scan finds exactly one `termination_by` and one `decreasing_by`, both in `LeanBridge/TapeAdapter.lean`.
- **S2-P6:** no file in `LeanBridge/` collides in name with the ported files.

## S6 (independent numerics)

- **S6-P1:** methods M1 and M2 both give an enclosure of H₂(67/250) of width under 10⁻²⁰, lying inside Lean's interval (0.8385776, 0.8385805).
- **S6-P2:** all six stage rows lie strictly below c = 0.432838 under both methods. The binding rows are the cover and the join.
- **S6-P3:** recomputed values agree with the paper's printed values to 6 decimals for all five paper rows.
- **S6-P4:** all six integer premises of the Lean certificate hold. The premises imply Lean's `entropy_bounds`.
- **S6-P5:** with H taken anywhere in Lean's interval, every `exponent_budget` inequality holds. The join row has the smallest margin, at most 2 × 10⁻⁶.
- **S6-P6:** the rounded-grid check for 17 ≤ n ≤ 4096 finds no violation of `stageLogVolumes ≤ c·n + 2E + 4`, no violation of the binomial entropy error bound, and no violation of the ℓ hypothesis.
- **S6-P7:** the negative control N6.1 is detected.
- **S6-P8:** the negative control N6.2 is INCOMPLETE, because the paper gives no formula for 0.686.
- **S6-P9:** every C9 retuned row lies below 0.452.

## S5 (static correspondence)

- **S5-P1:** `solve_draft_spec` states soundness and completeness but leaves uniqueness unstated. Uniqueness follows from `Distinct` but would need a separate lemma.
- **S5-P2:** the small branch's proof makes no use of `distinct`.
- **S5-P3:** `Distinct` rules out zero weights and repeated weights.
