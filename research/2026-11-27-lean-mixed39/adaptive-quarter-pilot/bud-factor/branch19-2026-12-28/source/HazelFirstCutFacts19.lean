import HazelScheduleAvoid19
import HazelScheduledCut19

/-! Explicit sufficient facts for each physical first cut. This is a
more useful remaining interface than an assumed globally safe path:
a boundary occurrence either has an actual carried duty or is
impossible by its active-rank bound; an interior occurrence yields
the actual required fired flag and its remainder on the successor.
Prove the corresponding facts from the real width/height census. -/
namespace Berstein.HazelFirstCutFacts19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelScheduledDuties19
open Berstein.HazelPairChunkChain19 Berstein.HazelScheduleAvoid19
open Berstein.HazelCutSafety19 Berstein.HazelPhysicalCut19
open Berstein.HazelLandingSafety19 Berstein.HazelMarkedWords35 Berstein.HazelFlagCensus19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def firstCutFacts {flags : Flags} (P : ScheduledPath flags) : Prop :=
  ∀ n m side i a j mark, i<42 → StateRel i (source (P.row n) side) →
    let hand := (movePair (P.move n) (P.bin n)).added side
    let nextSide := newSide side (movePair (P.move n) (P.bin n)).swap
    a <+: hand → a.length<hand.length → (j,mark)∈marks → walk i a=some j →
    hand.drop a.length <+: mark →
    mark.drop (hand.drop a.length).length <+: finiteTail P (n+1) m nextSide →
      (a=[] ∧
        ((⟨side,mark⟩ : Duty)∈P.duty n ∨
          ∃ last, ActiveWord (source (P.row n) side) mark last ∧ P.rank n≤mark.length)) ∨
      ∃ f : Flag,
        f∈(flags[childId (P.row n) (P.move n) (P.bin n)]?.getD []) ∧
        f.z=P.atom (n+1) ∧ fires (P.row n) (P.move n) (P.bin n) f=true ∧
        f.side=nextSide ∧ f.word.drop f.s=mark.drop (hand.drop a.length).length

theorem every_cut_of_first_facts {flags : Flags} (P : ScheduledPath flags)
    (hf : firstCutFacts P) : EveryCut P := by
  intro n m side i hi hrel a j mark ha hlen hm hw hocc
  let hand := (movePair (P.move n) (P.bin n)).added side
  let nxt := newSide side (movePair (P.move n) (P.bin n)).swap
  rcases hf n m side i a j mark hi hrel ha hlen hm hw hocc.1 hocc.2 with h|h
  · obtain ⟨he,hd⟩ := h
    subst a
    have hpre : hand <+: mark := by simpa [hand] using hocc.1
    have H : hand++mark.drop hand.length=mark := List.prefix_iff_eq_append.mp hpre
    have htail : mark.drop hand.length <+: finiteTail P (n+1) m nxt := by
      simpa [hand,nxt] using hocc.2
    have hp : mark <+: finiteTail P n (m+1) side := by
      change mark <+: hand++finiteTail P (n+1) m nxt
      rw [← H]
      exact (List.prefix_append_right_inj hand).mpr htail
    rcases hd with hD|⟨last,hactive,hrank⟩
    · exact finite_duties_safe P n (m+1) _ hD hp
    · exact (Nat.not_lt_of_ge hrank)
        (pair_chain_active_bound (finite_chain P n (m+1)) hp hactive)
  · obtain ⟨f,hmem,hz,hfire,hside,hword⟩ := h
    have hsafe := protected_flag_avoided (finite_landing_safe P n m)
      hmem hz hfire
    rw [hside,hword] at hsafe
    exact hsafe hocc.2

#print axioms every_cut_of_first_facts
end Berstein.HazelFirstCutFacts19
