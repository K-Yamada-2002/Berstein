import SecondTree

namespace Berstein.SecondGuard
open Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.FastGuard
set_option maxRecDepth 6000

/-- At the exceptional pair the rational tail box does not suffice;
the exact periodic comparison is needed. -/
theorem insufficient_forward_box :
    checkFast 24 (reject profile none) 3 testFloor exceptionL exceptionR .leaf = false := by
  decide +kernel

theorem insufficient_reverse_box :
    checkFast 24 (reject (reversed profile) none) 3 testFloor exceptionR exceptionL .leaf = false := by
  decide +kernel

#print axioms insufficient_forward_box
#print axioms insufficient_reverse_box
end Berstein.SecondGuard
