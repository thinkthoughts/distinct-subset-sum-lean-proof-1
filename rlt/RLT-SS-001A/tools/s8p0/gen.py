"""RLT-SS-001A S8-P0 instance generator. Public seed; not blind.
Usage: python3 -I gen.py CERTIFY_BIN OUT_DIR"""
import json, random, subprocess, sys
from pathlib import Path
cert, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
SEED = 20261228
PLAN = {"SI": [4, 16, 17, 20, 24, 32], "RD": [4, 16, 17, 20, 24]}
def count(n): return 200 if n == 4 else 3
def mask_sum(w, m): return sum(x for i, x in enumerate(w) if m >> i & 1)
def greedy(w, t):  # superincreasing positive weights: unique decision
    m = 0
    for i in reversed(range(len(w))):
        if t >= w[i]: t -= w[i]; m |= 1 << i
    return m if t == 0 else None
for fam, ns in PLAN.items():
    for n in ns:
        rng = random.Random(f"{SEED}-{fam}-{n}")
        rows = []
        for r in range(count(n)):
            while True:
                if fam == "SI":
                    w, tot = [], 0
                    for _ in range(n): x = tot + rng.randint(1, 256); w.append(x); tot += x
                else:
                    b = min(3 * n, 40)
                    w = [rng.choice([-1, 1]) * rng.randint(1, 2**b) for _ in range(n)]
                yes = [rng.randrange(2**n) for _ in range(2)]
                ts = [mask_sum(w, m) for m in yes]
                cand = [rng.randint(min(ts) - 2**12, max(ts) + 2**12) for _ in range(12)]
                if fam == "SI":
                    nos = [t for t in cand if t not in ts and greedy(w, t) is None][:2]; ok = True
                else:
                    inp = f"{n} {' '.join(map(str, w))} {len(cand)} {' '.join(map(str, cand))}"
                    res = subprocess.run([cert], input=inp, capture_output=True, text=True, check=True).stdout.split("\n")
                    ok = res[0] == "DISTINCT 1"
                    nos = [int(l.split()[0]) for l in res[1:] if l and l.split()[1] == "0"][:2]
                if ok and len(nos) == 2: break
            for m, t in zip(yes, ts): rows.append(dict(weights=w, target=t, expect=m))
            for t in nos: rows.append(dict(weights=w, target=t, expect=None))
        with open(out / f"{fam}-{n}.jsonl", "w") as f:
            for row in rows: f.write(json.dumps(row) + "\n")
        with open(out / f"{fam}-{n}.txt", "w") as f:
            for row in rows: f.write(" ".join(map(str, row["weights"])) + " | " + str(row["target"]) + "\n")
print("generated")
