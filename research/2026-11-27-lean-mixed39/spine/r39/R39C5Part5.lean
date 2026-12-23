import R39C5Base
namespace Berstein.R39Guard.C5
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_p3 : String := "L..."
theorem case_p3 : checked profile 16 (some (3)) tree_p3 = true := by decide +kernel
def tree_p4 : String := "."
theorem case_p4 : checked profile 16 (some (4)) tree_p4 = true := by decide +kernel
def tree_p5 : String := "."
theorem case_p5 : checked profile 16 (some (5)) tree_p5 = true := by decide +kernel
def tree_p6 : String := "."
theorem case_p6 : checked profile 16 (some (6)) tree_p6 = true := by decide +kernel
end Berstein.R39Guard.C5
