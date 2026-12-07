import R39C5Base
namespace Berstein.R39Guard.C5
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_p7 : String := "LRLR.L.........."
theorem case_p7 : checked profile 16 (some (7)) tree_p7 = true := by decide +kernel
def tree_p8 : String := "LRLR.LRL.............."
theorem case_p8 : checked profile 16 (some (8)) tree_p8 = true := by decide +kernel
def tree_p9 : String := "LRLR.LRL........RRLR..L.............."
theorem case_p9 : checked profile 16 (some (9)) tree_p9 = true := by decide +kernel
def tree_p10 : String := "LRLR.LRL........RRLR..L.............."
theorem case_p10 : checked profile 16 (some (10)) tree_p10 = true := by decide +kernel
end Berstein.R39Guard.C5
