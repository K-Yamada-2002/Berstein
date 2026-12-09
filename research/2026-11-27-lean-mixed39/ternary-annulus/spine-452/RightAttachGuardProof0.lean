import RightAttachGuardCases
namespace Berstein.RightAttach
open Berstein.RightAttachGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem ok0 : guardCaseOK 0 far0 case0 = true := by decide +kernel
end Berstein.RightAttach
