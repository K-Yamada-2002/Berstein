import HazelLandingSafety19

/-! Bridge pairwise ranked donations to the one-arm active-run bound.
Canonical swaps do not reset the physical arm or its obligation.
Every finite prefix of a corrected ranked pair path can be represented
by this chain once the actual chosen donor relation supplies the
legality, rank and landing constraints. -/
namespace Berstein.HazelPairChunkChain19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

inductive PairChunkChain : RowData → Nat → (Bool → List Nat) → Prop
  | stop {row r} :
      row.i<42 → row.j<42 → 0<r → PairChunkChain row r (fun _ => [])
  | next {row child r q d k tail} :
      row.i<42 → row.j<42 → 0<r →
      legal row.i d.left d.i=true → legal row.j d.right d.j=true →
      child.i=(if k<0 then d.i else d.j) →
      child.j=(if k<0 then d.j else d.i) →
      follow row d<r →
      (0<cost row d → q≤r-cost row d) →
      PairChunkChain child q tail →
      PairChunkChain row r (beforeTail (movePair d k) tail)

theorem pair_chain_arm {row : RowData} {r : Nat} {tail : Bool → List Nat}
    (h : PairChunkChain row r tail) :
    ∀ side, ChunkChain (source row side) r (tail side) := by
  induction h with
  | stop hi hj hr =>
    intro side
    cases side
    · exact .stop hi hr
    · exact .stop hj hr
  | @next row child r q d k tail hi hj hr hL hR hI hJ hf hc ht ih =>
    intro side
    have fl : (progress row.i d.left d.i).1<r := lt_of_le_of_lt (le_max_left _ _) hf
    have fr : (progress row.j d.right d.j).1<r := lt_of_le_of_lt (le_max_right _ _) hf
    have cl : 0<(progress row.i d.left d.i).2 → q≤r-(progress row.i d.left d.i).2 := by
      intro h
      have H : (progress row.i d.left d.i).2≤cost row d := le_max_left _ _
      exact (hc (h.trans_le H)).trans (Nat.sub_le_sub_left H r)
    have cr : 0<(progress row.j d.right d.j).2 → q≤r-(progress row.j d.right d.j).2 := by
      intro h
      have H : (progress row.j d.right d.j).2≤cost row d := le_max_right _ _
      exact (hc (h.trans_le H)).trans (Nat.sub_le_sub_left H r)
    cases side
    · by_cases hk : k<0
      · have H : ChunkChain d.i q (tail false) := by simpa [source,hI,hk] using ih false
        have C := ChunkChain.next hi hr hL fl cl H
        simpa [beforeTail,movePair,AppendPair.added,newSide,source,show ¬0≤k by omega] using C
      · have H : ChunkChain d.i q (tail true) := by simpa [source,hJ,hk] using ih true
        have C := ChunkChain.next hi hr hL fl cl H
        simpa [beforeTail,movePair,AppendPair.added,newSide,source,show 0≤k by omega] using C
    · by_cases hk : k<0
      · have H : ChunkChain d.j q (tail true) := by simpa [source,hJ,hk] using ih true
        have C := ChunkChain.next hj hr hR fr cr H
        simpa [beforeTail,movePair,AppendPair.added,newSide,source,show ¬0≤k by omega] using C
      · have H : ChunkChain d.j q (tail false) := by simpa [source,hI,hk] using ih false
        have C := ChunkChain.next hj hr hR fr cr H
        simpa [beforeTail,movePair,AppendPair.added,newSide,source,show 0≤k by omega] using C

theorem pair_chain_active_bound {row : RowData} {r : Nat} {tail : Bool → List Nat}
    (h : PairChunkChain row r tail) {side : Bool} {p : List Nat} {j : Nat}
    (hp : p <+: tail side) (ha : ActiveWord (source row side) p j) :
    p.length<r :=
  (pair_chain_arm h side).active_prefix_lt p j hp ha

theorem pair_chain_prune_sound {row : RowData} {r : Nat} {tail : Bool → List Nat} {ps : List Duty}
    (hp : PairChunkChain row r tail) (h : Avoids tail (prune row r ps)) :
    Avoids tail ps :=
  prune_sound_chunk_chain (pair_chain_arm hp) h

#print axioms pair_chain_arm
#print axioms pair_chain_active_bound
#print axioms pair_chain_prune_sound
end Berstein.HazelPairChunkChain19
