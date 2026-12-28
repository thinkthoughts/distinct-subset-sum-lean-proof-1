#!/usr/bin/env bash
# RLT-SS-001A S4 solver-only cross-kernel checks (APP-002 item 4).
# Phases: inventory | tools | export | nanoda | oxilean
# Pins: lean4export ca36c44858e2d7ba40996203d2f08a69113d1211 (branch bump_to_v4.28.0)
#       nanoda_lib  7aa17cf6d5aca6a298db935f5a317076db2d1e25 (master)
#       oxilean     906967a92fe89636fbf6c03b4baba748c0d30345 (cool-japan master)
# Rules (sealed): each backend is built from its pinned SHA (cargo --locked when a lockfile
# exists); invoked through the entry point its README documents for lean4export output;
# its outcome is recorded as returned: ACCEPTED, REJECTED, UNSUPPORTED (with diagnostic),
# RESOURCE_EXHAUSTED or ERROR. No backend outcome is substituted for another's.
# Usage: bash s4_xcheck.sh WORK OUT PHASE
set -uo pipefail
work=$(cd -- "$1" && pwd); out=$(mkdir -p "$2" && cd -- "$2" && pwd); phase=$3
tools=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
export PATH=$HOME/.elan/bin:$HOME/.cargo/bin:$PATH LEAN_NUM_THREADS=2
M="python3 -I $tools/measure.py"
proj=$work/copyA/Lean
case "$phase" in
  inventory)
    cp "$tools/s4/AxiomInventory.lean" "$work/AxiomInventory.lean"
    cd "$proj" && $M "$out/inventory.json" --timeout 3600 -- lake env lean "$work/AxiomInventory.lean" > "$out/inventory.log" 2>&1
    echo "exit=$?" >> "$out/inventory.log" ;;
  tools)
    mkdir -p "$work/xtools"; cd "$work/xtools"
    for spec in "lean4export https://github.com/leanprover/lean4export ca36c44858e2d7ba40996203d2f08a69113d1211" \
                "nanoda_lib https://github.com/ammkrn/nanoda_lib 7aa17cf6d5aca6a298db935f5a317076db2d1e25" \
                "oxilean https://github.com/cool-japan/oxilean 906967a92fe89636fbf6c03b4baba748c0d30345"; do
      set -- $spec
      [[ -d $1/.git ]] || { git init -q "$1"; git -C "$1" remote add origin "$2"; }
      git -C "$1" fetch -q --depth 1 origin "$3" && git -C "$1" checkout -q --detach FETCH_HEAD
      echo "$1 $(git -C "$1" rev-parse HEAD) tree=$(git -C "$1" rev-parse 'HEAD^{tree}')" >> "$out/xtools-pins.txt"
    done
    ( cd lean4export && cat lean-toolchain && $M "$out/build-lean4export.json" --timeout 3600 -- lake build ) > "$out/build-lean4export.log" 2>&1
    for r in nanoda_lib oxilean; do
      lock=""; [[ -f $r/Cargo.lock ]] && lock=--locked
      ( cd "$r" && $M "$out/build-$r.json" --timeout 3600 -- cargo build --release $lock ) > "$out/build-$r.log" 2>&1
      echo "exit=$?" >> "$out/build-$r.log"
    done ;;
  export)
    exe=$work/xtools/lean4export/.lake/build/bin/lean4export
    cd "$proj" && $M "$out/export.json" --timeout 3600 -- bash -c "lake env $exe DistinctSums Arithmetic -- \
      DistinctSums.Executable.solve_draft_spec DistinctSums.Executable.solve_draft_counted_exponential \
      DistinctSums.Executable.BitRAM.run_draft_ram_value DistinctSums.Executable.BitRAM.run_draft_ram_charges \
      DistinctSums.Executable.BitRAM.draft_accounts_eq DistinctSums.exponent_budget DistinctSums.rounded_stage_budget \
      DistinctSums.Executable.BitRAM.Arithmetic.karatsuba_correct \
      DistinctSums.Executable.BitRAM.Arithmetic.newton_quot_rem_correct > $work/solver.export" > "$out/export.log" 2>&1
    echo "exit=$?" >> "$out/export.log"
    ls -l "$work/solver.export" >> "$out/export.log"; sha256sum "$work/solver.export" > "$out/export.sha256" ;;
esac
