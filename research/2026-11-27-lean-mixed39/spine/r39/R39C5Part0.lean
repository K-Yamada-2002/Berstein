import R39C5Base
namespace Berstein.R39Guard.C5
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_plus : String := "LRLR.LRL..R..LRL.RRLR..L..RLRL...LLRL..R..LRL.R...................................RRLR..L..RLR.LLRL..R..LRLR...RRLR..L..RLR.L........................................."
theorem case_plus : checked profile 16 none tree_plus = true := by decide +kernel
def tree_minus : String := "LRLR.LRL..R..LRL.RRLR..L..RLRL...LLRL..R..LRL.R...................................RRLR..L..RLR.LLRL..R..LRLR...RRLR..L..RLR.L........................................."
theorem case_minus : checked (reversed profile) 16 none tree_minus = true := by decide +kernel
def tree_m16 : String := "LRLR.LRL..R..LRL.RRLR..L..RLR.......................RRLR..L..RLR.LLRL..R..LRLR...R.............................."
theorem case_m16 : checked profile 16 (some (-16)) tree_m16 = true := by decide +kernel
def tree_m15 : String := "LRLR.LRL..R..LRL.RRLR..L..R...................RRLR..L..RLR.LLRL..R..LR..........................."
theorem case_m15 : checked profile 16 (some (-15)) tree_m15 = true := by decide +kernel
end Berstein.R39Guard.C5
