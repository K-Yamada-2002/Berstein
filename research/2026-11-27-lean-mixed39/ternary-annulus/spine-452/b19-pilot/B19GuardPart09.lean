import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treep15 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L.............................."
theorem okp15 : checked profile 22 (some (15 : ℤ)) treep15 = true := by decide +kernel
def treep16 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L..RR.L................................."
theorem okp16 : checked profile 22 (some (16 : ℤ)) treep16 = true := by decide +kernel
def treep17 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L..RR.LRL....................................."
theorem okp17 : checked profile 22 (some (17 : ℤ)) treep17 = true := by decide +kernel
def treep18 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L..RR.LRL..R..L.RRL..RR..LL.............................................."
theorem okp18 : checked profile 22 (some (18 : ℤ)) treep18 = true := by decide +kernel
end Berstein.B19Guard
