import UpperGuardCases
namespace Berstein.UpperRelease
open Berstein.UpperGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem ok1 : guardCaseOK 1 far1 case1 = true := by decide +kernel
end Berstein.UpperRelease
