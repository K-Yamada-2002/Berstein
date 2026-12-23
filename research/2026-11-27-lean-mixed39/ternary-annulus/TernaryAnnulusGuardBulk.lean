import TernaryAnnulusGuardBase
namespace Berstein.TernaryAnnulus.Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxHeartbeats 0
set_option maxRecDepth 15000
def plus : String := "LRL.R..LR.L......R.RL.R..........."
def minus : String := "LRL.R..LR.L......R.RL.R..........."
theorem plus_ok : checked profile 5 none plus = true := by decide +kernel
theorem minus_ok : checked (reversed profile) 5 none minus = true := by decide +kernel
end Berstein.TernaryAnnulus.Guard
