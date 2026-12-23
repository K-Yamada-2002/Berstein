import RightAttachGuardCases
namespace Berstein.RightAttach
open Berstein.RightAttachGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem ok3 : guardCaseOK 3 far3 case3 = true := by decide +kernel
end Berstein.RightAttach
