import DirectionalGuard
import GuardedFamilyReceipt
namespace Berstein.R39Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def p0 : Profile := ⟨[], [], [[1,3,1,3],[2,1,3,1,2],[3,1,3,1]], 1751/400⟩
def p1 : Profile := { p0 with cap := 4377195839/1000000000 }
def p (low : Bool) (l r : List Nat) : Profile := { (if low then p1 else p0) with leftRoot := l, rightRoot := r }
theorem checked_none_congr (u v : Profile) (n : Nat) (x : String)
    (h : reject u none = reject v none) (c : u.cap = v.cap) :
    checked u n none x = checked v n none x := by
  unfold checked
  rw [h,c]

end Berstein.R39Guard
