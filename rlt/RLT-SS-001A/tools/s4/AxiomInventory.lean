import DistinctSums
import Arithmetic
import Lean
/-! RLT-SS-001A S4: transitive axiom and trust inventory for the solver-only targets.
Prints one JSON object per target and a cone summary. Reads the environment only. -/
open Lean

def targets : List Name := [
  `DistinctSums.Executable.solve_draft_spec,
  `DistinctSums.Executable.solve_draft_counted_exponential,
  `DistinctSums.Executable.BitRAM.run_draft_ram_value,
  `DistinctSums.Executable.BitRAM.run_draft_ram_charges,
  `DistinctSums.Executable.BitRAM.draft_accounts_eq,
  `DistinctSums.exponent_budget,
  `DistinctSums.rounded_stage_budget,
  `DistinctSums.Executable.BitRAM.Arithmetic.karatsuba_correct,
  `DistinctSums.Executable.BitRAM.Arithmetic.newton_quot_rem_correct]

def special : List Name := [``Lean.ofReduceBool, ``Lean.ofReduceNat, ``Lean.reduceBool,
  ``Lean.reduceNat, ``Lean.trustCompiler]

def kernelNat : List Name := [``Nat.add, ``Nat.sub, ``Nat.mul, ``Nat.div, ``Nat.mod, ``Nat.gcd,
  ``Nat.beq, ``Nat.ble, ``Nat.land, ``Nat.lor, ``Nat.xor, ``Nat.shiftLeft, ``Nat.shiftRight,
  ``Nat.pow, ``Nat.log2, ``String.mk, ``Char.ofNat]

def q (s : String) : String := "\"" ++ s ++ "\""
def arr (xs : List String) : String := "[" ++ ",".intercalate (xs.map q) ++ "]"

def cone (env : Environment) (root : Name) : IO (Array Name) := do
  let seen ← IO.mkRef (∅ : NameSet)
  let stack ← IO.mkRef [root]
  let order ← IO.mkRef (#[] : Array Name)
  repeat
    match (← stack.get) with
    | [] => break
    | n :: rest =>
      stack.set rest
      if (← seen.get).contains n then continue
      seen.modify (·.insert n)
      order.modify (·.push n)
      if let some ci := env.find? n then
        let mut nexts := ci.getUsedConstantsAsSet.toList
        if let .inductInfo iv := ci then nexts := nexts ++ iv.ctors
        stack.modify (nexts ++ ·)
  order.get

#eval show CoreM Unit from do
  let env ← getEnv
  for t in targets do
    unless env.contains t do
      IO.println ("{\"target\":" ++ q t.toString ++ ",\"status\":\"MISSING\"}"); continue
    let ns ← cone env t
    let mut axs := #[]; let mut opq := #[]; let mut uns := #[]; let mut par := #[]
    let mut impl := #[]; let mut ext := #[]; let mut sp := #[]; let mut kn := #[]
    for n in ns do
      if let some ci := env.find? n then
        if let .axiomInfo _ := ci then axs := axs.push n.toString
        if let .opaqueInfo _ := ci then opq := opq.push n.toString
        if ci.isUnsafe then uns := uns.push n.toString
        if let .defnInfo d := ci then
          if d.safety == .partial then par := par.push n.toString
      if (Compiler.implementedByAttr.getParam? env n).isSome then impl := impl.push n.toString
      if isExtern env n then ext := ext.push n.toString
      if special.contains n then sp := sp.push n.toString
      if kernelNat.contains n then kn := kn.push n.toString
    IO.println ("{\"target\":" ++ q t.toString ++ ",\"cone_size\":" ++ toString ns.size ++
      ",\"axioms\":" ++ arr axs.toList ++ ",\"opaque\":" ++ arr opq.toList ++
      ",\"unsafe\":" ++ arr uns.toList ++ ",\"partial\":" ++ arr par.toList ++
      ",\"implemented_by\":" ++ arr impl.toList ++ ",\"extern\":" ++ arr ext.toList ++
      ",\"special\":" ++ arr sp.toList ++ ",\"kernel_literal_ops\":" ++ arr kn.toList ++ "}")

#print axioms DistinctSums.Executable.solve_draft_spec
#print axioms DistinctSums.Executable.solve_draft_counted_exponential
#print axioms DistinctSums.Executable.BitRAM.run_draft_ram_value
#print axioms DistinctSums.Executable.BitRAM.run_draft_ram_charges
#print axioms DistinctSums.Executable.BitRAM.draft_accounts_eq
#print axioms DistinctSums.exponent_budget
#print axioms DistinctSums.rounded_stage_budget
#print axioms DistinctSums.Executable.BitRAM.Arithmetic.karatsuba_correct
#print axioms DistinctSums.Executable.BitRAM.Arithmetic.newton_quot_rem_correct
