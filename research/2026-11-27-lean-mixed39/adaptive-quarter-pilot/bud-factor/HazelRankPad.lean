import HazelRankGuard34
import HazelPadPilot
import HazelComplete

/-! New simpler splice: the directional extended language (ordinary
Hazel bans plus 2313^5) admits a one-digit pad followed by 70 threes
from every legal proper-prefix suffix state. Thus we need not choose
special period-breaking cut locations at all. The long separator
lets every unmarked radius-34 window see at most one copied arm. -/
namespace Berstein.HazelRankPad
open Berstein.GuardCases Berstein.Pad20 Berstein.HazelPeriodPilot
open Berstein.HazelRankGuard34
open HallRay.ContinuedFraction Berstein.GuardTree
set_option maxRecDepth 50000
set_option maxHeartbeats 0

def profile : Profile := ⟨[],[],Berstein.HazelPad.profile.bans ++ [cycleWord 0 20],cap⟩

def sep3 : List Nat := List.replicate 70 3
def context (w : List Nat) : List Nat :=
  ((suffixStates profile).filter (fun a => a.isSuffixOf w)).foldl
    (fun a b => if a.length < b.length then b else a) []
def padContext (c : List Nat) : Nat :=
  ([1,2,3].find? (fun d => !(hasBan profile (c ++ d::sep3)))).getD 1
def pad (w : List Nat) : Nat := padContext (context w)

theorem checked_states : (suffixStates profile).length = 55 := by decide +kernel

theorem checked_pads : (suffixStates profile).all
    (fun c => !(hasBan profile (c ++ padContext c::sep3))) = true := by decide +kernel

theorem checked_pad_range (c : List Nat) : 1 ≤ padContext c ∧ padContext c ≤ 3 := by
  unfold padContext
  generalize h : List.find? (fun d => !hasBan profile (c ++ d :: sep3)) [1,2,3] = t
  cases t with
  | none => decide
  | some d =>
    have hd := List.mem_of_find?_eq_some h
    simp at hd
    rcases hd with rfl|rfl|rfl <;> decide

theorem context_longest (w : List Nat) :
    context w ∈ suffixStates profile ∧ context w <:+ w ∧
    ∀ a ∈ suffixStates profile, a <:+ w → a <:+ context w := by
  let cs := (suffixStates profile).filter (fun a => a.isSuffixOf w)
  have empty : [] ∈ suffixStates profile := by decide +kernel
  have h0 : [] ∈ cs := by simp [cs,empty]
  obtain ⟨hm,_,hmax⟩ := Berstein.HazelPad.fold_max cs []
  have hmem : context w ∈ cs := by
    change _ ∈ cs
    rcases hm with hm|hm
    · change context w = [] at hm
      rw [hm]; exact h0
    · exact hm
  have hcs := List.mem_filter.mp hmem
  have hs := List.isSuffixOf_iff_suffix.mp hcs.2
  refine ⟨hcs.1,hs,?_⟩
  intro a ha haw
  exact List.suffix_of_suffix_length_le haw hs (hmax a (List.mem_filter.mpr ⟨ha,List.isSuffixOf_iff_suffix.mpr haw⟩))

theorem ne : ∀ z ∈ profile.bans, z ≠ [] := by
  intro z hz
  simp only [profile,List.mem_append,List.mem_singleton] at hz
  rcases hz with hz|rfl
  · exact Berstein.HazelPad.ne z hz
  · decide +kernel

theorem one_side (w : List Nat) (hw : Avoids profile w) :
    Avoids profile (w ++ (pad w :: sep3)) := by
  let c := context w
  obtain ⟨hc,_,hmax⟩ := context_longest w
  have hc' : Avoids profile (c ++ padContext c::sep3) := by
    apply (noBan_iff _ _).1
    have h := List.all_eq_true.mp checked_pads c hc
    simpa using h
  have hw' := (avoids_iff_infix profile w ne).1 hw
  have hC := (avoids_iff_infix profile _ ne).1 hc'
  apply (avoids_iff_infix profile _ ne).2
  intro z hz hf
  rcases List.infix_append_iff_ne_nil.mp hf with hf|hf|⟨a,b,_,hb,he,ha,hr⟩
  · exact hw' z hz hf
  · exact hC z hz (List.infix_append_of_infix_right hf)
  · have hmem := suffixState_of_split profile w a b (he ▸ hz) hb ha hw' ne
    exact hC z hz (List.infix_append_iff.mpr (Or.inr (Or.inr ⟨a,b,he,hmax a hmem ha,hr⟩)))


theorem stream_extended (u : Nat → PartialQuotient)
    (hbase : ∀ k b, b ∈ Berstein.HazelChart.bans →
      ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b)
    (hperiod : ∀ k, (List.range 20).map (fun j => (u (k+j)).val) ≠ cycleWord 0 20)
    (n : Nat) : Avoids profile ((pref u n).map Subtype.val) := by
  have H := Berstein.HazelComplete.stream_avoids_for rightProfile (by decide +kernel) u hbase n
  intro i hi b hb he
  simp only [profile,List.mem_append,List.mem_singleton] at hb
  rcases hb with hb|rfl
  · exact H i hi b hb he
  · have hlen := congrArg List.length he
    simp [pref,cycleWord_length] at hlen
    have hn : 20≤n-i := by omega
    apply hperiod i
    rw [← he]
    apply List.ext_getElem
    · simp [pref,cycleWord_length,min_eq_left hn]
    · intro j hj hk
      simp only [List.getElem_map,List.getElem_range,List.getElem_take,List.getElem_drop,pref]

#print axioms checked_pads
#print axioms one_side
#print axioms stream_extended
end Berstein.HazelRankPad
