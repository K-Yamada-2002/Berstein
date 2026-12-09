import FloorAtomicProof0
import FloorAtomicProof1
import FloorAtomicProof2
import FloorAtomicProof3

namespace Berstein.FloorAtomic
open Berstein.FixedFloorGuard
theorem guardChecks : guards.all (guardCaseOK choose far) = true := by
  simp only [guards,List.all_cons,List.all_nil,Bool.and_true,
    ok0,ok1,ok2,ok3]
#print axioms guardChecks
end Berstein.FloorAtomic
