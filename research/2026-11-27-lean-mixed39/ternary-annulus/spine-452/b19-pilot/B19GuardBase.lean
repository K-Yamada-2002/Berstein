import DirectionalGuard
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def profile : Profile := ⟨[1,1,1,3,3],[1,2,1,3,2],[[1,3,1,3],[3,1,3,1],[2,1,3,1,2],[3,1,1,1,3,1,2,1,3],[3,1,2,1,3,1,1,1,3],[1,3,1,2,1,2,1,3,1],[3,1,2,1,2,1,3],[1,3,1,1,1,3,1,2,1,2,1,2,1,3],[3,1,1,1,3,1,2,1,2,1,2,1,3,1,1,1,3,1,2,1,2,1,2],[1,3,1,2,1,2,1,2,1,3,1,1,1,3,1,2,1,2,1]],4373473241263/1000000000000⟩

def far : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L..RR.LRL..R..L.RRL..RR..LL..RR.L................................................."
def farRev : String := "LRLR.LRL..R.LRL.R.LRL.R..LR.L.R..LL.RLR..L..R.LLR..LL..RR..LL.R...........................................RRLR..L.RLR.L.RLR.L.........................."
theorem farOK : checked profile 22 none far = true := by decide +kernel
theorem farRevOK : checked (reversed profile) 22 none farRev = true := by decide +kernel
end Berstein.B19Guard
