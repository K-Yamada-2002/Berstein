import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treem6 : String := "LR....."
theorem okm6 : checked profile 22 (some (-6 : ℤ)) treem6 = true := by decide +kernel
def treem5 : String := "LR....."
theorem okm5 : checked profile 22 (some (-5 : ℤ)) treem5 = true := by decide +kernel
def treem4 : String := "L..."
theorem okm4 : checked profile 22 (some (-4 : ℤ)) treem4 = true := by decide +kernel
def treem3 : String := "."
theorem okm3 : checked profile 22 (some (-3 : ℤ)) treem3 = true := by decide +kernel
end Berstein.B19Guard
