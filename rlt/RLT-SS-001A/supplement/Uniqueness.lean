import DistinctSums

/-!
# RLT-SS-001A supplement: uniqueness is entailed by the existing specification

This file belongs to the RLT developer session (Claude), not to the upstream author. It imports the upstream module `DistinctSums` unchanged and uses only its public declarations. The theorem statements are sealed in `STATEMENTS.lean.txt`.

Under the upstream `Distinct` promise, every in-range mask with sum `target` equals the mask that `solveDraft` returns.
-/

namespace RLT.SS001A.Supplement

open DistinctSums DistinctSums.Executable

theorem weight_testBit (weights : List ℤ) (k : ℕ) :
    weight (fun i : Fin weights.length => weights[i]) (fun i => k.testBit i.val) =
      selectedWeight weights k := by
  induction weights generalizing k with
  | nil => simp [weight, score, selectedWeight]
  | cons x xs ih =>
    have h := ih (k / 2)
    simp only [weight, score, Function.comp_apply] at h ⊢
    show ∑ i : Fin (xs.length + 1), (x :: xs)[i] * bit (k.testBit i.val) = _
    have ht : ∑ i : Fin xs.length, (x :: xs)[i.succ] * bit (k.testBit i.succ.val) =
        selectedWeight xs (k / 2) := by
      rw [← h]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      simp only [Fin.val_succ, Nat.testBit_succ]
      rfl
    rw [Fin.sum_univ_succ, ht, selectedWeight]
    simp only [Fin.val_zero, Nat.testBit_zero]
    by_cases hk : k % 2 = 1 <;> simp [hk, bit]

theorem selected_weight_injective (weights : List ℤ)
    (distinct : Distinct (fun i : Fin weights.length => weights[i]))
    {k k' : ℕ} (hk : k < 2^weights.length) (hk' : k' < 2^weights.length)
    (h : selectedWeight weights k = selectedWeight weights k') : k = k' := by
  have hf : (fun i : Fin weights.length => k.testBit i.val) =
      (fun i : Fin weights.length => k'.testBit i.val) := by
    apply distinct
    rw [weight_testBit, weight_testBit, h]
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases hi : i < weights.length
  · exact congrFun hf ⟨i, hi⟩
  · have hle : 2^weights.length ≤ 2^i := Nat.pow_le_pow_right (by decide) (by omega)
    rw [Nat.testBit_lt_two_pow (lt_of_lt_of_le hk hle),
      Nat.testBit_lt_two_pow (lt_of_lt_of_le hk' hle)]

theorem solve_draft_unique (weights : List ℤ) (target : ℤ)
    (distinct : Distinct (fun i : Fin weights.length => weights[i])) (k : ℕ)
    (hk : solveDraft weights target = some k) :
    ∀ k' < 2^weights.length, selectedWeight weights k' = target → k' = k := by
  intro k' hk' ht
  obtain ⟨hlt, hsum⟩ := (solve_draft_spec weights target distinct).1 k hk
  exact selected_weight_injective weights distinct hk' hlt (ht.trans hsum.symm)

#print axioms weight_testBit
#print axioms selected_weight_injective
#print axioms solve_draft_unique

end RLT.SS001A.Supplement
