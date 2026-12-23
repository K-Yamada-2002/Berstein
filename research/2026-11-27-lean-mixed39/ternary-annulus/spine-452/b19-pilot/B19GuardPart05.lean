import B19GuardBase
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
def treem2 : String := "."
theorem okm2 : checked profile 22 (some (-2 : ℤ)) treem2 = true := by decide +kernel
def treem1 : String := "."
theorem okm1 : checked profile 22 (some (-1 : ℤ)) treem1 = true := by decide +kernel
def treep1 : String := "."
theorem okp1 : checked profile 22 (some (1 : ℤ)) treep1 = true := by decide +kernel
def treep2 : String := "."
theorem okp2 : checked profile 22 (some (2 : ℤ)) treep2 = true := by decide +kernel
end Berstein.B19Guard
