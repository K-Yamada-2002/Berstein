import DirectionalGuard
namespace Berstein.R43Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxRecDepth 4000
set_option maxHeartbeats 0
def p0 : Profile := ⟨[], [], [[1,3,1,3],[3,1,3,1],[2,1,3,1,2],[3,1,1,1,3,1,2,1,3],[3,1,2,1,3,1,1,1,3]], 4373729/1000000⟩
def p (l r : List Nat) : Profile := { p0 with leftRoot := l, rightRoot := r }
def bulk : String := "LRLR.LRL..R.LRL.R..LRL.R...................RRLR..L.RLR.L..RLR.L........................."
theorem bulk0plus : checked p0 8 none bulk = true := by decide +kernel
theorem bulk0minus : checked (reversed p0) 8 none bulk = true := by decide +kernel
theorem checked_none_congr (u v : Profile) (n : Nat) (x : String)
    (h : reject u none = reject v none) (c : u.cap = v.cap) :
    checked u n none x = checked v n none x := by
  unfold checked
  rw [h,c]

theorem bulk_plus (l r : List Nat) : checked (p l r) 8 none bulk = true :=
  (checked_none_congr (p l r) p0 8 bulk rfl rfl).trans bulk0plus

theorem bulk_minus (l r : List Nat) : checked (reversed (p l r)) 8 none bulk = true :=
  (checked_none_congr (reversed (p l r)) (reversed p0) 8 bulk rfl rfl).trans bulk0minus

#print axioms bulk_plus
#print axioms bulk_minus
end Berstein.R43Guard
