import HazelRankFirstBound
import HazelInfiniteWords

/-! The rank-selected donor and the actual physical word extension
must be the same witness. The ordinary geometric theorem previously
discarded the donor when choosing growing words independently.
This proof-only bridge retains it and explicitly tracks canonical swaps. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelZeroGrowthPilot Berstein.HazelPeriodPilot
open Filter

set_option maxHeartbeats 8000000

theorem bounded_physical_grow_step {rows : Array (List (Nat × Nat))}
    {r s : RankedNode} {w : PairWords} {d : TraceDonor} {q : ℝ} {k : Int}
    (hn : Admissible rows r.node) (h : BoundedRelAt rows r s d q k)
    (hw : PairInv rows r.node w) :
    ∃ v : PairWords, PairInv rows s.node v ∧ PairRel rows r.node s.node w v ∧
      v = (if k<0 then ⟨w.left++d.left,w.right++d.right⟩
        else ⟨w.right++d.right,w.left++d.left⟩) ∧
      totalLength w ≤ totalLength v ∧
      (totalLength w < totalLength v ∨ nodeRank rows s.node < nodeRank rows r.node) := by
  let row := canonicalRow rows r.node.id
  obtain ⟨ri,rj⟩ := canonical_states (rows := rows) hn.1
  obtain ⟨hl,hr,ha,hb,hRatio,hSign⟩ := hw
  obtain ⟨hg,_,hmID,hmA,hmB,hmR,hmX,_⟩ := h
  unfold GoodAt at hg
  obtain ⟨hdi,hdj,hk1,hk2,hL,hR,hgrow,_,_,_,_,_,_,_,hAffine⟩ := hg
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
  have hmID' : s.node.id = rowId k d.i d.j (actualParity row d) := hmID
  have hI : (canonicalRow rows s.node.id).i = if k<0 then d.i else d.j := by
    unfold canonicalRow
    simp only
    rw [hmID']
    exact H.2.1
  have hJ : (canonicalRow rows s.node.id).j = if k<0 then d.j else d.i := by
    unfold canonicalRow
    simp only
    rw [hmID']
    exact H.2.2.1
  have hra : wordImage wl.reverse 0 = wordImage d.left.reverse r.node.a := by
    simp only [wl,List.reverse_append,wordImage_append,ha]
  have hrb : wordImage wr.reverse 0 = wordImage d.right.reverse r.node.b := by
    simp only [wr,List.reverse_append,wordImage_append,hb]
  have hratio' :
      r.node.ratio * ((actualAxis row.j d.right d.j r.node.b).2-(actualAxis row.j d.right d.j r.node.b).1) /
        ((actualAxis row.i d.left d.i r.node.a).2-(actualAxis row.i d.left d.i r.node.a).1) =
      widthOf wr d.j / widthOf wl d.i := by
    rw [ha,hb,hRatio,← hlw,← hrw]
    change (widthOf w.right row.j/widthOf w.left row.i) *
       (widthOf wr d.j/widthOf w.right row.j)/(widthOf wl d.i/widthOf w.left row.i) = _
    have h1 : widthOf w.left row.i ≠ 0 := hposL.ne'
    have h2 : widthOf w.right row.j ≠ 0 := hposR.ne'
    have h3 : widthOf wl d.i ≠ 0 := hwposL.ne'
    field_simp [h1,h2,h3]
  change s.node.ratio = (if k<0 then r.node.ratio*((actualAxis row.j d.right d.j r.node.b).2-(actualAxis row.j d.right d.j r.node.b).1)/((actualAxis row.i d.left d.i r.node.a).2-(actualAxis row.i d.left d.i r.node.a).1) else 1/(r.node.ratio*((actualAxis row.j d.right d.j r.node.b).2-(actualAxis row.j d.right d.j r.node.b).1)/((actualAxis row.i d.left d.i r.node.a).2-(actualAxis row.i d.left d.i r.node.a).1))) at hmR
  have hSign' : (canonicalRow rows s.node.id).sign = decide ((v.left.length+v.right.length)%2=1) := by
    have hParity : s.node.id/419%2 = actualParity row d := by rw [hmID']; exact H.2.2.2.1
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

/-- The selected donor and bin from the bounded normalized path. -/
structure StepChoice where
  donor : TraceDonor
  q : ℝ
  bin : Int

noncomputable def boundedChoice {rows : Array (List (Nat × Nat))}
    {n m : RankedNode} (h : BoundedRel rows n m) :
    {c : StepChoice // BoundedRelAt rows n m c.donor c.q c.bin} :=
  Classical.choice (by
    obtain ⟨d,q,k,h⟩ := h
    exact ⟨⟨⟨d,q,k⟩,h⟩⟩)

/-- The physical words, exact choices and normalized ranks now form one
infinite path. Both physical lengths tend to infinity. -/
theorem bounded_physical_growth {rows : Array (List (Nat × Nat))}
    {seq : Nat → RankedNode} (hseq : ∀ n, Admissible rows (seq n).node)
    (hstep : ∀ n, BoundedRel rows (seq n) (seq (n+1)))
    {w0 : PairWords} (h0 : PairInv rows (seq 0).node w0) :
    ∃ (w : Nat → PairWords) (c : Nat → StepChoice),
      w 0 = w0 ∧ (∀ n, PairInv rows (seq n).node (w n)) ∧
      (∀ n, BoundedRelAt rows (seq n) (seq (n+1)) (c n).donor (c n).q (c n).bin ∧
        PairRel rows (seq n).node (seq (n+1)).node (w n) (w (n+1)) ∧
        w (n+1) = (if (c n).bin<0 then
          ⟨(w n).left++(c n).donor.left,(w n).right++(c n).donor.right⟩
          else ⟨(w n).right++(c n).donor.right,(w n).left++(c n).donor.left⟩)) ∧
      Tendsto (fun n => (w n).left.length) atTop atTop ∧
      Tendsto (fun n => (w n).right.length) atTop atTop := by
  classical
  let c (n : Nat) := boundedChoice (hstep n)
  let next (n : Nat) (p : {w : PairWords // PairInv rows (seq n).node w}) :
      {w : PairWords // PairInv rows (seq (n+1)).node w} :=
    ⟨Classical.choose (bounded_physical_grow_step (hseq n) (c n).property p.property),
      (Classical.choose_spec (bounded_physical_grow_step (hseq n) (c n).property p.property)).1⟩
  let f : (n : Nat) → {w : PairWords // PairInv rows (seq n).node w} :=
    Nat.rec ⟨w0,h0⟩ next
  let w : Nat → PairWords := fun n => (f n).val
  have hsteps (n : Nat) : totalLength (w n) ≤ totalLength (w (n+1)) ∧
      (totalLength (w n) < totalLength (w (n+1)) ∨
        nodeRank rows (seq (n+1)).node < nodeRank rows (seq n).node) :=
    (Classical.choose_spec
      (bounded_physical_grow_step (hseq n) (c n).property (f n).property)).2.2.2
  have htotal : Tendsto (fun n => totalLength (w n)) atTop atTop :=
    total_tendsto (fun n => totalLength (w n)) (fun n => nodeRank rows (seq n).node)
      (fun n => nodeRank_le rows (seq n).node) hsteps
  have H (n : Nat) : PairInv rows (seq n).node (w n) := (f n).property
  have hi (n:Nat) := (canonical_states (rows := rows) (hseq n).1).1
  have hj (n:Nat) := (canonical_states (rows := rows) (hseq n).1).2
  have hwL (n:Nat) : widthOf (w n).left (canonicalRow rows (seq n).node.id).i ≤
      12*widthOf (w n).right (canonicalRow rows (seq n).node.id).j := by
    have h := (ratio_uniform (hseq n)).1
    have hp := widthOf_pos (H n).1 (hi n)
    rw [(H n).2.2.2.2.1] at h
    have h' := (le_div_iff₀ hp).mp h
    linarith
  have hwR (n:Nat) : widthOf (w n).right (canonicalRow rows (seq n).node.id).j ≤
      12*widthOf (w n).left (canonicalRow rows (seq n).node.id).i := by
    have h := (ratio_uniform (hseq n)).2
    have hp := widthOf_pos (H n).1 (hi n)
    rw [(H n).2.2.2.2.1] at h
    have h' := (div_le_iff₀ hp).mp h
    linarith
  obtain ⟨h1,h2⟩ := balanced_lengths (fun n => (w n).left) (fun n => (w n).right)
    (fun n => (canonicalRow rows (seq n).node.id).i) (fun n => (canonicalRow rows (seq n).node.id).j)
    (fun n => (H n).1) (fun n => (H n).2.1) hi hj htotal (by norm_num : (1:ℝ)≤12) hwL hwR
  refine ⟨w,fun n => (c n).val,rfl,H,?_,h1,h2⟩
  intro n
  obtain ⟨_,hrel,hext,_,_⟩ :=
    Classical.choose_spec (bounded_physical_grow_step (hseq n) (c n).property (f n).property)
  exact ⟨(c n).property,hrel,hext⟩

/-- Track the true canonical swap rather than infer a permutation from
prefix equality (which can be ambiguous when arms agree). -/
def physicalFlip (c : Nat → StepChoice) : Nat → Bool
  | 0 => false
  | n+1 => xor (physicalFlip c n) (decide (0 ≤ (c n).bin))

def physicalPair (w : Nat → PairWords) (c : Nat → StepChoice) (n : Nat) : PairWords :=
  if physicalFlip c n then swapPair (w n) else w n

def physicalWords (d : TraceDonor) (flip : Bool) : PairWords :=
  if flip then ⟨d.right,d.left⟩ else ⟨d.left,d.right⟩

theorem true_physical_append {w : Nat → PairWords} {c : Nat → StepChoice}
    (h : ∀ n, w (n+1) = (if (c n).bin<0 then
      ⟨(w n).left++(c n).donor.left,(w n).right++(c n).donor.right⟩
      else ⟨(w n).right++(c n).donor.right,(w n).left++(c n).donor.left⟩))
    (n : Nat) :
    physicalPair w c (n+1) =
      ⟨(physicalPair w c n).left++(physicalWords (c n).donor (physicalFlip c n)).left,
        (physicalPair w c n).right++(physicalWords (c n).donor (physicalFlip c n)).right⟩ := by
  unfold physicalPair physicalWords
  rw [physicalFlip,h n]
  cases physicalFlip c n <;> by_cases hk : (c n).bin<0
  all_goals first | simp [hk,not_le_of_gt hk,swapPair,Bool.xor] | simp [hk,le_of_not_gt hk,swapPair,Bool.xor]

#print axioms bounded_physical_growth
#print axioms true_physical_append
#print axioms bounded_physical_grow_step
end Berstein.HazelRankPilot
