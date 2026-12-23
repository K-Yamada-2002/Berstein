import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treep11 : String := "LRLR.LRL..R.LRL.R.L...............RRLR..L.RLR.L.RL......................."
theorem okp11 : checked profile 22 (some (11 : ℤ)) treep11 = true := by decide +kernel
def treep12 : String := "LRLR.LRL..R.LRL.R.L...............RRLR..L.RLR.L.RL......................."
theorem okp12 : checked profile 22 (some (12 : ℤ)) treep12 = true := by decide +kernel
def treep13 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L.........................."
theorem okp13 : checked profile 22 (some (13 : ℤ)) treep13 = true := by decide +kernel
def treep14 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L..RR.LRL....................................."
theorem okp14 : checked profile 22 (some (14 : ℤ)) treep14 = true := by decide +kernel
end Berstein.B19Guard
