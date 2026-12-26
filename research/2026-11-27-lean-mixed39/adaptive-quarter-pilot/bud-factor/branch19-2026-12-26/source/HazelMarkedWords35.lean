import HazelGuard35
import HazelBranchMarks

/-! The six literal words follow from the four marked path exclusions,
without a 687-state product automaton. Only the forward implication is
needed for the height guard. Synchronizing suffixes are checked in the
actual 42-state chart, including the eight restricted states. -/
namespace Berstein.HazelMarkedWords35
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def extra : List (List Nat) := Berstein.HazelGuard35.bans.drop Berstein.HazelChart.bans.length


def synchronizers : List (List Nat × Nat) :=
  [([3,2],17),([2,3,1],32),([3,3,1],32)]

def syncCheck : Bool :=
  (List.range 42).all fun i =>
    synchronizers.all fun (w,j) => walk i w == none || walk i w == some j

theorem sync_checked : syncCheck = true := by decide +kernel

theorem sync_sound {i j k : Nat} {w : List Nat} (hi : i < 42)
    (hw : (w,j) ∈ synchronizers) (h : walk i w = some k) :
    k = j := by
  have H := List.all_eq_true.mp
    (List.all_eq_true.mp sync_checked i (List.mem_range.mpr hi)) (w,j) hw
  simp [h] at H
  exact H

/-- Every extra word consists of a synchronizer followed by a marked word.
This statement is checked on the literal six words, not inferred from
their names or the Python automaton. -/
def decompositions : List (List Nat × Nat × List Nat) :=
  [([3,2],17,[1,1,2,1,3,1,1,2,3,1,3]),
   ([3,2],17,[1,1,3,1,2,1,1,2,3,1,3]),
   ([2,3,1],32,[3,2,1,1,3,1,2,1,1,2,3]),
   ([3,3,1],32,[3,2,1,1,3,1,2,1,1,2,3]),
   ([2,3,1],32,[3,2,1,1,2,1,3,1,1,2,3,1]),
   ([3,3,1],32,[3,2,1,1,2,1,3,1,1,2,3,1])]

theorem extra_eq : extra = decompositions.map (fun (s,_,w) => s++w) := by decide +kernel
theorem all_decompositions_checked : decompositions.all
    (fun (s,i,w) => decide ((s,i) ∈ synchronizers ∧ (i,w) ∈ marks)) = true := by decide +kernel

/-- Meaning of marked-path avoidance on a physical finite arm.
The initial chart state is fixed; the position is identified by the
entire preceding word. The state restriction on a zero-digit move
cannot change that physical state. -/
def AvoidMarked (i : Nat) (w : List Nat) : Prop :=
  ∀ a b c j, w=a++b++c → (j,b) ∈ marks → walk i a ≠ some j

theorem no_extra_of_marked {i k : Nat} {w b : List Nat} (hi : i<42)
    (hw : walk i w=some k) (hm : AvoidMarked i w) (hb : b ∈ extra) :
    ¬ b <:+: w := by
  intro hf
  obtain ⟨u,v,rfl⟩ := hf
  rw [extra_eq] at hb
  obtain ⟨⟨s,j,z⟩,hd,he⟩ := List.mem_map.mp hb
  dsimp at he
  subst b
  have hmemb := of_decide_eq_true (List.all_eq_true.mp all_decompositions_checked (s,j,z) hd)
  have hwalk := hw
  rw [show u++(s++z)++v = u++(s++(z++v)) by simp [List.append_assoc],walk_append] at hwalk
  cases hU : walk i u with
  | none => simp [hU] at hwalk
  | some a =>
    have hA := walk_valid_state hi hU
    simp only [hU,Option.bind_some,walk_append] at hwalk
    cases hS : walk a s with
    | none => simp [hS] at hwalk
    | some t =>
      have ht := sync_sound hA hmemb.1 hS
      subst t
      have hprefix : walk i (u++s)=some j := by simp [walk_append,hU,hS]
      exact hm (u++s) z v j (by simp [List.append_assoc]) hmemb.2 hprefix

theorem no_ban_of_marked {i k : Nat} {w b : List Nat} (hi : i<42)
    (hw : walk i w=some k) (hm : AvoidMarked i w) (hb : b ∈ Berstein.HazelGuard35.bans) :
    ¬ b <:+: w := by
  have H : Berstein.HazelGuard35.bans = Berstein.HazelChart.bans ++ extra := by decide +kernel
  rw [H,List.mem_append] at hb
  rcases hb with hb|hb
  · exact legal_no_ban_subword hi (show legal i w k=true by simp [legal,hw]) hb
  · exact no_extra_of_marked hi hw hm hb

/-- The finite witness suffices for the entire limiting infinite arm.
The certificate-producing ranked/local process must still establish
AvoidMarked at every stage; this theorem does not infer it from a
rank number or from numerical replay receipts. -/
theorem grown_stream_no_ban (g : GrowingWord)
    (h : ∀ n, ∃ i k, i<42 ∧ walk i (g.words n)=some k ∧ AvoidMarked i (g.words n)) :
    ∀ k b, b∈Berstein.HazelGuard35.bans →
      ((List.range b.length).map (fun j => (g.stream (k+j)).val)) ≠ b := by
  intro k b hb he
  obtain ⟨n,hn⟩ := g.long_stage (k+b.length)
  have H : ((g.words n).drop k).take b.length = b := by
    rw [← he]
    apply List.ext_getElem
    · simp; omega
    · intro j h1 h2
      simp only [List.getElem_take,List.getElem_drop,List.getElem_map,List.getElem_range]
      exact (g.stream_prefix n (k+j) (by simp at h1; omega)).symm
  have hInf : ((g.words n).drop k).take b.length <:+: g.words n := by
    exact ⟨(g.words n).take k,((g.words n).drop k).drop b.length,by
      rw [List.append_assoc,List.take_append_drop,List.take_append_drop]⟩
  rw [H] at hInf
  obtain ⟨i,z,hi,hw,hm⟩ := h n
  exact no_ban_of_marked hi hw hm hb hInf

#print axioms sync_checked
#print axioms no_extra_of_marked
#print axioms grown_stream_no_ban
end Berstein.HazelMarkedWords35
