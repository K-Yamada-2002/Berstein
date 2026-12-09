import FloorAtomicData
namespace Berstein.FloorAtomic
open Berstein.FixedFloorGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem ok0 : guardCaseOK choose far case0 = true := by decide +kernel
end Berstein.FloorAtomic
