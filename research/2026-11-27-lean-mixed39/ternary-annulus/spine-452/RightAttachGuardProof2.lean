import RightAttachGuardCases
namespace Berstein.RightAttach
open Berstein.RightAttachGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem ok2 : guardCaseOK 2 far2 case2 = true := by decide +kernel
end Berstein.RightAttach
