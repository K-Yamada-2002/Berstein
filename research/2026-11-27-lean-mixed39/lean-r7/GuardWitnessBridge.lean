import GuardEncoding

namespace Berstein.FastGuard
open Berstein.GuardCases Berstein.GuardTree

theorem exists_receipt_of_tree (p : Profile) (k : Option Int) (t : GuardTree.Tree)
    (bounded : depth t ≤ 41)
    (accepted : checkFast 20 (impossible p k) 3 p.cap [] [] t = true) :
    ∃ enc, replay p k enc = true := by
  let enc := String.ofList (encode t)
  have h : decode enc = some t := decode_encoded t bounded
  refine ⟨enc,?_⟩
  rw [← replayFast_eq]
  unfold replayFast
  rw [h]
  exact accepted

#print axioms exists_receipt_of_tree
end Berstein.FastGuard
