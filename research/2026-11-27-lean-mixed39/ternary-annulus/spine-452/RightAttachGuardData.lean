import RightAttachGuardProof0
import RightAttachGuardProof1
import RightAttachGuardProof2
import RightAttachGuardProof3
import RightAttachGuardProof4
namespace Berstein.RightAttach
open Berstein.RightAttachGuard
theorem guard_all (i : Fin 5) : guardCaseOK i (farAt i) (caseAt i) = true := by
  have h : i.val = 0 ∨ i.val = 1 ∨ i.val = 2 ∨ i.val = 3 ∨ i.val = 4 := by omega
  rcases h with h | h | h | h | h
  · have eq : i = 0 := Fin.ext h
    rw [eq]
    exact ok0
  · have eq : i = 1 := Fin.ext h
    rw [eq]
    exact ok1
  · have eq : i = 2 := Fin.ext h
    rw [eq]
    exact ok2
  · have eq : i = 3 := Fin.ext h
    rw [eq]
    exact ok3
  · have eq : i = 4 := Fin.ext h
    rw [eq]
    exact ok4

end Berstein.RightAttach
