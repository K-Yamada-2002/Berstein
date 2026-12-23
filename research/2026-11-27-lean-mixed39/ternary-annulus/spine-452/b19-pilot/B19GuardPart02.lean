import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treem14 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR......................RRLR..L.RLR.L.RLR.L.........................."
theorem okm14 : checked profile 22 (some (-14 : ℤ)) treem14 = true := by decide +kernel
def treem13 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR......................RRLR..L.RLR.L.RLR........................."
theorem okm13 : checked profile 22 (some (-13 : ℤ)) treem13 = true := by decide +kernel
def treem12 : String := "LRLR.LRL..R.LRL.R.LR.................RRLR..L.RLR.L.R....................."
theorem okm12 : checked profile 22 (some (-12 : ℤ)) treem12 = true := by decide +kernel
def treem11 : String := "LRLR.LRL..R.LRL.R..............RRLR..L.RLR..................."
theorem okm11 : checked profile 22 (some (-11 : ℤ)) treem11 = true := by decide +kernel
end Berstein.B19Guard
