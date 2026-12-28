"""RLT-SS-001A S8-P0 runner. Usage: python3 -I run.py PROJECT_DIR INSTANCE_DIR OUT_DIR TOOLS_DIR"""
import json, os, subprocess, sys
from pathlib import Path
proj, inst, out, tools = map(Path, sys.argv[1:5]); out.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, PATH=f"{Path.home()}/.elan/bin:" + os.environ["PATH"])
here = Path(__file__).resolve().parent
def measured(tag, cmd, **kw):
    r = subprocess.run([sys.executable, "-I", str(tools / "measure.py"), str(out / f"{tag}.json"), *kw.get("lim", []), "--", *cmd],
                       cwd=proj, env=env, capture_output=True, text=True)
    (out / f"{tag}.stdout").write_text(r.stdout); (out / f"{tag}.stderr").write_text(r.stderr)
    return json.loads((out / f"{tag}.json").read_text()), r.stdout
noop, _ = measured("noop", ["lake", "env", "lean", "--run", str(here / "Noop.lean")], lim=["--timeout", "300"])
base = noop["peak_tree_rss_kib"]
summary = dict(noop=noop, runs=[])
for fam, n in [("SI", 4), ("RD", 4), ("SI", 16), ("RD", 16), ("SI", 17), ("RD", 17), ("SI", 20), ("RD", 20),
               ("SI", 24), ("RD", 24), ("SI", 32)]:
    tag = f"{fam}-{n}"
    meta, stdout = measured(tag, ["lake", "env", "lean", "--run", str(here / "Pilot.lean"), str(inst / f"{tag}.txt")],
                            lim=["--timeout", "120", "--cap-kib", str(2 * 1024 * 1024), "--baseline-kib", str(base)])
    rows = [json.loads(l) for l in (inst / f"{tag}.jsonl").read_text().splitlines()]
    got = [l.split("\t") for l in stdout.splitlines() if "\t" in l]
    checks = dict(answered=len(got), total=len(rows), agree=0, disagree=[])
    ns_total = 0
    for row, g in zip(rows, got):
        ans = None if g[0] == "none" else int(g[0]); ns_total += int(g[1])
        if ans == row["expect"]: checks["agree"] += 1
        else: checks["disagree"].append(dict(target=row["target"], expect=row["expect"], got=ans))
    qps = round(len(got) / (ns_total / 1e9), 3) if ns_total else None
    summary["runs"].append(dict(tag=tag, n=n, meta=meta, checks=checks, eval_seconds=ns_total / 1e9,
                                queries_per_s=qps))
    print(tag, meta["exit"], meta["killed_reason"], checks["agree"], "/", checks["total"], qps, flush=True)
(out / "summary.json").write_text(json.dumps(summary, indent=1))
