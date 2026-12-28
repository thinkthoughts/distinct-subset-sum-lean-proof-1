# RLT-SS-001A — Approvals

Approvals come from the registrant, Dan Hawkley. Each entry records the date, the commit it refers to, the stages it covers, and the conditions attached.

## APP-001 — 2026-12-28

- **Given:** in chat, 2026-12-28 (America/Denver), with the instruction to prepare Amendment-001.
- **Effective from:** Amendment-001 commit `59f252c5bd81a2f340febbe9850037b091f815c5`.
- **Approved with conditions:**
  - **S1** lightweight source freezing.
  - **S2** preliminary static analysis.
  - **S5** static correspondence analysis.
  - **S6** independent numerical verification.
- **Conditions:**
  1. Applicable inputs are sealed (SEAL-001) before execution.
  2. Expensive dependency staging, builds, cross-kernel checks and runtime experiments stay deferred until further approval.
  3. Human correspondence adjudication stays separate from AI-generated analysis (Amendment-001 B3).
  4. The original registration and the upstream files stay unchanged.
  5. Work stops at the next approval gate.
- **Still BLOCKED:** S3, S4, S7, S8 (including S8-P0) and S9; S3-full is additionally gated by Amendment-001 B4.

## APP-002 — 2026-12-28

- **Given:** in chat, 2026-12-28 10:50 (America/Denver), against evidence commit `ac6c0f483512a2b8ddf556822bad9ed17322090a`.
- **Authorized:**
  1. Preparation and sealing of the blinded human-reader packet, with fresh controls and a separately stored answer key.
  2. Solver-only dependency staging and S1 lock verification for Lean 4.28.
  3. S3 solver-only clean build, `leanchecker` replay and registered negative controls.
  4. S4 solver-only axiom inventory, OxiLean and Nanoda verification.
  5. S8-P0 executability and throughput pilot, sealed before execution.
- **Additional instructions:**
  - Distinguish an unstated uniqueness theorem from uniqueness as a logical consequence; a separately identified supplemental proof is permitted, with upstream unchanged.
  - Preserve pre-seal observations as exploratory evidence.
  - Keep finite rounding verification separate from symbolic asymptotic verification.
  - Prepare a read-only VPS resource preflight command.
- **Deferred:** the full arithmetic bridge, expensive transitive dependency staging and the full S8 experiments. 80 GiB RAM is not to be assumed necessary.
- **Conditions:**
  - Approvals and seals are committed before execution.
  - Results carry separate developer and independent acceptance statuses.
  - No upstream communication.
- **Implemented by:** Amendment-002 and SEAL-002.
