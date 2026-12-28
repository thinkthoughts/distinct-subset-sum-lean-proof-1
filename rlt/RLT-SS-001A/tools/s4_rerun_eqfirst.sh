#!/usr/bin/env bash
# RLT-SS-001A S4-R1 supplementary run (registered in seals/ADAPTER-002-02.md before execution).
# Same pinned lean4export, same targets, with `Eq` prepended so the inductive precedes the
# quotient records. Both backends run as in s4_backends.sh. Primary S4 outcomes stay as returned.
set -uo pipefail
work=$(cd -- "$1" && pwd); out=$(mkdir -p "$2" && cd -- "$2" && pwd)
tools=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
export PATH=$HOME/.elan/bin:$HOME/.cargo/bin:$PATH
M="python3 -I $tools/measure.py"; x=$work/xtools; exe=$x/lean4export/.lake/build/bin/lean4export
cd "$work/copyA/Lean" && $M "$out/export.json" --timeout 3600 -- bash -c "lake env $exe DistinctSums Arithmetic -- Eq \
  DistinctSums.Executable.solve_draft_spec DistinctSums.Executable.solve_draft_counted_exponential \
  DistinctSums.Executable.BitRAM.run_draft_ram_value DistinctSums.Executable.BitRAM.run_draft_ram_charges \
  DistinctSums.Executable.BitRAM.draft_accounts_eq DistinctSums.exponent_budget DistinctSums.rounded_stage_budget \
  DistinctSums.Executable.BitRAM.Arithmetic.karatsuba_correct \
  DistinctSums.Executable.BitRAM.Arithmetic.newton_quot_rem_correct > $work/solver.eqfirst.export" > "$out/export.log" 2>&1
echo "exit=$?" >> "$out/export.log"; sha256sum "$work/solver.eqfirst.export" > "$out/export.sha256"
sed "s#$work/solver.export#$work/solver.eqfirst.export#" "$work/nanoda-solver.json" > "$work/nanoda-eqfirst.json"
$M "$out/nanoda.json" --timeout 7200 -- "$x/nanoda_lib/target/release/nanoda_bin" "$work/nanoda-eqfirst.json" > "$out/nanoda.log" 2>&1
echo "exit=$?" >> "$out/nanoda.log"
$M "$out/oxilean.json" --timeout 7200 -- "$x/oxilean/target/release/oxilean-verify" --quiet --limits corpus \
  --json "$out/oxilean-report.json" "$work/solver.eqfirst.export" > "$out/oxilean.log" 2>&1
echo "exit=$?" >> "$out/oxilean.log"
