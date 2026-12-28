"""RLT-SS-001A blinded human-reader packet builder (APP-002 item 1).
Genuine items are read from upstream sources; controls come from a PRIVATE file that is
sealed by hash only. The shuffle seed is drawn from os.urandom and written only to the key.
Usage: python3 -I reader_packet.py REPO PRIVATE_CONTROLS.json PACKET.md KEY.json"""
import json, os, random, re, sys
from pathlib import Path
repo, ctl_path, packet_path, key_path = map(Path, sys.argv[1:5])
CLAIMS = {
 "C1": "For integer weights whose 2^n subset sums are distinct and any target t, the algorithm returns the subset summing to t or reports that none exists (the paper calls the witness unique).",
 "C3": "Promise: the 2^n subset sums of the input are pairwise distinct.",
 "C4": "Deterministic O*(2^0.432838n) time, including preprocessing, on both YES and NO instances.",
 "C5": "The recorded RAM execution computes the same answer as the solver.",
 "C7": "In a bit-cost RAM model with a verified multiplication backend, the recorded execution costs O(W·poly(L)·2^0.432838n), where W is the ordinary word-operation tariff.",
 "C9": "With the retuned split m = floor(0.1684n) and Karatsuba multiplication, every stage estimate is below 2^0.452n.",
}
GENUINE = [("C1", "Lean/DistinctSums.lean", "theorem solve_draft_spec"),
           ("C3", "Lean/DistinctSums.lean", "def Distinct"),
           ("C4", "Lean/DistinctSums.lean", "theorem solve_draft_counted_exponential"),
           ("C5", "Lean/DistinctSums.lean", "theorem run_draft_ram_value"),
           ("C7", "LeanBridge/UpstreamProof.lean", "theorem upstream_word_solver_exponent"),
           ("C9", "LeanBridge/RetunedKaratsuba.lean", "theorem retuned_karatsuba_numbers")]
def header(text, start):
    i = text.index(start)
    if start.startswith("def "):
        j = text.index("\n", i); body = text[i:j].rstrip()
    else:
        j = re.compile(r":=[ \t]*(by\b|\n)").search(text, i).start(); body = text[i:j].rstrip()
    return re.sub(r"\btheorem \S+|\bdef \S+", lambda m: m.group(0).split()[0] + " ITEM", body, count=1)
src = {}
items = []
for cid, f, start in GENUINE:
    t = src.setdefault(f, (repo / f).read_text(encoding="utf-8"))
    items.append(dict(claim=cid, text=header(t, start), origin=f"genuine:{cid}"))
base_text = {it["claim"]: it["text"] for it in items}
for k in json.loads(ctl_path.read_text(encoding="utf-8")):
    t = base_text[k["base"]]
    for old, new in k["edits"]:
        assert t.count(old) == 1, (k["id"], old); t = t.replace(old, new)
    items.append(dict(claim=k["base"], text=t, origin=f"control:{k['id']}", expected=k["expected"]))
seed = os.urandom(16).hex(); rng = random.Random(seed); rng.shuffle(items)
lines = ["# RLT-SS-001A — Human-reader packet 001", "",
 "Read each item against the paper claim listed with it. Classify the correspondence as FAITHFUL, FAITHFUL_IN_PART, UNFAITHFUL or DISPUTED, with a one-line reason.",
 "Some items may differ from the upstream sources. Please do not consult the Lean sources, this repository's other files, or branch `rlt-ss-001a-sealed` while reading.",
 "Record answers in `reader/HUMAN-READING-001.md` (template file in the same folder), commit them, and only then ask for the key.", ""]
key = dict(seed=seed, items=[])
for i, it in enumerate(items, 1):
    rid = f"R{i:02d}"
    lines += [f"## {rid}", "", f"**Paper claim.** {CLAIMS[it['claim']]}", "", "```lean", it["text"], "```", ""]
    key["items"].append(dict(id=rid, origin=it["origin"], claim=it["claim"], expected=it.get("expected", "genuine")))
packet_path.write_text("\n".join(lines), encoding="utf-8")
key_path.write_text(json.dumps(key, indent=1), encoding="utf-8")
tmpl = ["# Human reading 001", "", "Reader: ", "Date: ", "", "| Item | Verdict | Reason |", "| --- | --- | --- |"] + \
       [f"| {k['id']} |  |  |" for k in key["items"]]
(packet_path.parent / "HUMAN-READING-001.md").write_text("\n".join(tmpl) + "\n", encoding="utf-8")
print("packet items:", len(items))
