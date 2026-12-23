import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treep3 : String := "."
theorem okp3 : checked profile 22 (some (3 : ℤ)) treep3 = true := by decide +kernel
def treep4 : String := "LR....."
theorem okp4 : checked profile 22 (some (4 : ℤ)) treep4 = true := by decide +kernel
def treep5 : String := "."
theorem okp5 : checked profile 22 (some (5 : ℤ)) treep5 = true := by decide +kernel
def treep6 : String := "L..."
theorem okp6 : checked profile 22 (some (6 : ℤ)) treep6 = true := by decide +kernel
end Berstein.B19Guard
