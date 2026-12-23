import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treem18 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR.L.R..LL.RLR..L..R...............................RRLR..L.RLR.L.RLR.L.........................."
theorem okm18 : checked profile 22 (some (-18 : ℤ)) treem18 = true := by decide +kernel
def treem17 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR.L.R..LL.RLR..L..R...............................RRLR..L.RLR.L.RLR.L.........................."
theorem okm17 : checked profile 22 (some (-17 : ℤ)) treem17 = true := by decide +kernel
def treem16 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR.L.R..LL.R...........................RRLR..L.RLR.L.RLR.L.........................."
theorem okm16 : checked profile 22 (some (-16 : ℤ)) treem16 = true := by decide +kernel
def treem15 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR.L.R..LL.R...........................RRLR..L.RLR.L.RLR.L.........................."
theorem okm15 : checked profile 22 (some (-15 : ℤ)) treem15 = true := by decide +kernel
end Berstein.B19Guard
