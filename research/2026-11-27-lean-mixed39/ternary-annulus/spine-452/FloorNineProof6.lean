import FloorNineData
namespace Berstein.FloorNine
open Berstein.FixedFloorGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem ok6 : guardCaseOK choose far case6 = true := by decide +kernel
end Berstein.FloorNine
