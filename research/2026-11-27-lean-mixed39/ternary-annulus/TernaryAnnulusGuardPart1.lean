import TernaryAnnulusGuardBase
namespace Berstein.TernaryAnnulus.Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxHeartbeats 0
set_option maxRecDepth 15000
def tree_m1 : String := "."
theorem checked_m1 : checked profile 5 (some (-1)) tree_m1 = true := by decide +kernel
def tree_p1 : String := "."
theorem checked_p1 : checked profile 5 (some (1)) tree_p1 = true := by decide +kernel
def tree_p2 : String := "LRL..R......."
theorem checked_p2 : checked profile 5 (some (2)) tree_p2 = true := by decide +kernel
def tree_p3 : String := "."
theorem checked_p3 : checked profile 5 (some (3)) tree_p3 = true := by decide +kernel
end Berstein.TernaryAnnulus.Guard
