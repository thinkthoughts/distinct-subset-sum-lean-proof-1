import DistinctSums
/-! RLT-SS-001A S8-P0 driver: one query per input line "w1 ... wn | t".
Prints "<mask|none>\t<nanoseconds>" per query. -/
open DistinctSums.Executable

def main (args : List String) : IO Unit := do
  let lines ← IO.FS.lines (args.head!)
  let out ← IO.getStdout
  for line in lines do
    if line.trim.isEmpty then continue
    let parts := line.splitOn "|"
    let ws := ((parts[0]!).splitOn " ").filter (· ≠ "") |>.map String.toInt!
    let t := (parts[1]!).trim.toInt!
    let t0 ← IO.monoNanosNow
    let s := match solveDraft ws t with | some k => toString k | none => "none"
    out.putStr s
    out.flush
    let t1 ← IO.monoNanosNow
    out.putStrLn s!"\t{t1 - t0}"
