"""RLT-SS-001A S6 A6.2-S: symbolic check of the *statement* of rounded_stage_budget.
For all reals n>=0, E>=0, m, j, h, l with
  a n - 1 <= m <= a n,  s m - 1 <= j <= s m,  H m - E <= h <= H m + E,
  (n - 2m + h + j)/2 - 1 <= l <= (n - 2m + h + j)/2,
each stage volume V_i <= c n + 2E + 4, where H is any value in Lean's entropy interval
and log2 3 < 317/200. Method: maximise each V_i by eliminating l, h, j, m in that order,
each at the bound its coefficient's sign selects; coefficients are affine in H and signs are
checked at both ends of the H interval. Every elimination is linear, so the maximum
over the box is attained at those bounds. Independent of the artifact's code.
Usage: python3 -I s6_symbolic.py OUT.json"""
import json, sys
from fractions import Fraction as F
a, s, c = F(117709, 500000), F(67, 250), F(432838, 1000000)
HLO, HHI = F(8385776, 10**7), F(8385805, 10**7)
L3 = F(317, 200)
VARS = ["n", "E", "m", "j", "h", "l", "1"]
# a linear form: dict var -> (p, q) meaning coefficient p + q*H
def lf(**kw): return {k: (F(v[0]), F(v[1])) if isinstance(v, tuple) else (F(v), F(0)) for k, v in kw.items()}
def add(x, y, k=(F(1), F(0))):
    # x + k*y, with k affine in H; products of affine-in-H terms stay affine only if one side is constant
    r = dict(x)
    for v, (p, q) in y.items():
        kp, kq = k
        assert kq == 0 or q == 0, "nonlinear in H"
        np_, nq = kp * p, kp * q + kq * p
        op, oq = r.get(v, (F(0), F(0))); r[v] = (op + np_, oq + nq)
    return r
def sign(coef):
    p, q = coef; lo, hi = p + q * HLO, p + q * HHI
    if lo >= 0 and hi >= 0: return 1
    if lo <= 0 and hi <= 0: return -1
    raise ValueError("coefficient changes sign over H interval")
half = (F(1, 2), F(0))
BOUNDS = {  # var: (lower form, upper form), each a linear form in earlier variables
    "l": (add(add(lf(n=F(1, 2), m=-1, j=F(1, 2), h=F(1, 2)), {}), lf(**{"1": -1})), lf(n=F(1, 2), m=-1, j=F(1, 2), h=F(1, 2))),
    "h": (lf(m=(0, 1), E=-1), lf(m=(0, 1), E=1)),
    "j": (lf(m=s, **{"1": -1}), lf(m=s)),
    "m": (lf(n=a, **{"1": -1}), lf(n=a)),
}
ROWS = {  # stageLogVolumes n m j l h
    "0 m*log2 3": lf(m=L3),
    "1 2h": lf(h=2),
    "2 m+h": lf(m=1, h=1),
    "3 (m+l)/2+1": lf(m=F(1, 2), l=F(1, 2), **{"1": 1}),
    "4 m/2+j+(n-m-l)/2+1": lf(m=0, j=1, n=F(1, 2), l=F(-1, 2), **{"1": 1}),
    "5 (n+j-h)/2+2": lf(n=F(1, 2), j=F(1, 2), h=F(-1, 2), **{"1": 2}),
}
res = {}
for name, form in ROWS.items():
    x = dict(form); steps = []
    for v in ["l", "h", "j", "m"]:
        if v not in x: continue
        coef = x.pop(v)
        if coef == (0, 0): continue
        sg = sign(coef); lo, hi = BOUNDS[v]
        x = add(x, hi if sg > 0 else lo, coef); steps.append(f"{v}->{'upper' if sg > 0 else 'lower'}")
    # remaining form in n, E, 1 ; need coef_n <= c, coef_E <= 2, const <= 4 for all H in interval
    def worst(v):
        p, q = x.get(v, (F(0), F(0))); return max(p + q * HLO, p + q * HHI)
        # affine in H: max at an endpoint
    cn, cE, c1 = worst("n"), worst("E"), worst("1")
    res[name] = dict(steps=steps, coef_n_max=str(cn), coef_n_float=float(cn), coef_E_max=str(cE),
                     const_max=str(c1), holds=(cn <= c and cE <= 2 and c1 <= 4),
                     n_margin=float(c - cn))
out = dict(method=__doc__.split("\n")[1], H_interval=[str(HLO), str(HHI)], log2_3_upper=str(L3),
           rows=res, all_hold=all(r["holds"] for r in res.values()))
open(sys.argv[1], "w").write(json.dumps(out, indent=1))
print(json.dumps({k: (v["holds"], v["coef_n_float"]) for k, v in res.items()}), out["all_hold"])
