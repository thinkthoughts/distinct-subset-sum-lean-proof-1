"""Run a command, poll its process tree, record wall time and peak tree RSS.
Optional wall limit and RSS cap (cap applies to tree RSS minus --baseline-kib).
Usage: python3 -I measure.py OUT.json [--timeout S] [--cap-kib K] [--baseline-kib B] -- CMD...
Writes JSON: cmd, exit, wall_s, peak_tree_rss_kib, killed_reason. Child stdout/stderr pass through."""
import json, os, signal, subprocess, sys, time
args = sys.argv[1:]
out = args.pop(0)
timeout = cap = None; base = 0
while args and args[0] != "--":
    k = args.pop(0); v = args.pop(0)
    if k == "--timeout": timeout = float(v)
    elif k == "--cap-kib": cap = int(v)
    elif k == "--baseline-kib": base = int(v)
args.pop(0)
def tree_rss(root):
    kids = {}
    for p in os.listdir("/proc"):
        if not p.isdigit(): continue
        try:
            with open(f"/proc/{p}/stat") as f: parts = f.read().rsplit(")", 1)[1].split()
            kids.setdefault(int(parts[1]), []).append(int(p))
        except OSError: pass
    total, stack = 0, [root]
    while stack:
        q = stack.pop()
        try:
            with open(f"/proc/{q}/status") as f:
                for line in f:
                    if line.startswith("VmRSS:"): total += int(line.split()[1])
        except OSError: pass
        stack += kids.get(q, [])
    return total
t0 = time.monotonic()
proc = subprocess.Popen(args, start_new_session=True)
peak, reason = 0, None
while proc.poll() is None:
    r = tree_rss(proc.pid); peak = max(peak, r)
    el = time.monotonic() - t0
    if timeout and el > timeout: reason = "TIMEOUT"
    if cap is not None and r - base > cap: reason = "RSS_CAP"
    if reason:
        os.killpg(proc.pid, signal.SIGKILL); proc.wait(); break
    time.sleep(0.25)
res = dict(cmd=args, exit=proc.returncode, wall_s=round(time.monotonic() - t0, 2),
           peak_tree_rss_kib=peak, killed_reason=reason, timeout_s=timeout, cap_kib=cap, baseline_kib=base)
with open(out, "w") as f: json.dump(res, f, indent=1)
sys.exit(0 if proc.returncode == 0 and not reason else (proc.returncode or 1))
