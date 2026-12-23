import SevenC0Base
namespace Berstein.SevenGuard.C0
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.SevenGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_m3 : String := "LR....."
theorem case_m3 : checked profile 10 (some (-3)) tree_m3 = true := by decide +kernel
def tree_p3 : String := "L..."
theorem case_p3 : checked profile 10 (some (3)) tree_p3 = true := by decide +kernel
def tree_m4 : String := "LR....."
theorem case_m4 : checked profile 10 (some (-4)) tree_m4 = true := by decide +kernel
def tree_p4 : String := "L..."
theorem case_p4 : checked profile 10 (some (4)) tree_p4 = true := by decide +kernel
end Berstein.SevenGuard.C0
