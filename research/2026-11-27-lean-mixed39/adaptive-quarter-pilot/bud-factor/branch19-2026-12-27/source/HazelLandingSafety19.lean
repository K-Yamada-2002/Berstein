import HazelCutSafety19
import HazelRootSafety19

/-! The semantic obligation at a chosen arriving atom. A zero-deletion
flag is deliberately retained as an empty duty, which cannot be
satisfied. A protected landing needs every fired flag protected, not
just a selected flag. -/
namespace Berstein.HazelLandingSafety19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelCutSafety19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def firedFlags (flags : Flags) (row : RowData) (d : TraceDonor) (k : Int) (z : Nat) : List Flag :=
  ((flags[childId row d k]?.getD []).filter fun f => decide (f.z=z) && fires row d k f)

def landingDuties (flags : Flags) (row : RowData) (d : TraceDonor) (k : Int) (z : Nat) : List Duty :=
  (firedFlags flags row d k z).map fun f => ⟨f.side,f.word.drop f.s⟩

theorem fired_duty_mem {flags : Flags} {row : RowData} {d : TraceDonor}
    {k : Int} {z : Nat} {f : Flag}
    (hf : f∈(flags[childId row d k]?.getD [])) (hz : f.z=z)
    (hfire : fires row d k f=true) :
    (⟨f.side,f.word.drop f.s⟩ : Duty) ∈ landingDuties flags row d k z := by
  apply List.mem_map.mpr
  exact ⟨f,List.mem_filter.mpr ⟨hf,by simp [hz,hfire]⟩,rfl⟩

theorem protected_flag_avoided {flags : Flags} {row : RowData} {d : TraceDonor}
    {k : Int} {z : Nat} {f : Flag} {tail : Bool → List Nat}
    (h : Avoids tail (landingDuties flags row d k z))
    (hf : f∈(flags[childId row d k]?.getD [])) (hz : f.z=z)
    (hfire : fires row d k f=true) :
    ¬ f.word.drop f.s <+: tail f.side :=
  h _ (fired_duty_mem hf hz hfire)

theorem deletion_cannot_be_protected {flags : Flags} {row : RowData} {d : TraceDonor}
    {k : Int} {z : Nat} {f : Flag} {tail : Bool → List Nat}
    (h : Avoids tail (landingDuties flags row d k z))
    (hf : f∈(flags[childId row d k]?.getD [])) (hz : f.z=z)
    (hs : f.s=0) (hw : f.word=[]) : False := by
  have H := protected_flag_avoided h hf hz (zero_fires hs)
  rw [hw,List.drop_nil] at H
  exact H List.nil_prefix

/-- Normal replacement: no flag fires on any adopted atom of the
selected donation, hence the full landing duty list is empty. -/
theorem no_flag_landing_safe {flags : Flags} {row : RowData} {d : TraceDonor}
    {k : Int} {z : Nat} (h : noFlagBand flags row d=true)
    (hklo : d.first≤k) (hkhi : k≤d.last)
    (hz : bandLo row d k≤z ∧ z<bandHi row d k) (tail : Bool → List Nat) :
    Avoids tail (landingDuties flags row d k z) := by
  intro p hp hprefix
  unfold landingDuties firedFlags at hp
  obtain ⟨f,hf,_⟩ := List.mem_map.mp hp
  obtain ⟨hm,hfire⟩ := List.mem_filter.mp hf
  have H := Bool.and_eq_true_iff.mp hfire
  have E : f.z=z := of_decide_eq_true H.1
  let j := (k-d.first).toNat
  have hj : j<(d.last-d.first+1).toNat := by dsimp [j]; omega
  have he : d.first+(j:Int)=k := by dsimp [j]; omega
  have hN := no_flag_sound h hj (f:=f)
    (by simpa [he] using hm) (by simpa [he,E] using hz)
  rw [he,H.2] at hN
  contradiction

/-- A repaired landing is safe if its actual future has the checked
rank-constrained chain and satisfies the non-discharged obligations.
This composes the rank discharge theorem with the exact set of all
fired flags. The local geometry verifier must still supply those
remaining obligations, on the actual clipped arrival region. -/
theorem protected_from_pruned {flags : Flags} {row : RowData} {d : TraceDonor}
    {k : Int} {z rank : Nat} {tail : Bool → List Nat} {rows : Array (List (Nat × Nat))}
    (hc : ∀ side, ChunkChain (source (canonicalRow rows (childId row d k)) side) rank (tail side))
    (h : Avoids tail (prune (canonicalRow rows (childId row d k)) rank (landingDuties flags row d k z))) :
    Avoids tail (landingDuties flags row d k z) :=
  prune_sound_chunk_chain hc h

/-- The first marked occurrence starting strictly within a hand is
blocked whenever the complete census contains its landing flag and
all fired duties are satisfied by the chosen physical future. -/
theorem internal_mark_blocked {flags : Flags} {row : RowData} {d : TraceDonor}
    {k : Int} {z : Nat} {f : Flag} {tail : Bool → List Nat} {start : Nat}
    (h : Avoids tail (landingDuties flags row d k z))
    (hf : f∈(flags[childId row d k]?.getD [])) (hz : f.z=z)
    (hstart : 0<start)
    (hpos : start < (added d (xor f.side (decide (0≤k)))).length)
    (hs : f.s=(added d (xor f.side (decide (0≤k)))).length-start)
    (hword : (added d (xor f.side (decide (0≤k)))).drop start = f.word.take f.s)
    (hwalk : walk (source row (xor f.side (decide (0≤k))))
      ((added d (xor f.side (decide (0≤k)))).take start)=some f.origin) :
    ¬ f.word.drop f.s <+: tail f.side :=
  protected_flag_avoided h hf hz (internal_fires hstart hpos hs hword hwalk)

#print axioms fired_duty_mem
#print axioms protected_flag_avoided
#print axioms deletion_cannot_be_protected
#print axioms no_flag_landing_safe
#print axioms protected_from_pruned
#print axioms internal_mark_blocked
end Berstein.HazelLandingSafety19
