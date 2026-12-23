import HazelSumRealization
import HazelEntryReplay

namespace Berstein.HazelComplete
open Berstein.HazelGuardSpan Berstein.HazelEntryGeometry
open Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveWidthGeometry
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.PrefixPath
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree

theorem width_eq {w : List Nat} {i : Nat}
    (hw : goodDigits w) (hi : i < 42) :
    actualWidth w i = widthOf w i := by
  have h := span_sign hw hi
  unfold actualWidth actualEnds
  by_cases hp : w.length%2=0
  · simpa [hp,physicalHull] using h
  · simp only [hp,if_false,physicalHull] at h
    simp only [hp,if_false]
    linarith

noncomputable def entryNode (e : Entry) (x : ℝ) : Node :=
  ⟨e.row, wordImage e.left.reverse 0, wordImage e.right.reverse 0,
    actualWidth e.right (rightState e)/actualWidth e.left (leftState e), x⟩

def entryWords (e : Entry) : PairWords := ⟨e.left,e.right⟩

theorem entry_legal {w : List Nat} {i : Nat}
    (h : ∃ a < HazelChart.data.size, ExactTailChart.walk HazelChart.data a w = some i) :
    AnyLegal w i := by
  obtain ⟨a,ha,hw⟩ := h
  refine ⟨a,by simpa [HazelChart.n_states] using ha,?_⟩
  unfold legal
  rw [show walk a w = some i from hw]
  simp

theorem entry_node_inv (rows : Array (List (Nat × Nat))) (e : Entry)
    (h : EntryFacts e) (x : ℝ) : PairInv rows (entryNode e x) (entryWords e) := by
  obtain ⟨hi,hj⟩ := canonical_states (rows := rows) h.rowBound
  have hL : leftState e < 42 := hi
  have hR : rightState e < 42 := hj
  refine ⟨h.leftDigits,h.rightDigits,rfl,rfl,?_,?_⟩
  · change actualWidth e.right (rightState e)/actualWidth e.left (leftState e) =
      widthOf e.right (rightState e)/widthOf e.left (leftState e)
    rw [width_eq h.leftDigits hL,width_eq h.rightDigits hR]
  · change decide (parity e = 1) = decide ((e.left.length+e.right.length)%2=1)
    rw [h.sign]

theorem entry_admissible (rows : Array (List (Nat × Nat))) (e : Entry) (h : EntryFacts e)
    (hm : (e.loCell,e.hiCell) ∈ (rows[e.row]?.getD []))
    (x : ℝ) (hl : (loCoordinate e:ℝ) ≤ x) (hu : x ≤ (hiCoordinate e:ℝ)) :
    Admissible rows (entryNode e x) := by
  refine ⟨h.rowBound,⟨h.leftShape,h.rightShape,?_⟩,?_⟩
  · unfold canonicalBox entryNode
    simp only
    change Contains (cut ((e.row%419:Int)-419),cut ((e.row%419:Int)-419+1)) _
    have a : (e.row%419:Int)-419 ≤ 0 := by omega
    have b : (e.row%419:Int)-419+1 ≤ 0 := by omega
    have e1 : (419+((e.row%419:Int)-419)).toNat = e.row%419 := by omega
    have e2 : (419+((e.row%419:Int)-419+1)).toNat = e.row%419+1 := by omega
    unfold cut
    rw [if_pos a,if_pos b,e1,e2]
    exact h.ratio
  · refine ⟨(loCoordinate e,hiCoordinate e),?_,hl,hu⟩
    unfold canonicalNeed
    exact List.mem_map.mpr ⟨(e.loCell,e.hiCell),hm,rfl⟩

theorem height_eq (rows : Array (List (Nat × Nat))) (e : Entry)
    (h : EntryFacts e) (x : ℝ) :
    physicalHeight rows (entryNode e x) (entryWords e) = height e x := by
  change 3+orientedTotal (physicalHull e.left (leftState e)) (physicalHull e.right (rightState e))
    (decide (parity e=1)) x = height e x
  rw [h.sign]
  unfold orientedTotal physicalHull height actualEnds
  by_cases hl : e.left.length%2=0 <;> by_cases hr : e.right.length%2=0
  all_goals
    have H : ((e.left.length+e.right.length)%2=1) ↔ ¬ (e.left.length%2=0 ↔ e.right.length%2=0) := by omega
    simp [hl,hr,H] <;> ring

theorem stream_avoids_for (p : Profile) (hp : p.bans = HazelChart.bans)
    (u : Nat → PartialQuotient)
    (h : ∀ k b, b ∈ HazelChart.bans →
      ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b) (n : Nat) :
    Avoids p ((pref u n).map Subtype.val) := by
  intro i hi b hb he
  have hl := congrArg List.length he
  simp [pref] at hl
  have hn : b.length ≤ n-i := by omega
  apply h i b (by rwa [← hp])
  rw [← he]
  apply List.ext_getElem
  · simp [pref,hn]
  · intro j hj hk
    simp only [List.getElem_map, List.getElem_range, List.getElem_take, List.getElem_drop, pref]

theorem closure_premise {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) :
    ClosurePremise (fun i => (rows[i]?.getD [])) := by
  intro e h hm x hl hu
  have hN := entry_admissible rows e h hm x hl hu
  have hInv := entry_node_inv rows e h x
  have hlegal : AnyLegal (entryWords e).left (canonicalRow rows (entryNode e x).id).i ∧
      AnyLegal (entryWords e).right (canonicalRow rows (entryNode e x).id).j :=
    ⟨entry_legal h.leftLegal,entry_legal h.rightLegal⟩
  obtain ⟨u,v,hu',hv',au,av,lu,lv,he⟩ :=
    sum_realized_from_entry hc (entryNode e x) (entryWords e) hN hInv hlegal (height_eq rows e h x)
  let s := rooted u v
  have hs := root_ternary u v hu' hv'
  have hf : ∀ z d, rootAt e.profile z = some d → (s z).val = d := by
    apply root_fixed e.profile u v
    · simpa [Entry.profile,pref,List.map_map,Function.comp_def,entryWords] using lu
    · simpa [Entry.profile,pref,List.map_map,Function.comp_def,entryWords] using lv
  have hb : e.profile.bans = HazelChart.bans := by
    change HazelPad.profile.bans = HazelChart.bans
    decide +kernel
  have ha : ArmAvoidance e.profile (fun z => (s z).val) :=
    root_avoids e.profile u v HazelPad.ne HazelPad.rev
      (stream_avoids_for e.profile hb u au) (stream_avoids_for e.profile hb v av)
  refine ⟨s,hs,hf,ha,?_⟩
  simpa only [s,root_left,root_right] using he

/-- Full soundness: the only concrete data premises are acceptance of the
entire closed table (with all donor certificates) and the entrance/guard
span checker. The table acceptance itself still needs actual replay. -/
theorem hazel_span_spectra {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (es : List Entry)
    (he : spanCheck (fun i => (rows[i]?.getD [])) es = true)
    {t : ℝ} (hl : (lower:ℝ) ≤ t) (hu : t ≤ (upper:ℝ)) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  span_from_closure (closure_premise hc) es he hl hu

#print axioms closure_premise
#print axioms hazel_span_spectra
end Berstein.HazelComplete
