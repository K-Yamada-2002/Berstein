import FloorNineData
namespace Berstein.FloorNine
open Berstein.FixedFloorGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem ok7 : guardCaseOK choose far case7 = true := by decide +kernel
end Berstein.FloorNine
