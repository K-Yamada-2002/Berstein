import Reuse1211GuardBase
namespace Berstein.AnnulusReuse.Guard1211
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxHeartbeats 0
set_option maxRecDepth 15000
def tree_m5 : String := "LRL.R...R......."
theorem checked_m5 : checked profile 5 (some (-5)) tree_m5 = true := by decide +kernel
def tree_m4 : String := "."
theorem checked_m4 : checked profile 5 (some (-4)) tree_m4 = true := by decide +kernel
def tree_m3 : String := "."
theorem checked_m3 : checked profile 5 (some (-3)) tree_m3 = true := by decide +kernel
def tree_m2 : String := "."
theorem checked_m2 : checked profile 5 (some (-2)) tree_m2 = true := by decide +kernel
end Berstein.AnnulusReuse.Guard1211
