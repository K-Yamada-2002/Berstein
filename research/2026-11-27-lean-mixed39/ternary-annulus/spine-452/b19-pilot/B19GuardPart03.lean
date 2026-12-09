import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treem10 : String := "LRLR.LRL..R.LR...........RRLR..L.R..............."
theorem okm10 : checked profile 22 (some (-10 : ℤ)) treem10 = true := by decide +kernel
def treem9 : String := "LRLR.LRL..R........RRLR..L.R..............."
theorem okm9 : checked profile 22 (some (-9 : ℤ)) treem9 = true := by decide +kernel
def treem8 : String := "LRLR.LR......RR.........."
theorem okm8 : checked profile 22 (some (-8 : ℤ)) treem8 = true := by decide +kernel
def treem7 : String := "LRLR...R........"
theorem okm7 : checked profile 22 (some (-7 : ℤ)) treem7 = true := by decide +kernel
end Berstein.B19Guard
