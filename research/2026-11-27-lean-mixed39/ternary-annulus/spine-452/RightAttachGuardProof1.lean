import RightAttachGuardCases
namespace Berstein.RightAttach
open Berstein.RightAttachGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem ok1 : guardCaseOK 1 far1 case1 = true := by decide +kernel
end Berstein.RightAttach
