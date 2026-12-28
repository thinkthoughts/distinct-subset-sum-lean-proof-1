"""Fetch every package of a lake manifest at its pinned rev (depth 1), print name, rev, tree."""
import json, subprocess, sys
from pathlib import Path
root = Path(sys.argv[1]); m = json.loads((root / "lake-manifest.json").read_text())
pk = root / m.get("packagesDir", ".lake/packages")
def git(*a, cwd): return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()
for p in m["packages"]:
    d = pk / p["name"]; d.mkdir(parents=True, exist_ok=True)
    git("init", "-q", cwd=d); git("remote", "add", "origin", p["url"], cwd=d)
    git("fetch", "-q", "--depth", "1", "origin", p["rev"], cwd=d)
    git("checkout", "-q", "--detach", "FETCH_HEAD", cwd=d)
    ir = p.get("inputRev") or ""
    if ir and ir != p["rev"]:  # CORRECTION-002-04: lake resolves cloud releases by tag
        subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", f"refs/tags/{ir}:refs/tags/{ir}"], cwd=d, capture_output=True)
    head = git("rev-parse", "HEAD", cwd=d); tree = git("rev-parse", "HEAD^{tree}", cwd=d)
    print(f'{p["name"]}\t{p["rev"]}\t{head}\t{tree}\t{"OK" if head == p["rev"] else "REV_MISMATCH"}')
