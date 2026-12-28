"""N4.3: copy an NDJSON export, changing the `type` field of the theorem record for
DistinctSums.Executable.solve_draft_spec to the type of another theorem in the file."""
import json, sys
src, dst = sys.argv[1], sys.argv[2]
names, lines = {}, open(src, encoding="utf-8").read().splitlines()
def full(i):
    parts = []
    while i in names: pre, s = names[i]; parts.append(s); i = pre
    return ".".join(reversed(parts))
for l in lines:
    o = json.loads(l)
    if "in" in o and "str" in o: names[o["in"]] = (o["str"]["pre"], o["str"]["str"])
target = "DistinctSums.Executable.solve_draft_spec"; donor_type = None; hit = None
for k, l in enumerate(lines):
    o = json.loads(l)
    if "thm" in o:
        nm = full(o["thm"]["name"])
        if nm == target: hit = k
        elif donor_type is None and nm.startswith("DistinctSums."): donor_type = (nm, o["thm"]["type"])
assert hit is not None and donor_type is not None
o = json.loads(lines[hit]); old = o["thm"]["type"]; o["thm"]["type"] = donor_type[1]
lines[hit] = json.dumps(o, separators=(",", ":"), ensure_ascii=False)
open(dst, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"line {hit+1}: {target} type {old} -> {donor_type[1]} (type of {donor_type[0]})")
