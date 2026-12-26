import HazelActiveRun19
import HazelMarkedWords35
import HazelProtectRecursive19

namespace Berstein.HazelRootSafety19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelMarkedWords35
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def rootPrefixCheck (root : List Nat) : Bool :=
  (List.range 42).all fun i =>
    if (walk i root).isSome then
      (List.range root.length).all fun k =>
        match walk i (root.take k) with
        | none => false
        | some j => marks.all (fun (origin,word) =>
           !(decide (j=origin) && (root.drop k).isPrefixOf word))
    else true

theorem left_root_checked : rootPrefixCheck [1,1,1,1,1,1]=true := by decide +kernel
theorem right_root_checked : rootPrefixCheck [1,2,3,1]=true := by decide +kernel

/-- A marked-word occurrence cannot begin inside either supplied
root and continue across its end. In particular the right root's
synchronizing suffix 231 leads to a start at the boundary, not to an
untracked earlier start. -/
theorem root_prefix_sound {root : List Nat} (hc : rootPrefixCheck root=true)
    {i j k origin : Nat} {word : List Nat} (hi : i<42)
    (hw : walk i root=some j) (hk : k<root.length)
    (hm : (origin,word)∈marks) (hp : walk i (root.take k)=some origin) :
    ¬root.drop k <+: word := by
  have H := List.all_eq_true.mp hc i (List.mem_range.mpr hi)
  simp only [hw,Option.isSome_some,if_true] at H
  have D := List.all_eq_true.mp H k (List.mem_range.mpr hk)
  rw [hp] at D
  have E := List.all_eq_true.mp D (origin,word) hm
  intro h
  have h' := List.isPrefixOf_iff_prefix.mpr h
  simp [h'] at E

end Berstein.HazelRootSafety19

namespace Berstein.HazelProtectRecursive19
open Berstein.HazelBranch19 Berstein.HazelDuties35
open Berstein.HazelProtectOne19 Berstein.AdaptiveHazelTraceCheck

/-- The active-run premise for a rank discharge is guaranteed for
every actual finite tail formed from rank-constrained chunks.
For an infinite growing sequence, any putative forbidden word is
contained in some such finite tail. -/
theorem prune_sound_chunk_chain {row : RowData} {rank : Nat} {ps : List Duty} {tail : Bool → List Nat}
    (hchain : ∀ side, ChunkChain (source row side) rank (tail side))
    (h : Avoids tail (prune row rank ps)) : Avoids tail ps := by
  apply prune_sound _ h
  intro p hp hc hprefix
  unfold activeComplete at hc
  cases hs : scan (source row p.side) p.word with
  | mk n t =>
    cases t with
    | none => simp [hs] at hc
    | some j =>
      have H := (scan_some_count hs).1
      have hA : ActiveWord (source row p.side) p.word j := by
        apply active_of_scan
        simpa [H] using hs
      exact (hchain p.side).active_prefix_lt p.word j hprefix hA

#print axioms prune_sound_chunk_chain
end Berstein.HazelProtectRecursive19
