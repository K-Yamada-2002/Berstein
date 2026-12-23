import AnnulusWindowPilot
import RightGuardArms
import RightGuardShift

namespace Berstein.RightAnnulusWindow
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.ProtectedRightGuard

structure Streams where
  leftHead : Nat → PartialQuotient
  rightHead : Nat → PartialQuotient
  period : Nat → PartialQuotient
  leftEnd : Nat → PartialQuotient
  rightEnd : Nat → PartialQuotient

def Streams.head (d : Streams) (r : Bool) : Nat → PartialQuotient :=
  if r then d.rightHead else d.leftHead

def Streams.rest (d : Streams) (r : Bool) : Nat → PartialQuotient :=
  if r then d.rightEnd else d.leftEnd

def headRead (d : Streams) (r : Bool) (i : Int) : PartialQuotient :=
  d.head r i.toNat

def arm (d : Streams) (r : Bool) (n : Int) (i : Nat) : PartialQuotient :=
  let a := tag n (i : Int)
  if a.1 = 0 then headRead d r a.2 else
  if a.1 = 1 then d.period a.2.toNat else d.rest r a.2.toNat

def stream (d : Streams) (n : Int) : Int → PartialQuotient :=
  rooted (arm d false n) (arm d true n)

def axis (r : Bool) (i : Int) : Int := if r then i+1 else -(i+1)

def signedRead (d : Streams) (r : Bool) (n i : Int) : PartialQuotient :=
  if 0 ≤ i then arm d r n i.toNat else if i = -1 then three
  else arm d (!r) n (-i-2).toNat

theorem axis_read (d : Streams) (r : Bool) (n i : Int) :
    stream d n (axis r i) = signedRead d r n i := by
  cases r <;> simp only [axis, Bool.false_eq_true, if_false, if_true, stream, rooted,
    signedRead,Bool.not_false,Bool.not_true]
  all_goals
    by_cases h : 0 ≤ i
    · simp only [if_pos h]
      first
      | rw [if_pos (by omega)]
        congr 1
        omega
      | rw [if_neg (by omega),if_neg (by omega)]
        congr 1
        omega
    · by_cases m : i = -1
      · subst i; norm_num
      · by_cases g : i < -1
        · rw [if_neg h,if_neg m]
          first
          | rw [if_neg (by omega),if_neg (by omega)]
            congr 1
            omega
          | rw [if_pos (by omega)]
            congr 1
            omega
        · omega

theorem tag_initial_agrees (n : Int) (i : Nat) (hn : 5 ≤ n) (hi : i < 75) :
    tag n i = tag 5 i := by
  have e : (i : Int) < 15+12*n := by omega
  have f : (i : Int) < 15+12*(5 : Int) := by omega
  simp only [tag,if_pos e,if_pos f]

theorem signed_tag_agrees (d : Streams) (r : Bool) (n i j : Int)
    (hn : 5 ≤ n) (hi : -24 ≤ i) (hj : -24 ≤ j)
    (h : tag n i = tag 5 j) :
    signedRead d r n i = signedRead d r 5 j := by
  have tagzero (m a : Int) (m0 : a < 15) : tag m a = (0,a) := by simp [tag,m0]
  by_cases it : i < 0
  · have e : tag 5 j = (0,i) := h.symm.trans (tagzero n i (by omega))
    have je : j = i := by
      by_cases g : j < 15
      · rw [tagzero 5 j g] at e
        exact (Prod.mk.inj e).2
      · unfold tag at e
        rw [if_neg g] at e
        split at e <;> cases e
    subst j
    by_cases k : i = -1
    · simp [signedRead,k]
    · simp only [signedRead,if_neg (by omega : ¬0 ≤ i),if_neg k,arm]
      rw [tag_initial_agrees n ((-i-2).toNat) hn (by omega)]
  · have jt : 0 ≤ j := by
      by_contra! q
      rw [tagzero 5 j (by omega)] at h
      by_cases g : i < 15
      · rw [tagzero n i g] at h
        have e := (Prod.mk.inj h).2
        omega
      · unfold tag at h
        rw [if_neg g] at h
        split at h <;> cases h
    have ii := Int.toNat_of_nonneg (by omega : 0 ≤ i)
    have jj := Int.toNat_of_nonneg jt
    simp only [signedRead,if_pos (by omega : 0 ≤ i),if_pos jt,arm,ii,jj,h]

/-- A matching tagged window gives a matching real continued-fraction digit
window, including the selected actual tails and the opposite arm near the mark. -/
theorem signed_window (d : Streams) (r : Bool) (n k : Int) (hn : 5 ≤ n) (hk : 0 ≤ k) :
    ∃ j : Int, 0 ≤ j ∧
      (∀ suffix : Int, 0 ≤ suffix → k ≤ 15+12*n+suffix+2 → j ≤ 75+suffix+2) ∧
      ∀ e : Int, -24 ≤ e → e ≤ 24 →
        stream d n (axis r (k+e)) = stream d 5 (axis r (j+e)) := by
  obtain ⟨j,j0,jn,w⟩ := five_period_window n k hn hk
  refine ⟨j,j0,jn,?_⟩
  intro e el er
  rw [axis_read,axis_read]
  exact signed_tag_agrees d r n (k+e) (j+e) hn (by omega) (by omega) (w e el er)

#print axioms signed_window
end Berstein.RightAnnulusWindow
