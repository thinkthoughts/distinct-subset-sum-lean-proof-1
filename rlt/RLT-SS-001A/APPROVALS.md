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
