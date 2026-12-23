import DirectionalGuard
import GuardedFamilyReceipt
namespace Berstein.SevenGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def p0 : Profile := ⟨[], [], [[3,1,3],[1,2,1,3,1,2,1]], 444537/100000⟩
def p1 : Profile := p0
def p (low : Bool) (l r : List Nat) : Profile := { (if low then p1 else p0) with leftRoot := l, rightRoot := r }
theorem checked_none_congr (u v : Profile) (n : Nat) (x : String)
    (h : reject u none = reject v none) (c : u.cap = v.cap) :
    checked u n none x = checked v n none x := by
  unfold checked
  rw [h,c]

def bulk : String := "LRL.R.LR.L..R..LL.RR.L.RL..R..LRL.R..................RR..L..RR.LL.R.LR..L..RLR.L.........................."
theorem bulk0 : checked p0 10 none bulk = true := by decide +kernel
theorem bulk_plus (l r : List Nat) : checked (p false l r) 10 none bulk = true := (checked_none_congr (p false l r) p0 10 bulk rfl rfl).trans bulk0
theorem bulk_minus (l r : List Nat) : checked (reversed (p false l r)) 10 none bulk = true := (checked_none_congr (reversed (p false l r)) p0 10 bulk rfl rfl).trans bulk0
end Berstein.SevenGuard
