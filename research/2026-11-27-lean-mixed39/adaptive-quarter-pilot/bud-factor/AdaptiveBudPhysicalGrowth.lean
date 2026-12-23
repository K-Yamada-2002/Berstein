import AdaptiveBudPhysicalWords

namespace Berstein.AdaptiveBudTraceCheck
open Berstein.AdaptiveBudPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.AdaptiveWidthGeometry
open Filter

structure PairWords where
  left : List Nat
  right : List Nat

def PairInv (rows : Array (List (Nat × Nat))) (n : Node) (w : PairWords) : Prop :=
  let row := canonicalRow rows n.id
  goodDigits w.left ∧ goodDigits w.right ∧
  n.a = wordImage w.left.reverse 0 ∧ n.b = wordImage w.right.reverse 0 ∧
  n.ratio = widthOf w.right row.j / widthOf w.left row.i ∧
  row.sign = decide ((w.left.length+w.right.length)%2=1)

theorem canonical_states {rows : Array (List (Nat × Nat))} {id : Nat} (hi : id < 7200) :
    (canonicalRow rows id).i < 15 ∧ (canonicalRow rows id).j < 15 := by
  unfold canonicalRow
  simp only
  omega

theorem append_good {u v : List Nat} (hu : goodDigits u) (hv : goodDigits v) :
    goodDigits (u++v) := by
  intro d hd
  rcases List.mem_append.mp hd with h|h
  · exact hu d h
  · exact hv d h

theorem widthOf_pos {w : List Nat} {i : Nat} (hw : goodDigits w) (hi : i < 15) :
    0 < widthOf w i :=
  (show 0 < (1/100:ℝ)/16^w.length by positivity).trans_le (widthOf_bounds hw hi).1

def PairRel (rows : Array (List (Nat × Nat))) (n m : Node) (w v : PairWords) : Prop :=
  let row := canonicalRow rows n.id
  ∃ d : TraceDonor, ∃ q : ℝ, ∃ k : Int,
    let l := actualAxis exactData row.i d.left d.i n.a
    let t := actualAxis exactData row.j d.right d.j n.b
    let y := if row.sign then (1-t.2,1-t.1) else t
    d.i < 15 ∧ d.j < 15 ∧ -16 ≤ k ∧ k < 16 ∧
    legal row.i d.left d.i = true ∧ legal row.j d.right d.j = true ∧
    0 < d.left.length+d.right.length ∧
    m.id = childId row d k ∧
    m.a = nextShapeL d n.a n.b k ∧ m.b = nextShapeR d n.a n.b k ∧
    m.ratio = (if k<0 then n.ratio*(t.2-t.1)/(l.2-l.1) else 1/(n.ratio*(t.2-t.1)/(l.2-l.1))) ∧
    m.x = (if actualFlip row d k then 1-q else q) ∧
    affineBand l.1 l.2 y.1 y.2 n.ratio q = n.x ∧
    v = (if k<0 then ⟨w.left++d.left,w.right++d.right⟩ else ⟨w.right++d.right,w.left++d.left⟩)

theorem physical_grow_step {rows : Array (List (Nat × Nat))} {n m : Node} {w : PairWords}
    (hn : Admissible rows n) (h : Rel rows n m) (hw : PairInv rows n w) :
    ∃ v : PairWords, PairInv rows m v ∧ PairRel rows n m w v ∧
      w.left.length+w.right.length+1 ≤ v.left.length+v.right.length := by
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
      n.ratio * ((actualAxis exactData row.j d.right d.j n.b).2-(actualAxis exactData row.j d.right d.j n.b).1) /
        ((actualAxis exactData row.i d.left d.i n.a).2-(actualAxis exactData row.i d.left d.i n.a).1) =
      widthOf wr d.j / widthOf wl d.i := by
    rw [ha,hb,hRatio,← hlw,← hrw]
    change (widthOf w.right row.j/widthOf w.left row.i) *
       (widthOf wr d.j/widthOf w.right row.j)/(widthOf wl d.i/widthOf w.left row.i) = _
    have h1 : widthOf w.left row.i ≠ 0 := hposL.ne'
    have h2 : widthOf w.right row.j ≠ 0 := hposR.ne'
    have h3 : widthOf wl d.i ≠ 0 := hwposL.ne'
    field_simp [h1,h2,h3] <;> ring
  change m.ratio = (if k<0 then n.ratio*((actualAxis exactData row.j d.right d.j n.b).2-(actualAxis exactData row.j d.right d.j n.b).1)/((actualAxis exactData row.i d.left d.i n.a).2-(actualAxis exactData row.i d.left d.i n.a).1) else 1/(n.ratio*((actualAxis exactData row.j d.right d.j n.b).2-(actualAxis exactData row.j d.right d.j n.b).1)/((actualAxis exactData row.i d.left d.i n.a).2-(actualAxis exactData row.i d.left d.i n.a).1))) at hmR
  have hSign' : (canonicalRow rows m.id).sign = decide ((v.left.length+v.right.length)%2=1) := by
    have hParity : m.id/16%2 = actualParity row d := by rw [hmID']; exact H.2.2.2.1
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
  · by_cases h : k<0 <;> by_cases hh : (w.left.length+w.right.length)%2=1 <;> simp [v,h,hh,wl,wr,List.length_append] <;> omega

theorem root_pair_inv (rows : Array (List (Nat × Nat))) (x : ℝ) :
    PairInv rows ⟨1593,18/41,30/43,rootRatio,x⟩ ⟨leftRoot,rightRoot⟩ := by
  refine ⟨by simp [goodDigits,leftRoot],by simp [goodDigits,rightRoot],
    root_anchor_values.1.symm,root_anchor_values.2.symm,?_,?_⟩
  · have hI : (canonicalRow rows 1593).i=3 := by norm_num [canonicalRow]
    have hJ : (canonicalRow rows 1593).j=4 := by norm_num [canonicalRow]
    simp only [hI,hJ]
    change rootRatio = widthOf rightRoot 4/widthOf leftRoot 3
    have hl := root_width_positive.1
    have hr := root_width_positive.2
    unfold rootLeft actualChild at hl
    unfold rootRight actualChild at hr
    unfold rootRatio rootLeft rootRight actualChild widthOf
    simp only [leftRoot,rightRoot,List.length_cons,List.length_nil,Nat.reduceAdd,Nat.reduceMod,
      Nat.reduceEqDiff,if_true,if_false] at hl hr ⊢
    rw [abs_of_pos hl,abs_of_neg (by linarith [hr])]
    ring
  · norm_num [canonicalRow,leftRoot,rightRoot]

theorem ratio_uniform {rows : Array (List (Nat × Nat))} {n : Node} (hn : Admissible rows n) :
    (1/3:ℝ) ≤ n.ratio ∧ n.ratio ≤ 1 := by
  have h := hn.2.1.2.2
  let k : Int := (n.id%16:Int)-16
  have hk : -16 ≤ k ∧ k < 0 := by dsimp [k]; omega
  have H : ∀ j : Int, -16 ≤ j ∧ j ≤ 0 → (1/3:Rat) ≤ cut j ∧ cut j ≤ 1 := by
    intro j hj
    have H : j = -16 ∨ j = -15 ∨ j = -14 ∨ j = -13 ∨ j = -12 ∨ j = -11 ∨ j = -10 ∨
      j = -9 ∨ j = -8 ∨ j = -7 ∨ j = -6 ∨ j = -5 ∨ j = -4 ∨ j = -3 ∨ j = -2 ∨ j = -1 ∨ j = 0 := by omega
    rcases H with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
    all_goals decide +kernel
  have hl := (H k ⟨hk.1,hk.2.le⟩).1
  have hh := (H (k+1) (by omega)).2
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
  have htotal (n : Nat) : n ≤ (w n).left.length+(w n).right.length := by
    induction n with
    | zero => omega
    | succ n ih =>
      have h := (Classical.choose_spec (physical_grow_step (hseq n) (hstep n) (f n).property)).2.2
      change (w n).left.length+(w n).right.length+1 ≤ (w (n+1)).left.length+(w (n+1)).right.length at h
      omega
  have H (n : Nat) : PairInv rows (seq n) (w n) := (f n).property
  have hi (n:Nat) := (canonical_states (rows := rows) (hseq n).1).1
  have hj (n:Nat) := (canonical_states (rows := rows) (hseq n).1).2
  have hwL (n:Nat) : widthOf (w n).left (canonicalRow rows (seq n).id).i ≤
      3*widthOf (w n).right (canonicalRow rows (seq n).id).j := by
    have h := (ratio_uniform (hseq n)).1
    have hp := widthOf_pos (H n).1 (hi n)
    rw [(H n).2.2.2.2.1] at h
    have h' := (le_div_iff₀ hp).mp h
    linarith
  have hwR (n:Nat) : widthOf (w n).right (canonicalRow rows (seq n).id).j ≤
      3*widthOf (w n).left (canonicalRow rows (seq n).id).i := by
    have h := (ratio_uniform (hseq n)).2
    have hp := widthOf_pos (H n).1 (hi n)
    rw [(H n).2.2.2.2.1] at h
    have h' := (div_le_iff₀ hp).mp h
    linarith
  obtain ⟨h1,h2⟩ := balanced_lengths (fun n => (w n).left) (fun n => (w n).right)
    (fun n => (canonicalRow rows (seq n).id).i) (fun n => (canonicalRow rows (seq n).id).j)
    (fun n => (H n).1) (fun n => (H n).2.1) hi hj htotal (by norm_num : (1:ℝ)≤3) hwL hwR
  exact ⟨w,rfl,H,fun n => (Classical.choose_spec (physical_grow_step (hseq n) (hstep n) (f n).property)).2.1,h1,h2⟩

theorem bud_root_physical_growth {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (hroot : rootRowCheck rows = true)
    {y : ℝ} (h1 : 4377195833022159576/1000000000000000000 ≤ y)
    (h2 : y ≤ 437739/100000) :
    ∃ x : ℝ, rootHeight x = y ∧ ∃ seq : Nat → Node, ∃ w : Nat → PairWords,
      seq 0 = ⟨1593,18/41,30/43,rootRatio,x⟩ ∧
      (∀ k, Admissible rows (seq k)) ∧ (∀ k, Rel rows (seq k) (seq (k+1))) ∧
      w 0 = ⟨leftRoot,rightRoot⟩ ∧ (∀ k, PairInv rows (seq k) (w k)) ∧
      (∀ k, PairRel rows (seq k) (seq (k+1)) (w k) (w (k+1))) ∧
      Tendsto (fun k => (w k).left.length) atTop atTop ∧
      Tendsto (fun k => (w k).right.length) atTop atTop := by
  obtain ⟨x,hx,seq,hseq,hs,hr⟩ := bud_root_infinite_rows hc hroot h1 h2
  have h0 : PairInv rows (seq 0) ⟨leftRoot,rightRoot⟩ := by rw [hseq]; exact root_pair_inv rows x
  obtain ⟨w,h0',hw,hpair,hl,hh⟩ := physical_growth hs hr h0
  exact ⟨x,hx,seq,w,hseq,hs,hr,h0',hw,hpair,hl,hh⟩

#print axioms bud_root_physical_growth
#print axioms physical_grow_step
#print axioms physical_growth
end Berstein.AdaptiveBudTraceCheck
