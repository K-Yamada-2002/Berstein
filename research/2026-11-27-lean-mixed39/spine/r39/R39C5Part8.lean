import R39C5Base
namespace Berstein.R39Guard.C5
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_p15 : String := "LRLR.LRL..R..LRL.RRLR..L..RLRL...LL..........................RRLR..L..RLR.LLRL..R..LRLR..............................."
theorem case_p15 : checked profile 16 (some (15)) tree_p15 = true := by decide +kernel
def tree_p16 : String := "LRLR.LRL..R..LRL.RRLR..L..RLRL...LLRL..............................RRLR..L..RLR.LLRL..R..LRLR..............................."
theorem case_p16 : checked profile 16 (some (16)) tree_p16 = true := by decide +kernel
end Berstein.R39Guard.C5
