import SevenC0Base
namespace Berstein.SevenGuard.C0
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.SevenGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_m5 : String := "LRL.R........"
theorem case_m5 : checked profile 10 (some (-5)) tree_m5 = true := by decide +kernel
def tree_p5 : String := "LRL......."
theorem case_p5 : checked profile 10 (some (5)) tree_p5 = true := by decide +kernel
def tree_m6 : String := "LRL.R.LR...R.........."
theorem case_m6 : checked profile 10 (some (-6)) tree_m6 = true := by decide +kernel
def tree_p6 : String := "LRL.R.L........."
theorem case_p6 : checked profile 10 (some (6)) tree_p6 = true := by decide +kernel
end Berstein.SevenGuard.C0
