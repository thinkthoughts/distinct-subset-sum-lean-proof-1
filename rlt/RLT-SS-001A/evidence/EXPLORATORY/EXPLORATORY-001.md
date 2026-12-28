# Exploratory evidence register 001

Items in this register were observed before the seal of the stage they relate to (Amendment-002 §3). They motivate registrations only and never satisfy an acceptance criterion.

| ID | When | Observation | Related |
| --- | --- | --- | --- |
| X01 | Before SEAL-001 | One download and hash of the v1 PDF, `b9f8e164…aa975`; content not analysed | S1-P3 (APP-001 D01) |
| X02 | Before SEAL-001 | E1 vector and query counts from `tools/e1_count.c`, which counts vectors only and runs no solver | Amendment-001 B2 |
| X03 | Before SEAL-001 | Paper stage table and H interval read from a stored copy | S6 predictions |
| X04 | Before SEAL-002 | One dry run of `tools/s6_symbolic.py`, output discarded, showing all six rows hold over Lean's H interval | Y1 is therefore not blind |
| X05 | Before SEAL-002 | Environment probe (`app002-env-probe.txt`): 7 GiB RAM, 2 cores, no swap, 61 GB free; GitHub release assets, elan and the crates index reachable; Rust present | S1/S3/S4 feasibility |
| X06 | Before SEAL-002 | Two runs of `reader_packet.py` that did not become the final packet: one crashed on header extraction, one produced a packet discarded after an instruction-wording fix. The developer saw the first discarded packet's item order. The final packet was reshuffled from a fresh random seed. | Packet blinding |
| X07 | Before SEAL-002 | Upstream lemma visibility: `weight_mask_function`, `maskFunction` and `function_mask_decode` are private, so the supplement must rebuild the mask link with `Nat.testBit` | Supplement design |
