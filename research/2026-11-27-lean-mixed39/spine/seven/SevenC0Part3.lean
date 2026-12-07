import SevenC0Base
namespace Berstein.SevenGuard.C0
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.SevenGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def tree_m7 : String := "LRL.R.LR.L..R..LL.R.......RR..L..R............"
theorem case_m7 : checked profile 10 (some (-7)) tree_m7 = true := by decide +kernel
def tree_p7 : String := "LRL.R.LR.L..R..L....RR..L..RR.L..............."
theorem case_p7 : checked profile 10 (some (7)) tree_p7 = true := by decide +kernel
def tree_m8 : String := "LRL.R.LR.L..R..LL.R.......RR..L..R............"
theorem case_m8 : checked profile 10 (some (-8)) tree_m8 = true := by decide +kernel
def tree_p8 : String := "LRL.R.LR.L..R..L....RR..L..RR.L..............."
theorem case_p8 : checked profile 10 (some (8)) tree_p8 = true := by decide +kernel
end Berstein.SevenGuard.C0
