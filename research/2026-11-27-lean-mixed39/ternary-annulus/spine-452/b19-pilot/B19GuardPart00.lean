import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treem22 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR.L.R..LL.RLR..L..R.LLR..LL..RR..LL.R...........................................RRLR..L.RLR.L.RLR.L.........................."
theorem okm22 : checked profile 22 (some (-22 : ℤ)) treem22 = true := by decide +kernel
def treem21 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR.L.R..LL.RLR..L..R.LLR..LL..RR..LL.R...........................................RRLR..L.RLR.L.RLR.L.........................."
theorem okm21 : checked profile 22 (some (-21 : ℤ)) treem21 = true := by decide +kernel
def treem20 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR.L.R..LL.RLR..L..R.LLR..LL..R......................................RRLR..L.RLR.L.RLR.L.........................."
theorem okm20 : checked profile 22 (some (-20 : ℤ)) treem20 = true := by decide +kernel
def treem19 : String := "LRLR.LRL..R.LRL.R.LRL.R..LR.L.R..LL.RLR..L..R.LLR..LL..R......................................RRLR..L.RLR.L.RLR.L.........................."
theorem okm19 : checked profile 22 (some (-19 : ℤ)) treem19 = true := by decide +kernel
end Berstein.B19Guard
