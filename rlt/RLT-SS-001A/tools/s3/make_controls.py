"""Write the two registered S3 negative-control copies (outside the repository).
N3.1: proof of `bit_inj` replaced by `sorry` (must fail under warningAsError).
N3.2: soundness inequality in the statement of `solve_draft_spec` flipped (must fail)."""
import sys
from pathlib import Path
src, dst = Path(sys.argv[1]).read_text(encoding="utf-8"), Path(sys.argv[2])
muts = {
  "N3_1": ("@[simp] theorem bit_inj (x y : Bool) : bit x = bit y ↔ x = y := by\n  cases x <;> cases y <;> decide",
           "@[simp] theorem bit_inj (x y : Bool) : bit x = bit y ↔ x = y := by\n  sorry"),
  "N3_2": ("(∀ k, ans=some k → k<2^weights.length ∧ selectedWeight weights k=target) ∧\n    (ans=none ↔ ¬∃ k<2^weights.length",
           "(∀ k, ans=some k → 2^weights.length<k ∧ selectedWeight weights k=target) ∧\n    (ans=none ↔ ¬∃ k<2^weights.length"),
}
for k, (old, new) in muts.items():
    assert src.count(old) == 1, k
    (dst / k).mkdir(parents=True, exist_ok=True)
    (dst / k / "DistinctSums.lean").write_text(src.replace(old, new), encoding="utf-8")
    print(k, "written")
