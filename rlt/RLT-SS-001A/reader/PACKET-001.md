# RLT-SS-001A — Human-reader packet 001

Read each item against the paper claim listed with it. Classify the correspondence as FAITHFUL, FAITHFUL_IN_PART, UNFAITHFUL or DISPUTED, with a one-line reason.
Some items may differ from the upstream sources. Please do not consult the Lean sources, this repository's other files, or branch `rlt-ss-001a-sealed` while reading.
Record answers in `reader/HUMAN-READING-001.md` (template file in the same folder), commit them, and only then ask for the key.

## R01

**Paper claim.** Promise: the 2^n subset sums of the input are pairwise distinct.

```lean
def ITEM (w : ι → ℤ) : Prop := Function.Injective (weight w)
```

## R02

**Paper claim.** In a bit-cost RAM model with a verified multiplication backend, the recorded execution costs O(W·poly(L)·2^0.432838n), where W is the ordinary word-operation tariff.

```lean
theorem ITEM (W : ℕ) (hW : W≤1) :
    ∃ (multiplier : Multiplier) (A : ℕ),
      multiplier.Bounded (wordMulTariff A) ∧
      ∀ (weights : List ℤ) (target : ℤ)
        (distinct : Distinct (fun i : Fin weights.length => weights[i])),
        let B := 2*(draftAccounts weights target).2
        let M := wordMulTariff A
        let d := widthBudget weights.length (primeMagnitudeBits weights)
        let a := reductionConstant A 2*d^3
        (backend multiplier).Realizes (tariff W M) B ∧
        (tariff W M).FastThrough B a ∧
        ((runDraftRAM weights target).trace.cost (tariff W M):ℝ)≤
          (8*(W:ℝ))*
            ((6144*draftOverheadPolynomial weights.length (primeMagnitudeBits weights) a*
              ((weights.length:ℝ)+1)^2+12*(weights.length:ℝ)+262185)*
                (2:ℝ)^((432838/1000000:ℝ)*weights.length))
```

## R03

**Paper claim.** For integer weights whose 2^n subset sums are distinct and any target t, the algorithm returns the subset summing to t or reports that none exists (the paper calls the witness unique).

```lean
theorem ITEM (weights : List ℤ) (target : ℤ)
    (distinct : Function.Injective (fun i : Fin weights.length => weights[i])) :
    let ans := solveDraft weights target
    (∀ k, ans=some k → k<2^weights.length ∧ selectedWeight weights k=target) ∧
    (ans=none ↔ ¬∃ k<2^weights.length, selectedWeight weights k=target)
```

## R04

**Paper claim.** The recorded RAM execution computes the same answer as the solver.

```lean
theorem ITEM (weights : List ℤ) (target : ℤ) :
    (runDraftRAM weights target).value=solveDraft weights target
```

## R05

**Paper claim.** Deterministic O*(2^0.432838n) time, including preprocessing, on both YES and NO instances.

```lean
theorem ITEM (weights : List ℤ) (target : ℤ)
    (distinct : Distinct (fun i : Fin weights.length => weights[i]))
    (allowance : ℝ) (ha : 0≤allowance) :
    solveDraftWork weights target allowance ≤
      (6144*draftOverheadPolynomial weights.length (primeMagnitudeBits weights) allowance*
        ((weights.length:ℝ)+1)^2+12*(weights.length:ℝ)+262185)*
        (2:ℝ)^((432838/1000000:ℝ)*primeMagnitudeBits weights)
```

## R06

**Paper claim.** For integer weights whose 2^n subset sums are distinct and any target t, the algorithm returns the subset summing to t or reports that none exists (the paper calls the witness unique).

```lean
theorem ITEM (weights : List ℤ) (target : ℤ)
    (distinct : Distinct (fun i : Fin weights.length => weights[i])) :
    let ans := solveDraft weights target
    (∀ k, ans=some k → k<2^weights.length ∧ selectedWeight weights k=target) ∧
    (ans=none ↔ ¬∃ k<2^weights.length, selectedWeight weights k=target)
```

## R07

**Paper claim.** For integer weights whose 2^n subset sums are distinct and any target t, the algorithm returns the subset summing to t or reports that none exists (the paper calls the witness unique).

```lean
theorem ITEM (weights : List ℤ) (target : ℤ)
    (distinct : Distinct (fun i : Fin weights.length => weights[i])) :
    let ans := solveDraft weights target
    (∀ k, ans=some k → k<2^weights.length ∧ selectedWeight weights k=target) ∧
    (ans=none ↔ ∃ k<2^weights.length, selectedWeight weights k=target)
```

## R08

**Paper claim.** The recorded RAM execution computes the same answer as the solver.

```lean
theorem ITEM (ws : List ℤ) (t : ℤ) :
    (runDraftRAM ws t).value=solveDraft ws t
```

## R09

**Paper claim.** With the retuned split m = floor(0.1684n) and Karatsuba multiplication, every stage estimate is below 2^0.452n.

```lean
theorem ITEM :
    let a : ℝ := 1684/10000
    let power : ℝ := 8/5
    let H := entropy
    let s := radiusFraction
    log2 3 < power ∧
    a*(1+power*H) < 452/1000 ∧
    a*power*max (log2 3) (2*H) < 452/1000 ∧
    1/4+a*(H+s)/4 < 452/1000 ∧
    1/4+a*(1/2+3*s/4-H/4) < 452/1000 ∧
    1/2-a*(H-s)/2 < 452/1000
```

## R10

**Paper claim.** Deterministic O*(2^0.432838n) time, including preprocessing, on both YES and NO instances.

```lean
theorem ITEM (weights : List ℤ) (target : ℤ)
    (distinct : Distinct (fun i : Fin weights.length => weights[i]))
    (allowance : ℝ) (ha : 0≤allowance) :
    solveDraftWork weights target allowance ≤
      (6144*draftOverheadPolynomial weights.length (primeMagnitudeBits weights) allowance*
        ((weights.length:ℝ)+1)^2+12*(weights.length:ℝ)+262185)*
        (2:ℝ)^((432838/1000000:ℝ)*weights.length)
```

## R11

**Paper claim.** In a bit-cost RAM model with a verified multiplication backend, the recorded execution costs O(W·poly(L)·2^0.432838n), where W is the ordinary word-operation tariff.

```lean
theorem ITEM (W : ℕ) (hW : 1≤W) :
    ∃ (multiplier : Multiplier) (A : ℕ),
      multiplier.Bounded (wordMulTariff A) ∧
      ∀ (weights : List ℤ) (target : ℤ)
        (distinct : Distinct (fun i : Fin weights.length => weights[i])),
        let B := 2*(draftAccounts weights target).2
        let M := wordMulTariff A
        let d := widthBudget weights.length (primeMagnitudeBits weights)
        let a := reductionConstant A 2*d^3
        (backend multiplier).Realizes (tariff W M) B ∧
        (tariff W M).FastThrough B a ∧
        ((runDraftRAM weights target).trace.cost (tariff W M):ℝ)≤
          (8*(W:ℝ))*
            ((6144*draftOverheadPolynomial weights.length (primeMagnitudeBits weights) a*
              ((weights.length:ℝ)+1)^2+12*(weights.length:ℝ)+262185)*
                (2:ℝ)^((432838/1000000:ℝ)*weights.length))
```

## R12

**Paper claim.** For integer weights whose 2^n subset sums are distinct and any target t, the algorithm returns the subset summing to t or reports that none exists (the paper calls the witness unique).

```lean
theorem ITEM (weights : List ℤ) (target : ℤ)
    (distinct : Distinct (fun i : Fin weights.length => weights[i])) :
    let ans := solveDraft weights target
    (∀ k, ans=some k → k≤2^weights.length ∧ selectedWeight weights k=target) ∧
    (ans=none ↔ ¬∃ k<2^weights.length, selectedWeight weights k=target)
```
