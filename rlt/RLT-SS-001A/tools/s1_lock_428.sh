#!/usr/bin/env bash
# RLT-SS-001A S1 solver-only staging and lock verification (APP-002 item 2).
# Lean 4.28 toolchain, elan, and the packages of Lean/lake-manifest.json fetched
# twice independently (copies A and B) at their pinned revs; Mathlib cache fetched once.
# Usage: bash s1_lock_428.sh REPO OUT WORK
set -euo pipefail
repo=$(cd -- "$1" && pwd); out=$(mkdir -p "$2" && cd -- "$2" && pwd); work=$(mkdir -p "$3" && cd -- "$3" && pwd)
base=142302de9ce6f3c7ad69f348bb17d4f00057c064
tools=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd -- "$work"
# Toolchain tarball (fetch 1) and elan
curl -sSL --fail -o lean-4.28.0-linux.tar.zst https://github.com/leanprover/lean4/releases/download/v4.28.0/lean-4.28.0-linux.tar.zst
curl -sSL --fail -o elan.tar.gz https://github.com/leanprover/elan/releases/download/v4.1.2/elan-x86_64-unknown-linux-gnu.tar.gz
sha256sum lean-4.28.0-linux.tar.zst elan.tar.gz > "$out/downloads.sha256"
if [[ ! -x $HOME/.elan/bin/elan ]]; then tar -xzf elan.tar.gz && ./elan-init -y --default-toolchain none; fi
export PATH=$HOME/.elan/bin:$PATH
# fetch 2: independent download via the releases.lean-lang.org URL (elan's own installer needs
# api.github.com, which this network blocks; CORRECTION-002-02), installed as elan's toolchain dir
curl -sSL --fail -o lean-4.28.0-linux.fetch2.tar.zst https://releases.lean-lang.org/lean4/v4.28.0/lean-4.28.0-linux.tar.zst
sha256sum lean-4.28.0-linux.fetch2.tar.zst >> "$out/downloads.sha256"
cmp lean-4.28.0-linux.tar.zst lean-4.28.0-linux.fetch2.tar.zst && echo SAME > "$out/toolchain-tarball-dual-fetch.txt" || echo DIFFERENT > "$out/toolchain-tarball-dual-fetch.txt"
unz() { python3 -I -c "import sys,zstandard; zstandard.ZstdDecompressor().copy_stream(open(sys.argv[1],'rb'),open(sys.argv[2],'wb'))" "$1" "$2"; }  # CORRECTION-002-03
python3 -I -c "import zstandard; print('zstandard', zstandard.__version__)" >> "$out/downloads.sha256"
unz lean-4.28.0-linux.tar.zst t1.tar && unz lean-4.28.0-linux.fetch2.tar.zst t2.tar
mkdir -p tarball fetch2 && tar -xf t1.tar -C tarball && tar -xf t2.tar -C fetch2 && rm -f t1.tar t2.tar
tc=$HOME/.elan/toolchains/leanprover--lean4---v4.28.0
rm -rf "$tc" && mkdir -p "$HOME/.elan/toolchains" && cp -a fetch2/lean-4.28.0-linux "$tc"
tbin=$(ls -d tarball/lean-4.28.0-linux)/bin
ebin=$tc/bin
{ echo "elan: $(elan --version)"; echo "lean: $("$ebin/lean" --version)"; echo "lake: $("$ebin/lake" --version)";
  ls "$ebin"; } > "$out/toolchain.txt"
( cd "$tbin" && sha256sum lean lake leanchecker 2>/dev/null || sha256sum lean lake ) > "$out/toolchain-tarball-bins.sha256"
( cd "$ebin" && sha256sum lean lake leanchecker 2>/dev/null || sha256sum lean lake ) > "$out/toolchain-elan-bins.sha256"
diff <(cut -d' ' -f1 "$out/toolchain-tarball-bins.sha256") <(cut -d' ' -f1 "$out/toolchain-elan-bins.sha256") \
  && echo SAME > "$out/toolchain-dual-fetch.txt" || echo DIFFERENT > "$out/toolchain-dual-fetch.txt"
# Two independent source copies and package fetches
for c in A B; do
  rm -rf "copy$c"; mkdir "copy$c"
  git -C "$repo" archive "$base" Lean | tar -x -C "copy$c"
  python3 -I "$tools/s3/fetch_packages.py" "copy$c/Lean" > "$out/packages-$c.tsv"
done
cmp "$out/packages-A.tsv" "$out/packages-B.tsv" && echo SAME > "$out/packages-dual-fetch.txt" || echo DIFFERENT > "$out/packages-dual-fetch.txt"
# Mathlib cache (single fetch), then unpack into copy B from the local cache
( cd copyA/Lean && lake exe cache get ) > "$out/cache-get-A.log" 2>&1
( cd copyB/Lean && lake exe cache get ) > "$out/cache-get-B.log" 2>&1
( cd "$HOME/.cache/mathlib" && find . -name '*.ltar' -print0 | sort -z | xargs -0 sha256sum ) > "$out/mathlib-cache-ltar.sha256"
wc -l < "$out/mathlib-cache-ltar.sha256" > "$out/mathlib-cache-count.txt"
sha256sum "$out/mathlib-cache-ltar.sha256" > "$out/mathlib-cache-list.digest"
df -B1 --output=used,avail "$work" > "$out/disk-after.txt"
du -sb "$work/copyA" "$work/copyB" "$HOME/.cache/mathlib" "$HOME/.elan" > "$out/du.txt"
