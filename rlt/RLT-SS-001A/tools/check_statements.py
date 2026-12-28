"""Check that every sealed supplemental statement occurs verbatim (whitespace-normalised) in the Lean file.
Usage: python3 -I check_statements.py STATEMENTS.lean.txt Uniqueness.lean"""
import re, sys
norm = lambda s: re.sub(r"\s+", " ", s).strip()
st = [b for b in open(sys.argv[1], encoding="utf-8").read().split("\ntheorem ")[1:]]
lean = norm(open(sys.argv[2], encoding="utf-8").read())
bad = [b.split()[0] for b in st if norm("theorem " + b) + " :=" not in lean]
print("STATEMENTS_MATCH" if not bad else f"STATEMENT_DRIFT {bad}"); sys.exit(1 if bad else 0)
