import R39C5Base
namespace Berstein.R39Guard.C5
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_m6 : String := "LR....."
theorem case_m6 : checked profile 16 (some (-6)) tree_m6 = true := by decide +kernel
def tree_m5 : String := "L..."
theorem case_m5 : checked profile 16 (some (-5)) tree_m5 = true := by decide +kernel
def tree_m4 : String := "."
theorem case_m4 : checked profile 16 (some (-4)) tree_m4 = true := by decide +kernel
def tree_m3 : String := "."
theorem case_m3 : checked profile 16 (some (-3)) tree_m3 = true := by decide +kernel
end Berstein.R39Guard.C5
