import R39C5Base
namespace Berstein.R39Guard.C5
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_p11 : String := "LRLR.LRL..R..LRL............RRLR..L..RLR.LL....................."
theorem case_p11 : checked profile 16 (some (11)) tree_p11 = true := by decide +kernel
def tree_p12 : String := "LRLR.LRL..R..LRL............RRLR..L..RLR.LLRL........................."
theorem case_p12 : checked profile 16 (some (12)) tree_p12 = true := by decide +kernel
def tree_p13 : String := "LRLR.LRL..R..LRL.RRLR..L...................RRLR..L..RLR.LLRL........................."
theorem case_p13 : checked profile 16 (some (13)) tree_p13 = true := by decide +kernel
def tree_p14 : String := "LRLR.LRL..R..LRL.RRLR..L...................RRLR..L..RLR.LLRL........................."
theorem case_p14 : checked profile 16 (some (14)) tree_p14 = true := by decide +kernel
end Berstein.R39Guard.C5
