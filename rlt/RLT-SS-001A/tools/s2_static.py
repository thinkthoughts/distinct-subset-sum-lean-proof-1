"""RLT-SS-001A S2 preliminary static analysis (Amendment-001 Part C).

Reads upstream sources as data; executes no upstream code. The port
replacement pairs are recovered from LeanBridge/prepare_solver.py with
`ast` (literal string arguments only) and applied by this script.

Usage: python3 -I s2_static.py REPO_ROOT OUT_DIR
"""
import ast
import json
import re
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

DECL = re.compile(
    r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
    r"(theorem|lemma|def|abbrev|instance|structure|example|inductive|class)\s+([^\s(:{\[]*)",
    re.M)
PROOF_KINDS = {"theorem", "lemma", "example"}


def strip_comments(text):
    """Blank Lean comments (nested block comments and line comments), keeping offsets."""
    res, i, depth, n = list(text), 0, 0, len(text)
    while i < n:
        if text.startswith("/-", i):
            depth += 1; res[i] = res[i + 1] = " "; i += 2; continue
        if depth and text.startswith("-/", i):
            depth -= 1; res[i] = res[i + 1] = " "; i += 2; continue
        if depth:
            if text[i] != "\n": res[i] = " "
            i += 1; continue
        if text.startswith("--", i):
            while i < n and text[i] != "\n":
                res[i] = " "; i += 1
            continue
        if text[i] == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            i = j + 1; continue
        i += 1
    return "".join(res)


def declarations(text):
    code = strip_comments(text)
    starts = [(m.start(), m.group(1), m.group(2)) for m in DECL.finditer(code)]
    decls = []
    for k, (pos, kind, name) in enumerate(starts):
        end = starts[k + 1][0] if k + 1 < len(starts) else len(text)
        chunk = code[pos:end]
        hdr = re.search(r":=", chunk)
        header_end = pos + (hdr.start() if hdr else len(chunk))
        decls.append(dict(kind=kind, name=name, start=pos, end=end, header_end=header_end,
                          line=text.count("\n", 0, pos) + 1))
    return decls


def enclosing(decls, pos):
    best = None
    for d in decls:
        if d["start"] <= pos < d["end"]:
            best = d
    return best


def recover_pairs(py_path):
    tree = ast.parse(py_path.read_text(encoding="utf-8"))
    ds, ar = [], []
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id == "replace" and len(node.args) == 2
                and all(isinstance(a, ast.Constant) and isinstance(a.value, str) for a in node.args)):
            ds.append((node.lineno, node.args[0].value, node.args[1].value))
        if isinstance(node, ast.For) and isinstance(node.iter, ast.List):
            for elt in node.iter.elts:
                if (isinstance(elt, ast.Tuple) and len(elt.elts) == 2
                        and all(isinstance(e, ast.Constant) and isinstance(e.value, str) for e in elt.elts)):
                    ar.append((elt.lineno, elt.elts[0].value, elt.elts[1].value))
    ds.sort(); ar.sort()
    return ds, ar


def port(name, text, pairs):
    decls = declarations(text)
    records, new = [], text
    for lineno, old, rep in pairs:
        count = new.count(old)
        rec = dict(file=name, script_line=lineno, occurrences=count)
        if count != 1:
            rec["status"] = "CONTEXT_MISMATCH"; records.append(rec); continue
        pos = text.find(old)  # position in the original text (replacements are disjoint)
        p = 0
        while p < min(len(old), len(rep)) and old[p] == rep[p]:
            p += 1
        q = 0
        while q < min(len(old), len(rep)) - p and old[-1 - q] == rep[-1 - q]:
            q += 1
        changed_start = pos + p
        d = enclosing(decls, changed_start)
        in_proof = bool(d and d["kind"] in PROOF_KINDS and changed_start >= d["header_end"])
        rec.update(status="APPLIED", original_line=text.count("\n", 0, changed_start) + 1,
                   decl_kind=d and d["kind"], decl_name=d and d["name"], decl_line=d and d["line"],
                   changed_old=old[p:len(old) - q], changed_new=rep[p:len(rep) - q],
                   inside_proof_body=in_proof)
        records.append(rec)
        new = new.replace(old, rep)
    return new, records


def decl_signature_map(text):
    """Header text for every declaration; full text for non-proof declarations."""
    sig = {}
    for d in declarations(text):
        key = f'{d["kind"]} {d["name"]} @{d["line"]}' if d["name"] == "" else f'{d["kind"]} {d["name"]}'
        body = text[d["start"]:d["header_end"]] if d["kind"] in PROOF_KINDS else text[d["start"]:d["end"]]
        sig.setdefault(key, []).append(re.sub(r"\s+", " ", body).strip())
    return sig


ds_text = (repo / "Lean/DistinctSums.lean").read_text(encoding="utf-8")
ar_text = (repo / "Lean/Arithmetic.lean").read_text(encoding="utf-8")
ds_pairs, ar_pairs = recover_pairs(repo / "LeanBridge/prepare_solver.py")
ds_new, ds_rec = port("DistinctSums.lean", ds_text, ds_pairs)
ar_new, ar_rec = port("Arithmetic.lean", ar_text, ar_pairs)

level_t = {}
for name, a, b in [("DistinctSums.lean", ds_text, ds_new), ("Arithmetic.lean", ar_text, ar_new)]:
    sa, sb = decl_signature_map(a), decl_signature_map(b)
    diffs = sorted(k for k in set(sa) | set(sb) if sa.get(k) != sb.get(k))
    level_t[name] = dict(declarations_compared=len(set(sa) | set(sb)),
                         non_proof_or_header_differences=diffs)

(out / "port_level_T.json").write_text(json.dumps(dict(
    replacements=ds_rec + ar_rec,
    replacement_counts=dict(DistinctSums=len(ds_pairs), Arithmetic=len(ar_pairs)),
    level_T=level_t,
    level_E="UNASSESSED (deferred to S3/S4)",
    level_D="UNASSESSED (deferred to S4)",
    bridge_flags_observed_in_check_sh=dict(
        ported_modules="-Dlinter.deprecated=false, no -DwarningAsError",
        bridge_modules="-DwarningAsError=true")), indent=2, ensure_ascii=False), encoding="utf-8")

# Claim map: elaboration-free statement text for the registered anchors
ANCHORS = [
    ("C1", "Lean/DistinctSums.lean", "solve_draft_spec"),
    ("C2", "Lean/DistinctSums.lean", "solveDraft"),
    ("C2", "Lean/DistinctSums.lean", "selectedWeight"),
    ("C2", "Lean/DistinctSums.lean", "packExactWitness"),
    ("C3", "Lean/DistinctSums.lean", "Distinct"),
    ("C3", "Lean/DistinctSums.lean", "weight"),
    ("C4", "Lean/DistinctSums.lean", "solve_draft_counted_exponential"),
    ("C4", "Lean/DistinctSums.lean", "solveDraftWork"),
    ("C4", "Lean/DistinctSums.lean", "exponent_budget"),
    ("C4", "Lean/DistinctSums.lean", "rounded_stage_budget"),
    ("C4", "Lean/DistinctSums.lean", "stageLogVolumes"),
    ("C5", "Lean/DistinctSums.lean", "run_draft_ram_value"),
    ("C6", "Lean/DistinctSums.lean", "run_draft_ram_charges"),
    ("C6", "Lean/DistinctSums.lean", "draft_accounts_eq"),
    ("C7", "LeanBridge/UpstreamProof.lean", "upstream_word_solver_exponent"),
    ("C7", "LeanBridge/UpstreamProof.lean", "upstream_indexed_solver_exponent"),
    ("C7", "LeanBridge/UpstreamProof.lean", "upstream_measured_solver_exponent"),
    ("C9", "LeanBridge/RetunedKaratsuba.lean", "retuned_karatsuba_numbers"),
]
claims = []
cache = {}
for cid, f, name in ANCHORS:
    text = cache.setdefault(f, (repo / f).read_text(encoding="utf-8"))
    hits = [d for d in declarations(text) if d["name"] == name]
    if not hits:
        claims.append(dict(claim=cid, file=f, name=name, status="NOT_FOUND")); continue
    d = hits[0]
    stmt = text[d["start"]:d["header_end"]] if d["kind"] in PROOF_KINDS else text[d["start"]:min(d["end"], d["start"] + 1500)]
    claims.append(dict(claim=cid, file=f, name=name, kind=d["kind"], line=d["line"],
                       occurrences=len(hits), statement_text=stmt.rstrip(),
                       ai_preliminary_reading="see S2-REPORT.md", human_verdict="UNREVIEWED"))
(out / "claim_map.json").write_text(json.dumps(claims, indent=2, ensure_ascii=False), encoding="utf-8")

# Static keyword scan (comments stripped). Preliminary; the transitive inventory is S4.
PATTERNS = {
    "sorry": r"\bsorry\b", "admit": r"\badmit\b", "axiom_decl": r"^\s*axiom\b",
    "native_decide": r"\bnative_decide\b", "ofReduceBool": r"ofReduceBool",
    "implemented_by": r"implemented_by", "extern": r"@\[extern", "unsafe": r"\bunsafe\b",
    "partial_def": r"\bpartial\s+def\b", "opaque": r"^\s*opaque\b",
    "set_option": r"\bset_option\s+[\w.]+", "print_axioms": r"#print\s+axioms\s+\S+",
    "termination_by": r"\btermination_by\b", "decreasing_by": r"\bdecreasing_by\b",
    "noncomputable": r"\bnoncomputable\b",
}
scan = {}
for f in sorted(list((repo / "Lean").glob("*.lean")) + list((repo / "LeanBridge").glob("*.lean"))):
    code = strip_comments(f.read_text(encoding="utf-8"))
    entry = {}
    for k, pat in PATTERNS.items():
        ms = [(code.count("\n", 0, m.start()) + 1, m.group(0).strip()) for m in re.finditer(pat, code, re.M)]
        if ms:
            entry[k] = ms if k in {"set_option", "print_axioms", "termination_by", "decreasing_by"} else len(ms)
    scan[str(f.relative_to(repo))] = entry
(out / "keyword_scan.json").write_text(json.dumps(scan, indent=2, ensure_ascii=False), encoding="utf-8")

# check.sh copies LeanBridge/*.lean into the solver directory: name collisions?
bridge_names = sorted(p.name for p in (repo / "LeanBridge").glob("*.lean"))
(out / "copy_collision.json").write_text(json.dumps(dict(
    bridge_files=bridge_names,
    collides_with_ported=sorted(set(bridge_names) & {"DistinctSums.lean", "Arithmetic.lean"})), indent=2),
    encoding="utf-8")
print("S2 static analysis written to", out)
