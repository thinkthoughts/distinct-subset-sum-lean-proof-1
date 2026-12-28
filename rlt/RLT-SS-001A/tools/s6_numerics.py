"""RLT-SS-001A S6 independent numerical verification (Amendment-001 Part C).

Two independent methods, neither using the artifact's Lean code:
  M1  mpmath interval arithmetic (iv, 256-bit);
  M2  exact rational enclosures of ln via the atanh series with a proven tail bound.
Plus exact integer checks of the numerical premises the Lean certificate cites,
and a finite-n grid check of the rounded stage budget.

Usage: python3 -I s6_numerics.py OUT_DIR [N_MAX]
"""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

from mpmath import iv, mp

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
N_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 4096
iv.prec = 256
mp.prec = 256

s, a, c = F(67, 250), F(117709, 500000), F(432838, 1000000)
ROWS = ["prime_log2_3", "prime_2H", "cover", "left_lists", "right_lists", "join"]


def rows_of(A, S, H, L3, one=1):
    return {
        "prime_log2_3": A * L3,
        "prime_2H": A * 2 * H,
        "cover": A * (one + H),
        "left_lists": F(1, 4) + A * (H + S) / 4 if isinstance(A, F) else one / 4 + A * (H + S) / 4,
        "right_lists": (F(1, 4) + A * (F(1, 2) + 3 * S / 4 - H / 4)) if isinstance(A, F)
        else one / 4 + A * (one / 2 + 3 * S / 4 - H / 4),
        "join": (F(1, 2) - A * (H - S) / 2) if isinstance(A, F) else one / 2 - A * (H - S) / 2,
    }


# ---------- M1: mpmath interval arithmetic ----------
def ivq(q): return iv.mpf(q.numerator) / iv.mpf(q.denominator)
def ivlog2(x): return iv.log(x) / iv.log(iv.mpf(2))
S1, A1, C1 = ivq(s), ivq(a), ivq(c)
H1 = S1 * ivlog2(1 / S1) + (1 - S1) * ivlog2(1 / (1 - S1))
L31 = ivlog2(iv.mpf(3))
m1 = {}
for k, v in rows_of(A1, S1, H1, L31, one=iv.mpf(1)).items():
    m1[k] = dict(lo=mp.nstr(v.a, 20), hi=mp.nstr(v.b, 20), below_c=bool(v.b < C1.a),
                 margin_lo=mp.nstr((C1 - v).a, 8))
M1 = dict(H=[mp.nstr(H1.a, 20), mp.nstr(H1.b, 20)], log2_3=[mp.nstr(L31.a, 20), mp.nstr(L31.b, 20)], rows=m1)


# ---------- M2: exact rational atanh enclosures ----------
def ln_bounds(x, terms=80):
    """x > 0 rational. ln x = 2*sum_{k>=0} y^(2k+1)/(2k+1), y=(x-1)/(x+1), |y|<1."""
    y = (x - 1) / (x + 1)
    sgn = 1 if y >= 0 else -1
    y = abs(y)
    partial, p = F(0), y
    for k in range(terms):
        partial += p / (2 * k + 1)
        p *= y * y
    tail = p / ((2 * terms + 1) * (1 - y * y))  # sum of remaining terms <= this
    lo, hi = 2 * partial, 2 * (partial + tail)
    return (lo, hi) if sgn > 0 else (-hi, -lo)


def div_iv(n, d):  # positive intervals
    return (n[0] / d[1], n[1] / d[0])


ln2 = ln_bounds(F(2)); ln3 = ln_bounds(F(3))
lA = ln_bounds(1 / s); lB = ln_bounds(1 / (1 - s))
g1, g2 = div_iv(lA, ln2), div_iv(lB, ln2)
H2 = (s * g1[0] + (1 - s) * g2[0], s * g1[1] + (1 - s) * g2[1])
L32 = div_iv(ln3, ln2)


def row_bounds(Hb, L3b):
    """Each row is linear in H (and log2 3); evaluate at both endpoints."""
    out_ = {}
    for k in ROWS:
        vals = [rows_of(a, s, h, l3)[k] for h in Hb for l3 in L3b]
        out_[k] = (min(vals), max(vals))
    return out_


m2rows = row_bounds(H2, L32)
M2 = dict(H=[float(H2[0]), float(H2[1])], H_width=float(H2[1] - H2[0]),
          rows={k: dict(lo=float(v[0]), hi=float(v[1]), below_c=v[1] < c,
                        margin_lo_e6=float((c - v[1]) * 10**6)) for k, v in m2rows.items()})


# ---------- Exact integer checks of the Lean certificate's numeric premises ----------
def pow_lt(base_num, base_den, b, a):
    """(base)^b < 2^a, exactly."""
    return base_num**b < (2**a) * base_den**b


def two_pow_lt(base_num, base_den, b, a):
    """2^a < (base)^b, exactly."""
    return (2**a) * base_den**b < base_num**b


premises = {
    "lo1: 2^1856 < (250/67)^977": two_pow_lt(250, 67, 977, 1856),
    "hi1: (250/67)^329 < 2^625": pow_lt(250, 67, 329, 625),
    "lo2: 2^275 < (250/183)^611": two_pow_lt(250, 183, 611, 275),
    "hi2: (250/183)^591 < 2^266": pow_lt(250, 183, 591, 266),
    "h3: 3^200 < 2^317": pow_lt(3, 1, 200, 317),
    "karatsuba: 3^5 < 2^8": pow_lt(3, 1, 5, 8),
}
H_lean_lo = s * F(1856, 977) + (1 - s) * F(275, 611)
H_lean_hi = s * F(625, 329) + (1 - s) * F(266, 591)
lean_interval = (F(8385776, 10**7), F(8385805, 10**7))
lean_rows = row_bounds((lean_interval[0], lean_interval[1]), (F(317, 200), F(317, 200)))
lean_cert = dict(
    premises=premises,
    premises_imply_entropy_bounds=dict(
        derived_lo=float(H_lean_lo), derived_hi=float(H_lean_hi),
        lo_ok=H_lean_lo > lean_interval[0], hi_ok=H_lean_hi < lean_interval[1]),
    lean_interval_contains_H=dict(M2=lean_interval[0] < H2[0] and H2[1] < lean_interval[1]),
    exponent_budget_from_lean_interval={k: dict(worst=float(v[1]), below_c=v[1] < c,
                                                margin_e6=float((c - v[1]) * 10**6))
                                        for k, v in lean_rows.items()},
)

# Paper's printed values and printed H interval
paper = dict(printed={"prime": 0.394834, "cover": 0.432835, "left_lists": 0.315128,
                      "right_lists": 0.365674, "join": 0.432838},
             H_interval_printed=["0.8385800999548", "0.83858009999549"])
paper["H_printed_interval_contains_M2_enclosure"] = (
    F("0.8385800999548") <= H2[0] and H2[1] <= F("0.83858009999549"))
prime_row = max(m2rows["prime_log2_3"][1], m2rows["prime_2H"][1])
paper["recomputed_6dp"] = {
    "prime": round(float(prime_row), 6), "cover": round(float(m2rows["cover"][1]), 6),
    "left_lists": round(float(m2rows["left_lists"][1]), 6),
    "right_lists": round(float(m2rows["right_lists"][1]), 6),
    "join": round(float(m2rows["join"][1]), 6)}

# ---------- Rounded stage budget on the integer grid ----------
mid_H = (H2[0] + H2[1]) / 2
H_hi_q = H2[1]; H_lo_q = H2[0]
log2_3_hi = L32[1]


def log2_int_bounds(x):
    """Rational enclosure of log2 of a positive integer."""
    e = x.bit_length() - 1
    r = F(x, 2**e)  # in [1,2)
    lr = ln_bounds(r, 60)
    return (e + lr[0] / ln2[1], e + lr[1] / ln2[0])


grid = dict(n_min=17, n_max=N_MAX, violations=[], entropy_error_violations=[],
            ell_hypothesis_violations=[], max_row_minus_cn_over_2E4=0.0, worst_case_n=None)
worst_slack = None
for n in range(17, N_MAX + 1):
    m = 117709 * n // 500000
    j = 67 * m // 250
    C = math.comb(m, j)
    hb = log2_int_bounds(C)
    E = log2_int_bounds(m + 1)
    E = (E[0] + 3, E[1] + 3)  # paper/Lean E = log2(m+1)+3 (upper end used for allowance)
    # Paper claim |log2 C(m,j) - mH| <= log2(m+1)+3
    dev_hi = max(abs(hb[1] - m * H_lo_q), abs(hb[0] - m * H_hi_q))
    if dev_hi > E[0]:
        grid["entropy_error_violations"].append(n)
    ell = (n - 2 * m + (C.bit_length() - 1) + j) // 2  # outsideLeft, Nat.log2 = bit_length-1
    # Hypothesis hℓ of rounded_stage_budget with h = log2 C(m,j)
    if not ((n - 2 * m + hb[1] + j) / 2 - 1 <= ell <= (n - 2 * m + hb[0] + j) / 2):
        grid["ell_hypothesis_violations"].append(n)
    vols = [m * log2_3_hi, 2 * hb[1], m + hb[1], F(m + ell, 2) + 1,
            F(m, 2) + j + F(n - m - ell, 2) + 1, F(n + j, 2) - hb[0] / 2 + 2]
    allowance = c * n + 2 * E[0] + 4
    for i, v in enumerate(vols):
        if v > allowance:
            grid["violations"].append([n, i])
    ratio = max(float((v - c * n) / (2 * E[0] + 4)) for v in vols)
    if worst_slack is None or ratio > worst_slack:
        worst_slack, grid["worst_case_n"] = ratio, n
grid["max_row_minus_cn_over_2E4"] = worst_slack
grid["note"] = ("h is taken as log2 C(m,j) (the Lean binomial in outsideLeft). The prime threshold "
                "K of the Lean development is not identified with C(m,j) by this static check.")

# ---------- Negative controls ----------
a_pert = a + F(1, 10**5)
cover_pert = a_pert * (1 + H2[0])
N61 = dict(alpha_perturbed=float(a_pert), cover_row_lo=float(cover_pert), exceeds_c=cover_pert > c,
           detected=cover_pert > c)
kar = dict(
    cover_power_log2_3=float(a * (1 + L32[1] * H2[1])),
    prime_power_log2_3=float(a * L32[1] * max(L32[1], 2 * H2[1])),
    status="INCOMPLETE",
    reason="The paper gives about 0.686 with no formula; the RetunedKaratsuba row shapes at the "
           "original split do not determine that aggregate, so N6.2 cannot be evaluated as registered.")

# ---------- C9: retuned split, Karatsuba power 8/5 ----------
ar, pw = F(1684, 10000), F(8, 5)
H = H2


def c9_rows(h):
    return [ar * (1 + pw * h), ar * pw * max(L32[1], 2 * h), F(1, 4) + ar * (h + s) / 4,
            F(1, 4) + ar * (F(1, 2) + 3 * s / 4 - h / 4), F(1, 2) - ar * (h - s) / 2]


c9 = [max(x, y) for x, y in zip(c9_rows(H[0]), c9_rows(H[1]))]
C9 = dict(rows_worst=[float(x) for x in c9], all_below_0_452=all(x < F(452, 1000) for x in c9),
          log2_3_lt_8_5=premises["karatsuba: 3^5 < 2^8"])

result = dict(M1_mpmath_interval=M1, M2_exact_rational=M2, lean_certificate_premises=lean_cert,
              paper_comparison=paper, rounded_grid=grid, N6_1=N61, N6_2_karatsuba=kar, C9_retuned=C9)
(out / "s6_results.json").write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
print(json.dumps({k: result[k] for k in ["N6_1", "C9_retuned"]}, default=str, indent=1))
