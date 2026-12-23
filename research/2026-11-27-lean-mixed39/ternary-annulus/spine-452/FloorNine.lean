import FloorNineProof0
import FloorNineProof1
import FloorNineProof2
import FloorNineProof3
import FloorNineProof4
import FloorNineProof5
import FloorNineProof6
import FloorNineProof7

namespace Berstein.FloorNine
open Berstein.FixedFloorGuard
theorem guardChecks : guards.all (guardCaseOK choose far) = true := by
  simp only [guards,List.all_cons,List.all_nil,Bool.and_true,
    ok0,ok1,ok2,ok3,ok4,ok5,ok6,ok7]
#print axioms guardChecks
end Berstein.FloorNine
