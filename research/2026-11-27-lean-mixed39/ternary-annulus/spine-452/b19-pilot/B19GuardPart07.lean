import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treep7 : String := "LRL.RRL............"
theorem okp7 : checked profile 22 (some (7 : ℤ)) treep7 = true := by decide +kernel
def treep8 : String := "LRLR.L....RRL............"
theorem okp8 : checked profile 22 (some (8 : ℤ)) treep8 = true := by decide +kernel
def treep9 : String := "LRLR.LRL........RRLR..L.RL................."
theorem okp9 : checked profile 22 (some (9 : ℤ)) treep9 = true := by decide +kernel
def treep10 : String := "LRLR.LRL..R.L.........RRLR..L.RL................."
theorem okp10 : checked profile 22 (some (10 : ℤ)) treep10 = true := by decide +kernel
end Berstein.B19Guard
