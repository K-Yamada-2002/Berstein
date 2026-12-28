import HazelScheduledStream19
import HazelAdoptedAtom19

/-! Retain the exact donor used by the local selector when constructing
the physical words. The earlier unranked relation was existential;
choosing it a second time could produce a different guarded hand. -/
namespace Berstein.HazelChosenPath19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelZeroGrowthPilot Berstein.HazelDuties35
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelScheduledDuties19
open Berstein.HazelScheduledPhysical19 Berstein.HazelScheduledStream19 Filter
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def ChosenRel (rows : Array (List (Nat × Nat))) (n m : Node) (d : TraceDonor) (q : ℝ) (k : Int) : Prop :=
  let row := canonicalRow rows n.id
    let l := actualAxis row.i d.left d.i n.a
    let t := actualAxis row.j d.right d.j n.b
    let y := if row.sign then (1-t.2,1-t.1) else t
    d.i < 42 ∧ d.j < 42 ∧ -419 ≤ k ∧ k < 419 ∧
    legal row.i d.left d.i = true ∧ legal row.j d.right d.j = true ∧
    (0 < d.left.length+d.right.length ∨ d.i ≠ row.i ∨ d.j ≠ row.j) ∧
    m.id = childId row d k ∧
    m.a = nextShapeL d n.a n.b k ∧ m.b = nextShapeR d n.a n.b k ∧
    m.ratio = (if k<0 then n.ratio*(t.2-t.1)/(l.2-l.1) else 1/(n.ratio*(t.2-t.1)/(l.2-l.1))) ∧
    m.x = (if actualFlip row d k then 1-q else q) ∧
    affineBand l.1 l.2 y.1 y.2 n.ratio q = n.x


theorem chosen_physical_step {rows : Array (List (Nat × Nat))} {n m : Node} {w : PairWords} {d : TraceDonor} {q : ℝ} {k : Int}
    (hn : Admissible rows n) (h : ChosenRel rows n m d q k) (hw : PairInv rows n w) :
    ∃ v : PairWords, PairInv rows m v ∧ PairRel rows n m w v ∧
      v=(if k<0 then ⟨w.left++d.left,w.right++d.right⟩ else ⟨w.right++d.right,w.left++d.left⟩) ∧
      totalLength w ≤ totalLength v ∧
      (totalLength w < totalLength v ∨ nodeRank rows m < nodeRank rows n) := by
  let row := canonicalRow rows n.id
  obtain ⟨ri,rj⟩ := canonical_states (rows := rows) hn.1
  obtain ⟨hl,hr,ha,hb,hRatio,hSign⟩ := hw
  unfold ChosenRel at h
  obtain ⟨hdi,hdj,hk1,hk2,hL,hR,hgrow,hmID,hmA,hmB,hmR,hmX,hAffine⟩ := h
  let wl := w.left++d.left
  let wr := w.right++d.right
  let v : PairWords := if k<0 then ⟨wl,wr⟩ else ⟨wr,wl⟩
  have hwl := append_good hl (legal_good_digits hL)
  have hwr := append_good hr (legal_good_digits hR)
  have hposL := widthOf_pos hl ri
  have hposR := widthOf_pos hr rj
  have hwposL := widthOf_pos hwl hdi
  have hwposR := widthOf_pos hwr hdj
  have H := rowId_structure hdi hdj (actualParity_lt row d) ⟨hk1,hk2⟩
  dsimp only at H
  have hlw := word_width_update hl ri hdi hL
  have hrw := word_width_update hr rj hdj hR
  have hmID' : m.id = rowId k d.i d.j (actualParity row d) := hmID
  have hI : (canonicalRow rows m.id).i = if k<0 then d.i else d.j := by
    unfold canonicalRow
    simp only
    rw [hmID']
    exact H.2.1
  have hJ : (canonicalRow rows m.id).j = if k<0 then d.j else d.i := by
    unfold canonicalRow
    simp only
    rw [hmID']
    exact H.2.2.1
  have hra : wordImage wl.reverse 0 = wordImage d.left.reverse n.a := by
    simp only [wl,List.reverse_append,wordImage_append,ha]
  have hrb : wordImage wr.reverse 0 = wordImage d.right.reverse n.b := by
    simp only [wr,List.reverse_append,wordImage_append,hb]
  have hratio' :
      n.ratio * ((actualAxis row.j d.right d.j n.b).2-(actualAxis row.j d.right d.j n.b).1) /
        ((actualAxis row.i d.left d.i n.a).2-(actualAxis row.i d.left d.i n.a).1) =
      widthOf wr d.j / widthOf wl d.i := by
    rw [ha,hb,hRatio,← hlw,← hrw]
    change (widthOf w.right row.j/widthOf w.left row.i) *
       (widthOf wr d.j/widthOf w.right row.j)/(widthOf wl d.i/widthOf w.left row.i) = _
    have h1 : widthOf w.left row.i ≠ 0 := hposL.ne'
    have h2 : widthOf w.right row.j ≠ 0 := hposR.ne'
    have h3 : widthOf wl d.i ≠ 0 := hwposL.ne'
    field_simp [h1,h2,h3] <;> ring
  change m.ratio = (if k<0 then n.ratio*((actualAxis row.j d.right d.j n.b).2-(actualAxis row.j d.right d.j n.b).1)/((actualAxis row.i d.left d.i n.a).2-(actualAxis row.i d.left d.i n.a).1) else 1/(n.ratio*((actualAxis row.j d.right d.j n.b).2-(actualAxis row.j d.right d.j n.b).1)/((actualAxis row.i d.left d.i n.a).2-(actualAxis row.i d.left d.i n.a).1))) at hmR
  have hSign' : (canonicalRow rows m.id).sign = decide ((v.left.length+v.right.length)%2=1) := by
    have hParity : m.id/419%2 = actualParity row d := by rw [hmID']; exact H.2.2.2.1
    have hS : row.sign = decide ((w.left.length+w.right.length)%2=1) := hSign
    unfold canonicalRow
    simp only
    rw [hParity]
    unfold actualParity
    rw [hS]
    by_cases h : k<0 <;> by_cases hh : (w.left.length+w.right.length)%2=1 <;> simp [v,h,hh,wl,wr,List.length_append] <;> omega
  refine ⟨v,?_,?_,rfl,?_⟩
  · unfold PairInv
    by_cases h : k<0
    · simp only [v,h,if_true,hI,hJ]
      exact ⟨hwl,hwr,by simpa [nextShapeL,h,← hra] using hmA,
        by simpa [nextShapeR,h,← hrb] using hmB,
        by rw [if_pos h] at hmR; exact hmR.trans hratio',by simpa only [v,h,if_true] using hSign'⟩
    · simp only [v,h,if_false,hI,hJ]
      refine ⟨hwr,hwl,by simpa [nextShapeL,h,← hrb] using hmA,
        by simpa [nextShapeR,h,← hra] using hmB,?_,by simpa only [v,h,if_false] using hSign'⟩
      rw [if_neg h,hratio'] at hmR
      simpa only [one_div,inv_div] using hmR
  · exact ⟨d,q,k,hdi,hdj,hk1,hk2,hL,hR,hgrow,hmID,hmA,hmB,hmR,hmX,hAffine,rfl⟩
  · have hlen : totalLength v = totalLength w + d.left.length+d.right.length := by
      by_cases h : k<0 <;> simp [totalLength,v,h,wl,wr] <;> omega
    refine ⟨by omega,?_⟩
    by_cases hg : 0 < d.left.length+d.right.length
    · exact Or.inl (by omega)
    · right
      have hdl : d.left = [] := List.length_eq_zero_iff.mp (by omega)
      have hdr : d.right = [] := List.length_eq_zero_iff.mp (by omega)
      have hL' : legal row.i [] d.i = true := by simpa only [hdl] using hL
      have hR' : legal row.j [] d.j = true := by simpa only [hdr] using hR
      have H := zero_pair_decreases ri rj hL' hR' (hgrow.resolve_left hg)
      unfold nodeRank
      rw [hI,hJ]
      change _ < potential row.i+potential row.j
      by_cases h : k<0
      · simpa only [h,if_true] using H
      · simp only [h,if_false]
        calc
          potential d.j + potential d.i = potential d.i + potential d.j := Nat.add_comm _ _
          _ < potential row.i + potential row.j := H

#print axioms chosen_physical_step
end Berstein.HazelChosenPath19
