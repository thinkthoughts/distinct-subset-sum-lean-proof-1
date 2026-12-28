#!/usr/bin/env bash
# RLT-SS-001A S1 lightweight freeze (Amendment-001 Part C).
# Records refs, paper bytes, and single-file reads of the multiplication
# dependency via a blob-less fetch. No Mathlib cache, no full clones, no builds.
# Usage: bash s1_freeze.sh REPO_ROOT OUT_DIR SCRATCH_DIR
set -euo pipefail
repo=$(cd -- "$1" && pwd); out=$2; scratch=$3
mkdir -p -- "$out" "$scratch"
upstream_base=142302de9ce6f3c7ad69f348bb17d4f00057c064
mult_rev=94b7e77e6710fe394b1a603a8f940f2f08928f45

{
  echo "# git ls-remote, $(date -u +%FT%TZ)"
  echo "## fork";      git ls-remote https://github.com/thinkthoughts/distinct-subset-sum-lean-proof-1
  echo "## upstream";  git ls-remote https://github.com/jesus-p-salas/distinct-subset-sum-lean-proof-1
  echo "## mathlib v4.28.0 tag"; git ls-remote https://github.com/leanprover-community/mathlib4.git 'refs/tags/v4.28.0' 'refs/tags/v4.28.0^{}' 'refs/tags/v4.34.1' 'refs/tags/v4.34.1^{}'
  echo "## lean4 toolchain tags"; git ls-remote https://github.com/leanprover/lean4.git 'refs/tags/v4.28.0' 'refs/tags/v4.34.1'
  echo "## multiplication proof HEAD"; git ls-remote https://github.com/platypii/integer-mult-bounds-lean.git HEAD
} > "$out/ls-remote.txt" 2>&1

# Paper: v1 PDF and abstract listing (bytes recorded, not analysed further here)
curl -sS --fail -o "$scratch/2612.13445v1.pdf" https://arxiv.org/pdf/2612.13445v1
curl -sS --fail -o "$scratch/2612.13445.abs.html" https://arxiv.org/abs/2612.13445
cp -- "$scratch/2612.13445v1.pdf" "$out/2612.13445v1.pdf"
grep -oE '\[v[0-9]+\][^<]*|[A-Z][a-z]{2}, [0-9]{1,2} [A-Z][a-z]{2} 2026 [0-9:]+ UTC \([0-9]+ KB\)' \
  "$scratch/2612.13445.abs.html" > "$out/arxiv-version-history.txt" || true

# Multiplication dependency: blob-less, single-commit fetch, read four files only
mdir=$scratch/integer-mult-bounds-lean
if [[ ! -d $mdir/.git ]]; then
  git init -q "$mdir"
  git -C "$mdir" remote add origin https://github.com/platypii/integer-mult-bounds-lean.git
fi
git -C "$mdir" fetch -q --depth 1 --filter=blob:none origin "$mult_rev"
[[ $(git -C "$mdir" rev-parse FETCH_HEAD) == "$mult_rev" ]]
for f in lean-toolchain lake-manifest.json scripts/build-lean-guarded.py IntegerMultBounds/MathlibTM2/Statement.lean; do
  safe=${f//\//__}
  git -C "$mdir" show "$mult_rev:$f" > "$out/mult__$safe"
done
git -C "$mdir" ls-tree -r --name-only "$mult_rev" > "$out/mult-tree.txt"

# Local repository state
git -C "$repo" rev-parse HEAD > "$out/branch-head.txt"
git -C "$repo" cat-file -e "$upstream_base^{commit}"
(cd -- "$repo" && sha256sum -c --quiet rlt/RLT-SS-001A/UPSTREAM-MANIFEST.sha256 && echo "53 OK") > "$out/manifest-check.txt"

(cd -- "$out" && sha256sum -- * | grep -v ' SHA256SUMS$' > SHA256SUMS)
