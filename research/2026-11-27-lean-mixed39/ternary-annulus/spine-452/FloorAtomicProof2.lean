import FloorAtomicData
namespace Berstein.FloorAtomic
open Berstein.FixedFloorGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem ok2 : guardCaseOK choose far case2 = true := by decide +kernel
end Berstein.FloorAtomic
