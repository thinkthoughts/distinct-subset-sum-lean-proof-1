#!/usr/bin/env bash
# RLT-SS-001A read-only VPS resource preflight (Amendment-001 B4, Amendment-002 section 7).
# Writes nothing: no files, directories, caches or network. Prints a report to stdout.
# Usage: bash vps_preflight.sh [BUILD_DIR] > preflight.txt     (BUILD_DIR defaults to $HOME)
set -u
dir=${1:-$HOME}
PATH=$HOME/.elan/bin:$HOME/.cargo/bin:$PATH   # this process only; nothing is written
echo "# RLT-SS-001A VPS preflight  $(date -u +%FT%TZ)  host=$(hostname)"
echo "## system";   uname -srvmo; nproc; grep -m1 'model name' /proc/cpuinfo
echo "## memory";   grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
echo "## cgroup";   for f in /sys/fs/cgroup/memory.max /sys/fs/cgroup/memory.high /sys/fs/cgroup/cpu.max /sys/fs/cgroup/pids.max; do [ -r "$f" ] && echo "$f $(cat "$f")"; done
echo "## limits";   ulimit -a 2>/dev/null | grep -E 'virtual|max memory|open files|processes'
echo "## disk ($dir)"; df -B1 --output=source,fstype,size,used,avail,target "$dir"
avail=$(df -B1 --output=avail "$dir" | tail -1)
reserve=$((20*1024*1024*1024)); floor=$((10*1024*1024*1024))
echo "avail_bytes=$avail  usable_above_20GB_reserve=$((avail-reserve))  usable_above_10GB_floor=$((avail-floor))"
echo "## inodes";   df -i "$dir" | tail -1
echo "## existing Lean/Rust state (sizes only)"
for p in "$HOME/.elan" "$HOME/.cache/mathlib" "$HOME/.cargo" "$HOME/.rustup"; do [ -e "$p" ] && du -sb "$p" 2>/dev/null; done
echo "## tools"
for t in git python3 curl zstd gcc cargo rustc elan lean lake; do
  if command -v "$t" >/dev/null; then v=$("$t" --version 2>/dev/null | head -1); echo "$t: ${v:-present; --version failed (e.g. no default toolchain)}"; else echo "$t: absent"; fi
done
echo "## load"; cat /proc/loadavg
echo "## note: compare with evidence/S3 peak RSS and disk figures before requesting a storage budget"
