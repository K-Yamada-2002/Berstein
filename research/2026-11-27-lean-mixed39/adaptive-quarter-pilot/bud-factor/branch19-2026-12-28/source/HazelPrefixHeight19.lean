import HazelScheduledGeometry19
import HazelFlagHeight19

/-! A genuine scheduled prefix determines the exact cylinder hull of
the remaining infinite tail. Together with normalized coordinate
monotonicity this supplies the necessary height enclosure for a cut
candidate, using the actual suffix stream rather than an independently
selected continuation. -/
namespace Berstein.HazelPrefixHeight19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelPairChunkChain19 Berstein.HazelScheduledDuties19
open Berstein.HazelScheduledPhysical19 Berstein.HazelScheduledStream19
open Berstein.HazelScheduledGeometry19 Berstein.HazelPathStream19
open Berstein.HazelFlagHeight19 HallRay.ContinuedFraction Filter
open scoped Topology
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def afterPrefix (g : GrowingWord) (N l : Nat) : GrowingWord where
  words m := (g.words (N+m)).drop l
  good m d hd := g.good (N+m) d (List.mem_of_mem_drop hd)
  extendsNext m := by
    have H := g.extendsNext (N+m)
    exact (List.IsPrefix.drop H l)
  growth := by
    apply tendsto_atTop.2
    intro k
    obtain ⟨T,hT⟩ := eventually_atTop.1 (tendsto_atTop.1 g.growth (k+l))
    refine eventually_atTop.2 ⟨T,?_⟩
    intro m hm
    have H := hT (N+m) (by omega)
    simp only [List.length_drop]
    omega

theorem afterPrefix_stream (g : GrowingWord) (N l k : Nat) :
    (afterPrefix g N l).stream k = g.stream (l+k) := by
  obtain ⟨m,hm⟩ := (afterPrefix g N l).long_stage k
  apply Subtype.ext
  have hp : l+k < (g.words (N+m)).length := by
    change k < ((g.words (N+m)).drop l).length at hm
    rw [List.length_drop] at hm
    omega
  rw [(afterPrefix g N l).stream_prefix m k hm,g.stream_prefix (N+m) (l+k) hp]
  simp [afterPrefix,List.getElem_drop]

theorem prefix_value (g : GrowingWord) {N : Nat} {pre : List Nat}
    (hp : pre <+: g.words N) :
    value 0 g.stream = wordImage pre (value 0 (afterPrefix g N pre.length).stream) := by
  have hd : goodDigits pre := fun d hd => g.good N d (hp.subset hd)
  have H : (List.range pre.length).map g.stream=positiveWord pre hd := by
    apply List.ext_getElem
    · simp [positiveWord]
    · intro k h1 h2
      simp only [List.getElem_map,List.getElem_range,positiveWord,List.getElem_attach]
      apply Subtype.ext
      have hlt : k<pre.length := by simpa using h1
      rw [g.stream_prefix N k (hlt.trans_le hp.length_le)]
      exact (hp.getElem hlt).symm
  rw [value_zero_eq_tailMap_prefix g.stream pre.length,H,← word_eq_tailMap pre hd]
  congr 2
  funext k
  exact (afterPrefix_stream g N pre.length k).symm

theorem prefix_remaining_hull (g : GrowingWord) {N : Nat} {pre : List Nat} {i j : Nat}
    (hi : i<42) (hp : pre <+: g.words N) (hw : walk i pre=some j)
    (hwalk : ∀ m, ∃ t, walk i (g.words m)=some t) :
    exactLo j≤value 0 (afterPrefix g N pre.length).stream ∧
      value 0 (afterPrefix g N pre.length).stream≤exactHi j := by
  apply growing_legal_hull (afterPrefix g N pre.length) (walk_valid_state hi hw)
  intro m
  have hpre := hp.trans (g.prefix_le (show N≤N+m by omega))
  have E := List.prefix_iff_eq_append.mp hpre
  obtain ⟨t,ht⟩ := hwalk (N+m)
  rw [← E,walk_append,hw] at ht
  have H : walk j ((g.words (N+m)).drop pre.length)=some t := by simpa using ht
  exact ⟨t,walk_valid_state (walk_valid_state hi hw) H,by simp [legal,afterPrefix,H]⟩

theorem actual_child_between {i j : Nat} {pre : List Nat} {x : ℝ}
    (hi : i<42) (hw : walk i pre=some j)
    (hx : exactLo j≤x ∧ x≤exactHi j) :
    (actualChild pre (exactLo j) (exactHi j)).1≤wordImage pre x ∧
    wordImage pre x≤(actualChild pre (exactLo j) (exactHi j)).2 := by
  have hj := walk_valid_state hi hw
  have hd := walk_good_digits hw
  have hj0 := (endpoint_order hj).1
  have hx0 := hj0.trans hx.1
  have hj1 := hx0.trans hx.2
  have h1 := word_difference hd hj0 hx0 (u:=exactLo j) (v:=x)
  have h2 := word_difference hd hx0 hj1 (u:=x) (v:=exactHi j)
  by_cases he : pre.length%2=0
  · have hsign : (-1:ℝ)^pre.length=1 := by
      obtain ⟨k,hk⟩ : ∃ k : Nat, pre.length=2*k := ⟨pre.length/2,by omega⟩
      rw [hk,pow_mul]; norm_num
    rw [hsign] at h1 h2
    simp only [actualChild,AdaptiveBudPacket.actualChild,he,if_true]
    constructor
    · apply sub_nonneg.mp; rw [h1]
      exact div_nonneg (by linarith [hx.1]) (by positivity)
    · apply sub_nonneg.mp; rw [h2]
      exact div_nonneg (by linarith [hx.2]) (by positivity)
  · have hsign : (-1:ℝ)^pre.length=(-1) := by
      obtain ⟨k,hk⟩ : ∃ k : Nat, pre.length=2*k+1 := ⟨pre.length/2,by omega⟩
      rw [hk,pow_succ,pow_mul]; norm_num
    rw [hsign] at h1 h2
    simp only [actualChild,AdaptiveBudPacket.actualChild,he,if_false]
    constructor
    · apply sub_nonpos.mp; rw [h2]
      exact div_nonpos_of_nonpos_of_nonneg (by nlinarith [hx.2]) (by positivity)
    · apply sub_nonpos.mp; rw [h1]
      exact div_nonpos_of_nonpos_of_nonneg (by nlinarith [hx.1]) (by positivity)

theorem coord_ordered {m M u v r : ℝ} (hm : 0≤m) (hmu : m≤u)
    (huv : u≤v) (hmM : m<M) (hr : 0≤r) :
    coord m M r u≤coord m M r v := by
  apply sub_nonneg.mp
  rw [coord_width hm hmu huv hmM hr]
  exact mul_nonneg (mul_nonneg (div_nonneg (sub_nonneg.mpr huv) (sub_nonneg.mpr hmM.le))
    (factor_nonneg (hm.trans hmM.le) (hm.trans (hmu.trans huv)) hr))
    (factor_nonneg hm (hm.trans hmu) hr)

theorem prefix_coordinate {g : GrowingWord} {N : Nat} {pre : List Nat} {i j : Nat}
    {a : ℝ} (hi : i<42) (hp : pre <+: g.words N) (hw : walk i pre=some j)
    (hwalk : ∀ m, ∃ t, walk i (g.words m)=some t)
    (hc : axisCheck i pre j=true) (h0 : 0≤sides[i]!.shape.1)
    (hs : Encl sides[i]!.shape a) :
    Encl (coordinateBox i pre j) (coord (exactLo i) (exactHi i) a (value 0 g.stream)) := by
  have hj := walk_valid_state hi hw
  have hx := prefix_remaining_hull g hi hp hw hwalk
  have hchild := actual_child_between hi hw hx
  have hlegal : legal i pre j=true := by simp [legal,hw]
  have hi0 := (endpoint_order hi).1
  have hiM : exactLo i<exactHi i := by linarith [uniform_state_gap i hi]
  have ha : 0≤a := (show (0:ℝ)≤sides[i]!.shape.1 by exact_mod_cast h0).trans hs.1
  have hxlo := legal_word_hull hi hlegal (x:=exactLo j) ⟨le_rfl,(endpoint_order hj).2.1⟩
  have hxhi := legal_word_hull hi hlegal (x:=exactHi j) ⟨(endpoint_order hj).2.1,le_rfl⟩
  have H : exactLo i≤(actualChild pre (exactLo j) (exactHi j)).1 := by
    unfold actualChild AdaptiveBudPacket.actualChild
    split <;> simp_all
  have H' := H.trans hchild.1
  have hcv := prefix_value g hp
  apply coordinateBox_sound hi hj hlegal hc h0 hs
  unfold actualAxis
  rw [hcv]
  exact ⟨coord_ordered hi0 H hchild.1 hiM ha,
    coord_ordered hi0 H' hchild.2 hiM ha⟩

#print axioms afterPrefix_stream
#print axioms prefix_value
#print axioms prefix_remaining_hull
#print axioms prefix_coordinate
end Berstein.HazelPrefixHeight19
