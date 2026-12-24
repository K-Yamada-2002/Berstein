import HazelPhysicalWords
import HazelZeroGrowthPilot

namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.AdaptiveWidthGeometry
open Filter
open Berstein.HazelZeroGrowthPilot

structure PairWords where
  left : List Nat
  right : List Nat

def PairInv (rows : Array (List (Nat × Nat))) (n : Node) (w : PairWords) : Prop :=
  let row := canonicalRow rows n.id
  goodDigits w.left ∧ goodDigits w.right ∧
  n.a = wordImage w.left.reverse 0 ∧ n.b = wordImage w.right.reverse 0 ∧
  n.ratio = widthOf w.right row.j / widthOf w.left row.i ∧
  row.sign = decide ((w.left.length+w.right.length)%2=1)

theorem canonical_states {rows : Array (List (Nat × Nat))} {id : Nat} (hi : id < 1478232) :
    (canonicalRow rows id).i < 42 ∧ (canonicalRow rows id).j < 42 := by
  unfold canonicalRow
  simp only
  omega

theorem append_good {u v : List Nat} (hu : goodDigits u) (hv : goodDigits v) :
    goodDigits (u++v) := by
  intro d hd
  rcases List.mem_append.mp hd with h|h
  · exact hu d h
  · exact hv d h

theorem widthOf_pos {w : List Nat} {i : Nat} (hw : goodDigits w) (hi : i < 42) :
    0 < widthOf w i :=
  (show 0 < (1/100:ℝ)/16^w.length by positivity).trans_le (widthOf_bounds hw hi).1

/-- The number of arms that still admit an empty-word restriction.
Canonical swapping preserves this rank. -/
def nodeRank (rows : Array (List (Nat × Nat))) (n : Node) : Nat :=
  potential (canonicalRow rows n.id).i + potential (canonicalRow rows n.id).j

theorem nodeRank_le (rows : Array (List (Nat × Nat))) (n : Node) :
    nodeRank rows n ≤ 2 :=
  Nat.add_le_add (potential_le _) (potential_le _)

def totalLength (w : PairWords) : Nat := w.left.length+w.right.length

def PairRel (rows : Array (List (Nat × Nat))) (n m : Node) (w v : PairWords) : Prop :=
  let row := canonicalRow rows n.id
  ∃ d : TraceDonor, ∃ q : ℝ, ∃ k : Int,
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
    affineBand l.1 l.2 y.1 y.2 n.ratio q = n.x ∧
    v = (if k<0 then ⟨w.left++d.left,w.right++d.right⟩ else ⟨w.right++d.right,w.left++d.left⟩)

theorem physical_grow_step {rows : Array (List (Nat × Nat))} {n m : Node} {w : PairWords}
    (hn : Admissible rows n) (h : Rel rows n m) (hw : PairInv rows n w) :
    ∃ v : PairWords, PairInv rows m v ∧ PairRel rows n m w v ∧
      totalLength w ≤ totalLength v ∧
      (totalLength w < totalLength v ∨ nodeRank rows m < nodeRank rows n) := by
  let row := canonicalRow rows n.id
  obtain ⟨ri,rj⟩ := canonical_states (rows := rows) hn.1
  obtain ⟨hl,hr,ha,hb,hRatio,hSign⟩ := hw
  unfold Rel at h
  obtain ⟨d,q,k,hdi,hdj,hk1,hk2,hL,hR,hgrow,hmID,hmA,hmB,hmR,hmX,hAffine⟩ := h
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
  refine ⟨v,?_,?_,?_⟩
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

theorem ratio_uniform {rows : Array (List (Nat × Nat))} {n : Node} (hn : Admissible rows n) :
    (1/12:ℝ) ≤ n.ratio ∧ n.ratio ≤ 1 := by
  have h := hn.2.1.2.2
  let k : Int := (n.id%419:Int)-419
  have hk : -419 ≤ k ∧ k < 0 := by dsimp [k]; omega
  have hl := (cut_negative_bounds (k:=k) ⟨hk.1,hk.2.le⟩).1
  have hh := (cut_negative_bounds (k:=k+1) (by omega)).2
  have hL := (Rat.cast_le (K := ℝ)).2 hl
  simp only [Rat.cast_div,Rat.cast_ofNat,Rat.cast_one] at hL
  have hH : (cut (k+1):ℝ) ≤ 1 := by exact_mod_cast hh
  exact ⟨hL.trans h.1,h.2.trans hH⟩

/-- The normalized path can be accompanied by actual growing continued-
fraction words. This includes swaps of the canonical ordering. The final
binding of the normalized coordinate to the fixed physical target is
a separate orientation invariant, not assumed here. -/
theorem physical_growth {rows : Array (List (Nat × Nat))}
    {seq : Nat → Node} (hseq : ∀ n, Admissible rows (seq n))
    (hstep : ∀ n, Rel rows (seq n) (seq (n+1)))
    {w0 : PairWords} (h0 : PairInv rows (seq 0) w0) :
    ∃ w : Nat → PairWords, w 0 = w0 ∧ (∀ n, PairInv rows (seq n) (w n)) ∧
      (∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1))) ∧
      Tendsto (fun n => (w n).left.length) atTop atTop ∧
      Tendsto (fun n => (w n).right.length) atTop atTop := by
  classical
  let next (n : Nat) (p : {w : PairWords // PairInv rows (seq n) w}) :
      {w : PairWords // PairInv rows (seq (n+1)) w} :=
    ⟨Classical.choose (physical_grow_step (hseq n) (hstep n) p.property),
      (Classical.choose_spec (physical_grow_step (hseq n) (hstep n) p.property)).1⟩
  let f : (n : Nat) → {w : PairWords // PairInv rows (seq n) w} :=
    Nat.rec ⟨w0,h0⟩ next
  let w : Nat → PairWords := fun n => (f n).val
  have hsteps (n : Nat) : totalLength (w n) ≤ totalLength (w (n+1)) ∧
      (totalLength (w n) < totalLength (w (n+1)) ∨
        nodeRank rows (seq (n+1)) < nodeRank rows (seq n)) :=
    (Classical.choose_spec (physical_grow_step (hseq n) (hstep n) (f n).property)).2.2
  have htotal : Tendsto (fun n => totalLength (w n)) atTop atTop :=
    total_tendsto (fun n => totalLength (w n)) (fun n => nodeRank rows (seq n))
      (fun n => nodeRank_le rows (seq n)) hsteps
  have H (n : Nat) : PairInv rows (seq n) (w n) := (f n).property
  have hi (n:Nat) := (canonical_states (rows := rows) (hseq n).1).1
  have hj (n:Nat) := (canonical_states (rows := rows) (hseq n).1).2
  have hwL (n:Nat) : widthOf (w n).left (canonicalRow rows (seq n).id).i ≤
      12*widthOf (w n).right (canonicalRow rows (seq n).id).j := by
    have h := (ratio_uniform (hseq n)).1
    have hp := widthOf_pos (H n).1 (hi n)
    rw [(H n).2.2.2.2.1] at h
    have h' := (le_div_iff₀ hp).mp h
    linarith
  have hwR (n:Nat) : widthOf (w n).right (canonicalRow rows (seq n).id).j ≤
      12*widthOf (w n).left (canonicalRow rows (seq n).id).i := by
    have h := (ratio_uniform (hseq n)).2
    have hp := widthOf_pos (H n).1 (hi n)
    rw [(H n).2.2.2.2.1] at h
    have h' := (div_le_iff₀ hp).mp h
    linarith
  obtain ⟨h1,h2⟩ := balanced_lengths (fun n => (w n).left) (fun n => (w n).right)
    (fun n => (canonicalRow rows (seq n).id).i) (fun n => (canonicalRow rows (seq n).id).j)
    (fun n => (H n).1) (fun n => (H n).2.1) hi hj htotal (by norm_num : (1:ℝ)≤12) hwL hwR
  exact ⟨w,rfl,H,fun n => (Classical.choose_spec (physical_grow_step (hseq n) (hstep n) (f n).property)).2.1,h1,h2⟩


#print axioms physical_grow_step
#print axioms physical_growth
end Berstein.AdaptiveHazelTraceCheck
