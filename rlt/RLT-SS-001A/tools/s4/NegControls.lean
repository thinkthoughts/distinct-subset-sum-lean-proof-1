import Lean
/-! N4.1 / N4.2: synthetic trust violations. `#print axioms` must name them. -/
axiom rlt_planted_axiom : (1 : Nat) = 2
theorem rlt_n41 : (1 : Nat) = 2 := rlt_planted_axiom
theorem rlt_n42 : 2 ^ 20 = 1048576 := by native_decide
#print axioms rlt_n41
#print axioms rlt_n42
