# SEAL-002 predictions

Written before APP-002 execution. A refuted prediction is reported as refuted and never edited.

## S1 lock (Lean 4.28, solver-only)
- **L1:** the toolchain binaries from the release tarball and from elan are byte-identical.
- **L2:** both independent package fetches give identical revs and trees; every package is at its manifest rev.
- **L3:** `lake exe cache get` succeeds in copy A.
- **L4:** total staging stays under 25 GB of disk.

## S3 solver build
- **B1:** `lake build DistinctSums Arithmetic` exits 0 in copies A and B, each within 3600 s.
- **B2:** the `.olean` files built in A and B are byte-identical.
- **B3:** peak tree RSS stays under 7 GiB.
- **B4:** `leanchecker` ships with Lean 4.28.0 and accepts both modules.
- **B5:** control N3.1 (a `sorry` under `warningAsError`) fails with exit ≠ 0.
- **B6:** control N3.2 (flipped statement) fails with exit ≠ 0.

## S4 solver-only
- **X1:** every target resolves. `#print axioms` gives exactly {`propext`, `Classical.choice`, `Quot.sound`} for each, and the cone walk finds the same axiom set.
- **X2:** the cone walk finds no target cone containing `Lean.ofReduceBool`, `Lean.ofReduceNat` or `Lean.trustCompiler`, and no `partial` or `unsafe` constant.
- **X3:** the cone walk finds `implemented_by` and `@[extern]` entries; these are compiler annotations with no kernel effect. It also finds kernel literal operations.
- **X4:** `lean4export` at the pinned SHA builds and exports the solver targets.
- **X5:** Nanoda and OxiLean outcomes are not predicted. Each is recorded as returned.

## S8-P0 pilot
- **P1:** `solveDraft` runs under `lean --run`.
- **P2:** every answer agrees with the generator certificates.
- **P3:** no-op import RSS is under 2 GiB.
- **P4:** throughput at n = 4 is at least 183 queries/s, so E1 can run exhaustively.
- **P5:** every run, including SI-32, finishes within 120 s.

## Supplement
- **U1:** the three sealed statements are proved (ENTAILED_PROVED), using no axioms beyond {`propext`, `Classical.choice`, `Quot.sound`}.

## S6 A6.2-S (symbolic)
- **Y1:** all six stage rows satisfy coef_n ≤ c, coef_E ≤ 2 and const ≤ 4 over Lean's H interval. This prediction is **not blind**: a pre-seal dry run already showed this (see EXPLORATORY-001 X04).
