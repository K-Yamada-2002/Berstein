import HazelScheduledPhysical19

/-! The scheduled finite suffixes form the actual growing physical
suffix at every cut. The duty theorem therefore forbids the entire
word in the infinite continued-fraction stream, not only at
a bounded computational horizon. -/
namespace Berstein.HazelScheduledStream19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry Berstein.HazelDuties35
open Berstein.HazelProtectOne19 Berstein.HazelProtectRecursive19
open Berstein.HazelScheduledDuties19 Berstein.HazelScheduledPhysical19
open Berstein.HazelLandingSafety19 Filter
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem tail_prefix_next {flags : Flags} (P : ScheduledPath flags)
    (n m : Nat) (side : Bool) :
    finiteTail P n m side <+: finiteTail P n (m+1) side := by
  induction m generalizing n side with
  | zero => exact List.nil_prefix
  | succ m ih =>
    simp only [finiteTail,beforeTail]
    exact (List.prefix_append_right_inj _).mpr (ih _ _)

theorem tail_good {flags : Flags} {P : ScheduledPath flags}
    {w : Nat → PairWords} (h : SameAppend P w)
    (hg : ∀ n, goodDigits (w n).left ∧ goodDigits (w n).right)
    (n m : Nat) (side : Bool) : goodDigits (finiteTail P n m side) := by
  intro d hd
  have H : d∈sideWord (w (n+m)) (futureSide P n m side) := by
    rw [unroll_append h n m side]
    exact List.mem_append_right _ hd
  cases hs : futureSide P n m side
  · exact (hg (n+m)).1 d (by simpa [sideWord,hs] using H)
  · exact (hg (n+m)).2 d (by simpa [sideWord,hs] using H)

theorem tail_growth {flags : Flags} {P : ScheduledPath flags}
    {w : Nat → PairWords} (h : SameAppend P w)
    (hl : Tendsto (fun n => (w n).left.length) atTop atTop)
    (hr : Tendsto (fun n => (w n).right.length) atTop atTop)
    (n : Nat) (side : Bool) :
    Tendsto (fun m => (finiteTail P n m side).length) atTop atTop := by
  apply tendsto_atTop.2
  intro k
  obtain ⟨L,hL⟩ := eventually_atTop.1 (tendsto_atTop.1 hl (k+(sideWord (w n) side).length))
  obtain ⟨R,hR⟩ := eventually_atTop.1 (tendsto_atTop.1 hr (k+(sideWord (w n) side).length))
  refine eventually_atTop.2 ⟨max L R,?_⟩
  intro m hm
  have H : k+(sideWord (w n) side).length ≤ (sideWord (w (n+m)) (futureSide P n m side)).length := by
    cases hs : futureSide P n m side
    · simpa [sideWord,hs] using hL (n+m) (by omega)
    · simpa [sideWord,hs] using hR (n+m) (by omega)
  rw [unroll_append h n m side,List.length_append] at H
  omega

def growingAt {flags : Flags} {P : ScheduledPath flags}
    {w : Nat → PairWords} (h : SameAppend P w)
    (hg : ∀ n, goodDigits (w n).left ∧ goodDigits (w n).right)
    (hl : Tendsto (fun n => (w n).left.length) atTop atTop)
    (hr : Tendsto (fun n => (w n).right.length) atTop atTop)
    (n : Nat) (side : Bool) : GrowingWord :=
  ⟨fun m => finiteTail P n m side,fun m => tail_good h hg n m side,
    fun m => tail_prefix_next P n m side,tail_growth h hl hr n side⟩

theorem stream_duty_avoided {flags : Flags} {P : ScheduledPath flags}
    {w : Nat → PairWords} (h : SameAppend P w)
    (hg : ∀ n, goodDigits (w n).left ∧ goodDigits (w n).right)
    (hl : Tendsto (fun n => (w n).left.length) atTop atTop)
    (hr : Tendsto (fun n => (w n).right.length) atTop atTop)
    (n : Nat) {d : Duty} (hd : d∈P.duty n) :
    (List.range d.word.length).map (fun j => ((growingAt h hg hl hr n d.side).stream j).val) ≠ d.word := by
  let g := growingAt h hg hl hr n d.side
  intro he
  change (List.range d.word.length).map (fun j => (g.stream j).val)=d.word at he
  obtain ⟨m,hm⟩ := g.long_stage d.word.length
  have H : (g.words m).take d.word.length = d.word := by
    rw [← he]
    apply List.ext_getElem
    · simp; omega
    · intro j h1 h2
      simp only [List.getElem_take,List.getElem_map,List.getElem_range]
      exact (g.stream_prefix m j (by simp at h1; omega)).symm
  have hpre : (g.words m).take d.word.length <+: g.words m :=
    ⟨(g.words m).drop d.word.length, by rw [List.take_append_drop]⟩
  rw [H] at hpre
  exact finite_duties_safe P n m d hd hpre

theorem stream_landing_avoided {flags : Flags} {P : ScheduledPath flags}
    {w : Nat → PairWords} (h : SameAppend P w)
    (hg : ∀ n, goodDigits (w n).left ∧ goodDigits (w n).right)
    (hl : Tendsto (fun n => (w n).left.length) atTop atTop)
    (hr : Tendsto (fun n => (w n).right.length) atTop atTop)
    (n : Nat) {d : Duty}
    (hd : d∈landingDuties flags (P.row n) (P.move n) (P.bin n) (P.atom (n+1))) :
    (List.range d.word.length).map (fun j => ((growingAt h hg hl hr (n+1) d.side).stream j).val) ≠ d.word :=
  stream_duty_avoided h hg hl hr (n+1) (P.landings n d hd)

#print axioms tail_prefix_next
#print axioms tail_growth
#print axioms growingAt
#print axioms stream_duty_avoided
#print axioms stream_landing_avoided
end Berstein.HazelScheduledStream19
