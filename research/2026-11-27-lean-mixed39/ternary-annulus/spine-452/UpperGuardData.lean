import UpperGuardProof0
import UpperGuardProof1
import UpperGuardProof2
namespace Berstein.UpperRelease
open Berstein.UpperGuard
theorem guard_all (i : Fin 3) : guardCaseOK i (farAt i) (caseAt i) = true := by
  have h : i.val = 0 ∨ i.val = 1 ∨ i.val = 2 := by omega
  rcases h with h | h | h
  · have eq : i = 0 := Fin.ext h
    rw [eq]
    exact ok0
  · have eq : i = 1 := Fin.ext h
    rw [eq]
    exact ok1
  · have eq : i = 2 := Fin.ext h
    rw [eq]
    exact ok2

end Berstein.UpperRelease
