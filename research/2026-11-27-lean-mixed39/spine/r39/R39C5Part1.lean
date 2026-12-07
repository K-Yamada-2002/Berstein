import R39C5Base
namespace Berstein.R39Guard.C5
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_m14 : String := "LRLR.LRL..R..LRL.RRLR..L..R...................RRLR..L..RLR.LLRL..R..LR..........................."
theorem case_m14 : checked profile 16 (some (-14)) tree_m14 = true := by decide +kernel
def tree_m13 : String := "LRLR.LRL..R..LRL.RR...............RRLR..L..RLR.LLR......................."
theorem case_m13 : checked profile 16 (some (-13)) tree_m13 = true := by decide +kernel
def tree_m12 : String := "LRLR.LRL..R..LRL.R.............RRLR..L..RLR.................."
theorem case_m12 : checked profile 16 (some (-12)) tree_m12 = true := by decide +kernel
def tree_m11 : String := "LRLR.LRL..R..LR..........RRLR..L..R.............."
theorem case_m11 : checked profile 16 (some (-11)) tree_m11 = true := by decide +kernel
end Berstein.R39Guard.C5
