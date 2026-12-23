import TernaryAnnulusGuardBase
namespace Berstein.TernaryAnnulus.Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxHeartbeats 0
set_option maxRecDepth 15000
def tree_p4 : String := "."
theorem checked_p4 : checked profile 5 (some (4)) tree_p4 = true := by decide +kernel
def tree_p5 : String := "LRL......."
theorem checked_p5 : checked profile 5 (some (5)) tree_p5 = true := by decide +kernel
end Berstein.TernaryAnnulus.Guard
