#!/usr/bin/env bash
# RLT-SS-001A S3 solver-only clean build, leanchecker replay, negative controls (APP-002 item 3).
# Usage: bash s3_build.sh WORK OUT PHASE   (PHASE: buildA | buildB | checker | controls)
set -uo pipefail
work=$(cd -- "$1" && pwd); out=$(mkdir -p "$2" && cd -- "$2" && pwd); phase=$3
tools=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=2
M="python3 -I $tools/measure.py"
case "$phase" in
  buildA|buildB)
    c=${phase#build}; cd "$work/copy$c/Lean"
    $M "$out/build-$c.json" --timeout 3600 -- lake build DistinctSums Arithmetic > "$out/build-$c.log" 2>&1
    echo "exit=$?" >> "$out/build-$c.log"
    find .lake/build/lib -name '*.olean' -newer lakefile.toml -print0 2>/dev/null | sort -z | xargs -0 sha256sum > "$out/oleans-$c.sha256"
    grep -ciE 'warning' "$out/build-$c.log" > "$out/warnings-$c.count" ;;
  checker)
    cd "$work/copyA/Lean"
    if lake env which leanchecker >/dev/null 2>&1; then
      for mod in DistinctSums Arithmetic; do
        $M "$out/leanchecker-$mod.json" --timeout 3600 -- lake env leanchecker "$mod" > "$out/leanchecker-$mod.log" 2>&1
        echo "exit=$?" >> "$out/leanchecker-$mod.log"
      done
    else echo "UNSUPPORTED: leanchecker absent from toolchain" > "$out/leanchecker.txt"; fi ;;
  controls)
    cd "$work/copyA/Lean"; ctl="$work/controls"; mkdir -p "$ctl"
    python3 -I "$tools/s3/make_controls.py" DistinctSums.lean "$ctl" > "$out/controls-made.txt" || exit 3
    for k in N3_1 N3_2; do
      $M "$out/control-$k.json" --timeout 3600 -- lake env lean -DwarningAsError=true "$ctl/$k/DistinctSums.lean" > "$out/control-$k.log" 2>&1
      echo "exit=$?" >> "$out/control-$k.log"
    done ;;
esac
