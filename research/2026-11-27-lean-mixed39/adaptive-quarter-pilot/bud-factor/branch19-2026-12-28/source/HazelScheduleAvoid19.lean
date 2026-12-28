import HazelScheduledPhysical19
import HazelPhysicalCut19
import HazelMarkedWords35

/-! A finite local cut criterion is sufficient along the same
physical ranked path, even with empty restrictions and canonical
arm swaps. The ordinary physical state is not silently identified
with the possibly restricted numerical state. -/
namespace Berstein.HazelScheduleAvoid19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelScheduledDuties19
open Berstein.HazelScheduledPhysical19 Berstein.HazelCutSafety19
open Berstein.HazelPhysicalCut19 Berstein.HazelMarkedWords35 Berstein.HazelRootSafety19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def HandBound {flags : Flags} (P : ScheduledPath flags) : Prop :=
  ∀ n, (P.move n).left.length≤8 ∧ (P.move n).right.length≤8

def EveryCut {flags : Flags} (P : ScheduledPath flags) : Prop :=
  ∀ n m side i, i<42 → StateRel i (source (P.row n) side) →
    CutSafe i ((movePair (P.move n) (P.bin n)).added side)
      (finiteTail P (n+1) m (newSide side (movePair (P.move n) (P.bin n)).swap))

theorem scheduled_physical_step {flags : Flags} (P : ScheduledPath flags)
    {n : Nat} {side : Bool} {i : Nat} (hi : i<42)
    (hrel : StateRel i (source (P.row n) side)) :
    ∃ j, walk i ((movePair (P.move n) (P.bin n)).added side)=some j ∧
      StateRel j (source (P.row (n+1)) (newSide side (movePair (P.move n) (P.bin n)).swap)) := by
  cases side
  · obtain ⟨j,hw,hr⟩ := physical_step hi
      (show StateRel i (P.row n).i from hrel) (P.leftLegal n)
    refine ⟨j,hw,?_⟩
    by_cases hk : P.bin n<0
    · simpa [source,newSide,movePair,P.childLeft n,hk,show ¬0≤P.bin n by omega] using hr
    · simpa [source,newSide,movePair,P.childRight n,hk,show 0≤P.bin n by omega] using hr
  · obtain ⟨j,hw,hr⟩ := physical_step hi
      (show StateRel i (P.row n).j from hrel) (P.rightLegal n)
    refine ⟨j,hw,?_⟩
    by_cases hk : P.bin n<0
    · simpa [source,newSide,movePair,P.childRight n,hk,show ¬0≤P.bin n by omega] using hr
    · simpa [source,newSide,movePair,P.childLeft n,hk,show 0≤P.bin n by omega] using hr

theorem finite_physical_avoid {flags : Flags} (P : ScheduledPath flags)
    (hb : HandBound P) (hc : EveryCut P)
    (n m : Nat) (side : Bool) {i : Nat} (hi : i<42)
    (hrel : StateRel i (source (P.row n) side)) :
    (∃ j, walk i (finiteTail P n m side)=some j) ∧ AvoidMarked i (finiteTail P n m side) := by
  induction m generalizing n side i with
  | zero =>
    refine ⟨⟨i,rfl⟩,?_⟩
    intro a b c j heq hm hw
    have hlen := congrArg List.length heq
    simp [finiteTail] at hlen
    have H := mark_length hm
    omega
  | succ m ih =>
    obtain ⟨j,hw,hj⟩ := scheduled_physical_step P hi hrel
    have hj42 := walk_valid_state hi hw
    obtain ⟨⟨l,hl⟩,ht⟩ := ih (n+1)
      (newSide side (movePair (P.move n) (P.bin n)).swap) hj42 hj
    have hlen : ((movePair (P.move n) (P.bin n)).added side).length≤8 := by
      cases side
      · exact (hb n).1
      · exact (hb n).2
    refine ⟨⟨l,?_⟩,?_⟩
    · simpa [finiteTail,beforeTail,walk_append,hw] using hl
    · exact append_avoid_marked hw hlen (hc n m side i hi hrel) ht

theorem futureSide_complement {flags : Flags} (P : ScheduledPath flags) (n m : Nat) (side : Bool) :
    futureSide P n m (!side) = !(futureSide P n m side) := by
  induction m generalizing n side with
  | zero => rfl
  | succ m ih =>
    simp only [futureSide]
    have H : newSide (!side) (movePair (P.move n) (P.bin n)).swap =
        !newSide side (movePair (P.move n) (P.bin n)).swap := by
      cases side <;> cases h : (movePair (P.move n) (P.bin n)).swap <;> rfl
    rw [H,ih]

theorem futureSide_surjective {flags : Flags} (P : ScheduledPath flags) (n m : Nat) (side : Bool) :
    ∃ a, futureSide P n m a=side := by
  by_cases h : futureSide P n m false=side
  · exact ⟨false,h⟩
  · refine ⟨true,?_⟩
    have H := futureSide_complement P n m false
    change futureSide P n m true = !(futureSide P n m false) at H
    rw [H]
    cases hf : futureSide P n m false <;> cases side <;> simp_all

/-- Fixed initial roots plus every checked local cut imply avoidance
of all seventeen literal bans in the *actual* canonical pair words,
not only in an abstract chosen physical suffix. -/
theorem actual_words_no_bans {flags : Flags} {P : ScheduledPath flags}
    {w : Nat → PairWords} (ha : SameAppend P w)
    (hb : HandBound P) (hc : EveryCut P)
    (hroot : ∀ side, rootPrefixCheck (sideWord (w 0) side)=true ∧
      (sideWord (w 0) side).length≤8 ∧
      ∃ i j, i<42 ∧ walk i (sideWord (w 0) side)=some j ∧
        StateRel j (source (P.row 0) side)) :
    ∀ m b, b∈Berstein.HazelGuard35.bans → ¬b <:+: (w m).left ∧ ¬b <:+: (w m).right := by
  intro m b hban
  have H (side : Bool) : ¬b <:+: sideWord (w m) side := by
    obtain ⟨a,hea⟩ := futureSide_surjective P 0 m side
    obtain ⟨hr,hlen,i,j,hi,hw,hrel⟩ := hroot a
    have hj := walk_valid_state hi hw
    obtain ⟨⟨l,hl⟩,ht⟩ := finite_physical_avoid P hb hc 0 m a hj hrel
    have hwhole : walk i (sideWord (w 0) a++finiteTail P 0 m a)=some l := by
      simp [walk_append,hw,hl]
    have hmarked := append_avoid_marked hw hlen (root_cut_safe hr hi hw) ht
    have hno := no_ban_of_marked hi hwhole hmarked hban
    have hun := unroll_append ha 0 m a
    rw [Nat.zero_add,hea] at hun
    rwa [hun]
  exact ⟨H false,H true⟩

#print axioms scheduled_physical_step
#print axioms finite_physical_avoid
#print axioms futureSide_surjective
#print axioms actual_words_no_bans
end Berstein.HazelScheduleAvoid19
