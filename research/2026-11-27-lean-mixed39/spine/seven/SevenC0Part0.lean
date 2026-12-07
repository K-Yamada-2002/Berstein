import SevenC0Base
namespace Berstein.SevenGuard.C0
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.SevenGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_m1 : String := "."
theorem case_m1 : checked profile 10 (some (-1)) tree_m1 = true := by decide +kernel
def tree_p1 : String := "."
theorem case_p1 : checked profile 10 (some (1)) tree_p1 = true := by decide +kernel
def tree_m2 : String := "."
theorem case_m2 : checked profile 10 (some (-2)) tree_m2 = true := by decide +kernel
def tree_p2 : String := "LR....."
theorem case_p2 : checked profile 10 (some (2)) tree_p2 = true := by decide +kernel
end Berstein.SevenGuard.C0
