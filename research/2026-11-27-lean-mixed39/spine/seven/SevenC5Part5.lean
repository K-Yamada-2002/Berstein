import SevenC5Base
namespace Berstein.SevenGuard.C5
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.SevenGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_m11 : String := "LRL.R.LR.L..R..LL.RR.L.RL..R.............RR..L..RR.LL.R.................."
theorem case_m11 : checked profile 12 (some (-11)) tree_m11 = true := by decide +kernel
def tree_p11 : String := "LRL.R.LR.L..R..LL.RR.L..........RR..L..RR.LL.R.L..................."
theorem case_p11 : checked profile 12 (some (11)) tree_p11 = true := by decide +kernel
def tree_m12 : String := "LRL.R.LR.L..R..LL.RR.L.RL..R.............RR..L..RR.LL.R.LR....................."
theorem case_m12 : checked profile 12 (some (-12)) tree_m12 = true := by decide +kernel
def tree_p12 : String := "LRL.R.LR.L..R..LL.RR.L.RL..R..LRL.R..................RR..L..RR.LL.R.L..................."
theorem case_p12 : checked profile 12 (some (12)) tree_p12 = true := by decide +kernel
end Berstein.SevenGuard.C5
