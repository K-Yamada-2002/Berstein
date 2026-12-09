import RightAttachGuardCases
namespace Berstein.RightAttach
open Berstein.RightAttachGuard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem ok4 : guardCaseOK 4 far4 case4 = true := by decide +kernel
end Berstein.RightAttach
