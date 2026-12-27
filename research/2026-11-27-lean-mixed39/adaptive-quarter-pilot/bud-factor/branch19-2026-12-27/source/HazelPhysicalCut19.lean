import HazelCutSafety19

/-! Distinguish the physical ordinary-state path from the numerical
terminal restriction. A zero-digit restriction does not consume a
digit or create a fictitious physical mark start. For nonempty
prefixes of an actual legal hand, both state readings coincide. -/
namespace Berstein.HazelPhysicalCut19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelMarkedWords35
open Berstein.HazelFlagCensus19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def StateRel (physical actual : Nat) : Prop :=
  physical=actual ∨ sides[physical]!.restrictTo=some actual

theorem related_valid {i j : Nat} (hi : i<42) (h : StateRel i j) : j<42 := by
  rcases h with rfl|h
  · exact hi
  · exact (restriction_subset hi h).1

theorem physical_step {i j k : Nat} {w : List Nat}
    (hi : i<42) (hr : StateRel i j) (hw : legal j w k=true) :
    ∃ l, walk i w=some l ∧ StateRel l k := by
  unfold legal at hw
  cases hJ : walk j w with
  | none => simp [hJ] at hw
  | some q =>
    have hQr : k=q ∨ sides[q]!.restrictTo=some k := by simpa [hJ,Bool.or_eq_true,beq_iff_eq] using hw
    have hQ : StateRel q k := hQr.imp Eq.symm id
    rcases hr with rfl|hr
    · exact ⟨q,hJ,hQ⟩
    · by_cases h0 : w=[]
      · subst w
        have he : j=q := Option.some.inj hJ
        subst q
        refine ⟨i,rfl,?_⟩
        rcases hQ with rfl|hQ
        · exact Or.inr hr
        · have H := (restriction_subset hi hr).2.1
          rw [H] at hQ
          contradiction
      · exact ⟨q,restriction_walk hi hr h0 hJ,hQ⟩

/-- A strictly interior physical start is read from a nonempty prefix.
The state tested by the numerical incoming signature is therefore the
same state, even if the source was restricted. -/
theorem physical_prefix_origin {i j k origin : Nat} {a w : List Nat}
    (hi : i<42) (hr : StateRel i j) (hw : legal j w k=true)
    (ha : a <+: w) (hn : a≠[]) (hp : walk i a=some origin) :
    walk j a=some origin := by
  rcases hr with rfl|hr
  · exact hp
  · obtain ⟨v,hv⟩ := ha
    unfold legal at hw
    rw [← hv,walk_append] at hw
    cases hA : walk j a with
    | none => simp [hA] at hw
    | some q =>
      have H := restriction_walk hi hr hn hA
      have E := Option.some.inj (hp.symm.trans H)
      subst q
      exact rfl

def markActiveCheck : Bool :=
  marks.all fun (i,w) => i<42 && (scan i w).2.isSome

theorem marks_active_checked : markActiveCheck=true := by decide +kernel

theorem mark_active {i : Nat} {w : List Nat} (hm : (i,w)∈marks) :
    i<42 ∧ ∃ j, ActiveWord i w j := by
  have H := List.all_eq_true.mp marks_active_checked (i,w) hm
  obtain ⟨hi,hA⟩ := Bool.and_eq_true_iff.mp H
  refine ⟨of_decide_eq_true hi,?_⟩
  cases hs : scan i w with
  | mk n t =>
    cases t with
    | none => simp [hs] at hA
    | some j =>
      have E := (scan_some_count hs).1
      exact ⟨j,active_of_scan (by simpa [E] using hs)⟩

/-- Every first cut of the actual marked occurrence, including the
zero-prefix cut, lies in the complete cut-candidate list once the
checked six-digit bound has been established. The first remaining
digit must be allowed at the actual restricted landing. -/
theorem mark_cut_in_census {i t s d : Nat} {w : List Nat}
    (hm : (i,w)∈marks) (hs : s≤6)
    (hd : (w.drop s).head?=some d)
    {q : Nat} (hq : walk i (w.take s)=some q)
    (hr : StateRel q t) (he : ∃ k, edge t d=some k) :
    ∃ last, (⟨i,w,s,t,last⟩ : CutCandidate)∈cutCandidates ∧
      ActiveWord t (w.drop s) last := by
  obtain ⟨hi,last,hA⟩ := mark_active hm
  have hwalk := hA.walked
  have E : w.take s++w.drop s=w := List.take_append_drop s w
  rw [← E] at hA
  obtain ⟨m,ha,hb⟩ := hA.split
  have H := Option.some.inj (ha.walked.symm.trans hq)
  subst m
  have hq42 := walk_valid_state hi hq
  have hrel : t∈q::sides[q]!.restrictTo.toList := by
    rcases hr with rfl|hr
    · simp
    · simp [hr]
  obtain ⟨u,hu⟩ : ∃ u, w.drop s=d::u := by
    cases h : w.drop s with
    | nil => simp [h] at hd
    | cons a u =>
      have h' : a=d := by simpa [h] using hd
      subst a
      exact ⟨u,rfl⟩
  have htail : ActiveWord t (d::u) last := by
    rw [hu] at hb
    rcases hr with rfl|hr
    · exact hb
    · exact hb.transfer hq42 hr he
  have hfirst : active t d=true := by cases htail; assumption
  refine ⟨last,cut_candidate_complete hm hs hq hwalk hd hrel hfirst,?_⟩
  rwa [hu]

#print axioms related_valid
#print axioms physical_step
#print axioms physical_prefix_origin
#print axioms marks_active_checked
#print axioms mark_active
#print axioms mark_cut_in_census
end Berstein.HazelPhysicalCut19
