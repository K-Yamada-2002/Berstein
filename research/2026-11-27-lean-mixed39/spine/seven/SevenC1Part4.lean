import SevenC1Base
namespace Berstein.SevenGuard.C1
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.SevenGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_m9 : String := "LRL.R.LR.L..R..LL.R.......RR..L..R............"
theorem case_m9 : checked profile 10 (some (-9)) tree_m9 = true := by decide +kernel
def tree_p9 : String := "LRL.R.LR.L..R..L....RR..L..RR.L..............."
theorem case_p9 : checked profile 10 (some (9)) tree_p9 = true := by decide +kernel
def tree_m10 : String := "LRL.R.LR.L..R..LL.RR.L.RL..R.............RR..L..RR.LL.R.................."
theorem case_m10 : checked profile 10 (some (-10)) tree_m10 = true := by decide +kernel
def tree_p10 : String := "LRL.R.LR.L..R..LL.RR.L..........RR..L..RR.LL.R.LR..L....................."
theorem case_p10 : checked profile 10 (some (10)) tree_p10 = true := by decide +kernel
end Berstein.SevenGuard.C1
