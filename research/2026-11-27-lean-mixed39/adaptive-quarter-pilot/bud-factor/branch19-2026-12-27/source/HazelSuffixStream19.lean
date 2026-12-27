import HazelPathStream19

/-! The tail at a chosen physical cut is itself a growing word. This
lets the existing exact legal-hull theorem constrain the true infinite
tail, not merely an outer approximation to some unrelated value. -/
namespace Berstein.HazelSuffixStream19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket Berstein.AdaptiveWidthGeometry
open Berstein.HazelPathStream19 HallRay.ContinuedFraction Filter
open scoped Topology
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def suffixAt (g : GrowingWord) (n : Nat) : GrowingWord where
  words m := (g.words (n+m)).drop (g.words n).length
  good m d hd := g.good (n+m) d (List.mem_of_mem_drop hd)
  extendsNext m := by
    have H := g.extendsNext (n+m)
    obtain ⟨v,hv⟩ := H
    have h0 : (g.words n).length≤(g.words (n+m)).length :=
      (g.prefix_le (by omega : n≤n+m)).length_le
    rw [show n+(m+1)=n+m+1 by omega,← hv,List.drop_append_of_le_length h0]
    exact List.prefix_append _ _
  growth := by
    apply tendsto_atTop.2
    intro k
    obtain ⟨N,hN⟩ := eventually_atTop.1 (tendsto_atTop.1 g.growth (k+(g.words n).length))
    refine eventually_atTop.2 ⟨N,?_⟩
    intro m hm
    have hh := hN (n+m) (by omega)
    simp only [List.length_drop]
    omega

theorem suffix_stream_eq (g : GrowingWord) (n k : Nat) :
    (suffixAt g n).stream k = g.stream ((g.words n).length+k) := by
  obtain ⟨m,hm⟩ := (suffixAt g n).long_stage k
  apply Subtype.ext
  have hp : (g.words n).length+k < (g.words (n+m)).length := by
    change k < ((g.words (n+m)).drop (g.words n).length).length at hm
    rw [List.length_drop] at hm
    omega
  rw [(suffixAt g n).stream_prefix m k hm,g.stream_prefix (n+m) ((g.words n).length+k) hp]
  simp [suffixAt,List.getElem_drop]

theorem shifted_tail_in_hull (g : GrowingWord) (n : Nat) {i : Nat}
    (hi : i<42)
    (hlegal : ∀ m, ∃ j<42, legal i ((g.words (n+m)).drop (g.words n).length) j=true) :
    exactLo i≤value 0 (fun k => g.stream ((g.words n).length+k)) ∧
      value 0 (fun k => g.stream ((g.words n).length+k))≤exactHi i := by
  have H := growing_legal_hull (suffixAt g n) hi hlegal
  have E : (suffixAt g n).stream = fun k => g.stream ((g.words n).length+k) := by
    funext k
    exact suffix_stream_eq g n k
  simpa [E] using H

theorem value_of_cut (g : GrowingWord) (n : Nat) :
    value 0 g.stream = wordImage (g.words n)
      (value 0 (fun k => g.stream ((g.words n).length+k))) := by
  rw [value_zero_eq_tailMap_prefix g.stream (g.words n).length,g.prefix_map n,
    ← word_eq_tailMap (g.words n) (g.good n)]

#print axioms suffixAt
#print axioms suffix_stream_eq
#print axioms shifted_tail_in_hull
#print axioms value_of_cut
end Berstein.HazelSuffixStream19
