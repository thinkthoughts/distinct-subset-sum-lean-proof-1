#!/usr/bin/env bash
# RLT-SS-001A S4 backend adapter (written after the sealed `tools` phase, committed before any
# backend run; follows the sealed rule in s4_xcheck.sh). Phases: nanoda | oxilean | controls
set -uo pipefail
work=$(cd -- "$1" && pwd); out=$(mkdir -p "$2" && cd -- "$2" && pwd); phase=$3
tools=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
export PATH=$HOME/.elan/bin:$HOME/.cargo/bin:$PATH
M="python3 -I $tools/measure.py"; x=$work/xtools
nanoda_cfg() { cat > "$2" <<JSON
{ "export_file_path": "$1", "use_stdin": false, "num_threads": 2, "stack_size_bytes": 268435456,
  "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"],
  "unpermitted_axiom_hard_error": false, "nat_extension": true, "string_extension": true,
  "print_success_message": true }
JSON
}
case "$phase" in
  nanoda)
    nanoda_cfg "$work/solver.export" "$work/nanoda-solver.json"; cp "$work/nanoda-solver.json" "$out/nanoda-config.json"
    $M "$out/nanoda.json" --timeout 7200 -- "$x/nanoda_lib/target/release/nanoda_bin" "$work/nanoda-solver.json" > "$out/nanoda.log" 2>&1
    echo "exit=$?" >> "$out/nanoda.log" ;;
  oxilean)
    ( cd "$x/oxilean" && $M "$out/build-oxilean-verify.json" --timeout 3600 -- cargo build --release --locked -p oxilean-verify ) > "$out/build-oxilean-verify.log" 2>&1
    "$x/oxilean/target/release/oxilean-verify" --version > "$out/oxilean-version.txt" 2>&1
    $M "$out/oxilean.json" --timeout 7200 -- "$x/oxilean/target/release/oxilean-verify" --quiet --limits corpus \
      --json "$out/oxilean-report.json" "$work/solver.export" > "$out/oxilean.log" 2>&1
    echo "exit=$?" >> "$out/oxilean.log" ;;
  controls)
    # N4.3: corrupt the type reference of the solve_draft_spec declaration record
    python3 -I "$tools/s4/corrupt_export.py" "$work/solver.export" "$work/solver.corrupt.export" > "$out/N4_3-corruption.txt"
    nanoda_cfg "$work/solver.corrupt.export" "$work/nanoda-corrupt.json"
    $M "$out/N4_3-nanoda.json" --timeout 7200 -- "$x/nanoda_lib/target/release/nanoda_bin" "$work/nanoda-corrupt.json" > "$out/N4_3-nanoda.log" 2>&1
    echo "exit=$?" >> "$out/N4_3-nanoda.log"
    $M "$out/N4_3-oxilean.json" --timeout 7200 -- "$x/oxilean/target/release/oxilean-verify" --quiet --limits corpus \
      "$work/solver.corrupt.export" > "$out/N4_3-oxilean.log" 2>&1
    echo "exit=$?" >> "$out/N4_3-oxilean.log"
    # N4.1 / N4.2: synthetic axiom and native_decide must be flagged by the native inventory
    cp "$tools/s4/NegControls.lean" "$work/NegControls.lean"
    ( cd "$work/copyA/Lean" && lake env lean "$work/NegControls.lean" ) > "$out/N4_1-2.log" 2>&1
    echo "exit=$?" >> "$out/N4_1-2.log" ;;
esac
