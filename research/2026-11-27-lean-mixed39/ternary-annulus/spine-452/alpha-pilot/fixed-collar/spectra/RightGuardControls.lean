import ProtectedRightGuard

namespace Berstein.ProtectedRightGuard
open Berstein.GuardTree

/-- The same physical pattern is allowed as a frozen exception,
but ruled out when its leftmost digit is newly appended. -/
theorem fixed_not_pruned :
    impossible (mkProfile [3,1,3,1,3] [] 5) (-3)
      [one,three] [one,three] = false := by decide +kernel

theorem append_pruned :
    impossible (mkProfile [3,1,3,1] [] 5) (-3)
      [one,three] [one,three] = true := by decide +kernel

theorem marked_not_pruned :
    impossible (mkProfile [1,3] [1,3] 5) 0
      [one,three] [one,three] = false := by decide +kernel

#print axioms fixed_not_pruned
#print axioms append_pruned
#print axioms marked_not_pruned
end Berstein.ProtectedRightGuard
