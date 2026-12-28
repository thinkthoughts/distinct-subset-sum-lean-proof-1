# SEAL-002 adapter 02 — S4-R1 supplementary export order

- **Observation from the primary S4 run:** in the pinned lean4export output filtered to the targets, the quotient record `Quot` (line 306) precedes the `Eq` inductive (line 1176).
  - OxiLean: one root rejection ("`Eq` must be declared … before quotients") with 16,291 cascading rejections; 12,927 verified.
  - Nanoda: panic while adding `Quot` (exit 101).
  - Both primary outcomes stay recorded as returned.
- **S4-R1:** identical tools and targets, with `Eq` prepended to the export's target list. Results are reported in a separate row and never replace the primary outcomes. Registered here and committed before execution.
