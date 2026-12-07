import R39C5Base
namespace Berstein.R39Guard.C5
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_m10 : String := "LRLR.LRL..R..LR..........RRLR..L..R.............."
theorem case_m10 : checked profile 16 (some (-10)) tree_m10 = true := by decide +kernel
def tree_m9 : String := "LRLR.LR......RR.........."
theorem case_m9 : checked profile 16 (some (-9)) tree_m9 = true := by decide +kernel
def tree_m8 : String := "LRLR...R........"
theorem case_m8 : checked profile 16 (some (-8)) tree_m8 = true := by decide +kernel
def tree_m7 : String := "LR....."
theorem case_m7 : checked profile 16 (some (-7)) tree_m7 = true := by decide +kernel
end Berstein.R39Guard.C5
