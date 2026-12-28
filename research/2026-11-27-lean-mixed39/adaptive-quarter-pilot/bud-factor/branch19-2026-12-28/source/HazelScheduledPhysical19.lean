import HazelScheduledDuties19
import HazelPathStream19

/-! Link the selected ranked duty schedule to the actual physical word
growth. In particular the tail in the finite safety theorem is not an
independently chosen sequence: it is exactly the appended part of the
same physical arm, through every canonical swap. -/
namespace Berstein.HazelScheduledPhysical19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelDuties35 Berstein.HazelProtectRecursive19
open Berstein.HazelScheduledDuties19
open Berstein.HazelLandingSafety19
open Berstein.HazelPathStream19
open Filter
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def sideWord (w : PairWords) (side : Bool) : List Nat :=
  if side then w.right else w.left

def futureSide {flags : Berstein.HazelProtectOne19.Flags}
    (P : ScheduledPath flags) (n : Nat) : Nat → Bool → Bool
  | 0, side => side
  | m+1, side => futureSide P (n+1) m (newSide side (movePair (P.move n) (P.bin n)).swap)

def SameAppend {flags : Berstein.HazelProtectOne19.Flags}
    (P : ScheduledPath flags) (w : Nat → PairWords) : Prop :=
  ∀ n, w (n+1)=(if P.bin n<0 then
    ⟨(w n).left++(P.move n).left,(w n).right++(P.move n).right⟩
    else ⟨(w n).right++(P.move n).right,(w n).left++(P.move n).left⟩)

theorem step_append {flags : Berstein.HazelProtectOne19.Flags}
    {P : ScheduledPath flags} {w : Nat → PairWords} (h : SameAppend P w) (n : Nat) (side : Bool) :
    sideWord (w (n+1)) (newSide side (movePair (P.move n) (P.bin n)).swap)
      = sideWord (w n) side ++ (movePair (P.move n) (P.bin n)).added side := by
  rw [h n]
  by_cases hk : P.bin n<0
  · cases side <;> simp [sideWord,newSide,movePair,AppendPair.added,hk,show ¬0≤P.bin n by omega]
  · cases side <;> simp [sideWord,newSide,movePair,AppendPair.added,hk,show 0≤P.bin n by omega]

theorem unroll_append {flags : Berstein.HazelProtectOne19.Flags}
    {P : ScheduledPath flags} {w : Nat → PairWords} (h : SameAppend P w)
    (n m : Nat) (side : Bool) :
    sideWord (w (n+m)) (futureSide P n m side)
      = sideWord (w n) side ++ finiteTail P n m side := by
  induction m generalizing n side with
  | zero => simp [futureSide,finiteTail]
  | succ m ih =>
    rw [show n+(m+1)=n+1+m by omega]
    simp only [futureSide,finiteTail,beforeTail]
    rw [ih (n+1),step_append h n side,List.append_assoc]

/-- Every finite forbidden remainder of the physical arm is blocked at
an arbitrarily long actual finite future, whenever both arms grow. -/
theorem actual_future_avoids {flags : Berstein.HazelProtectOne19.Flags}
    {P : ScheduledPath flags} {w : Nat → PairWords} (h : SameAppend P w)
    (n m : Nat) {d : Duty} (hd : d∈P.duty n) :
    ¬ (sideWord (w n) d.side ++ d.word) <+:
      sideWord (w (n+m)) (futureSide P n m d.side) := by
  rw [unroll_append h n m d.side]
  intro hprefix
  exact finite_duties_safe P n m d hd
    ((List.prefix_append_right_inj _).mp hprefix)

theorem actual_landing_avoids {flags : Berstein.HazelProtectOne19.Flags}
    {P : ScheduledPath flags} {w : Nat → PairWords} (h : SameAppend P w)
    (n m : Nat) {d : Duty}
    (hd : d∈landingDuties flags (P.row n) (P.move n) (P.bin n) (P.atom (n+1))) :
    ¬ (sideWord (w (n+1)) d.side ++ d.word) <+:
      sideWord (w (n+1+m)) (futureSide P (n+1) m d.side) :=
  actual_future_avoids h (n+1) m (P.landings n d hd)

#print axioms unroll_append
#print axioms actual_future_avoids
#print axioms actual_landing_avoids
end Berstein.HazelScheduledPhysical19
