import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treep19 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L..RR.LRL..R..L.RRL.........................................."
theorem okp19 : checked profile 22 (some (19 : ℤ)) treep19 = true := by decide +kernel
def treep20 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L..RR.LRL..R..L.RRL..RR..L............................................"
theorem okp20 : checked profile 22 (some (20 : ℤ)) treep20 = true := by decide +kernel
def treep21 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L..RR.LRL..R..L.RRL..RR..LL.............................................."
theorem okp21 : checked profile 22 (some (21 : ℤ)) treep21 = true := by decide +kernel
def treep22 : String := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L..RR.LRL..R..L.RRL..RR..LL..RR.L................................................."
theorem okp22 : checked profile 22 (some (22 : ℤ)) treep22 = true := by decide +kernel
end Berstein.B19Guard
