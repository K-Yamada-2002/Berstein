import AdaptiveBudOrientation

namespace Berstein.AdaptiveBudTraceCheck
open Berstein.AdaptiveBudPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.AdaptiveWidthGeometry

noncomputable def physicalHull (w : List Nat) (i : Nat) : ℝ × ℝ :=
  (wordImage w (exactLo i),wordImage w (exactHi i))

noncomputable def physicalHeight (rows : Array (List (Nat × Nat))) (n : Node) (w : PairWords) :=
  let row := canonicalRow rows n.id
  3+orientedTotal (physicalHull w.left row.i) (physicalHull w.right row.j) row.sign n.x

theorem span_sign {w : List Nat} {i : Nat} (hw : goodDigits w) (hi : i < 15) :
    (physicalHull w i).2-(physicalHull w i).1 =
      (if w.length%2=0 then widthOf w i else -widthOf w i) := by
  have h := endpoint_order hi
  have hd : (0:ℝ) < (wordMat w).d := by exact_mod_cast mat_den_pos hw
  have hc : (0:ℝ) ≤ (wordMat w).c := by positivity
  have hL0 := h.1
  have hH0 := h.1.trans h.2.1
  have hg : 0 ≤ exactHi i-exactLo i := sub_nonneg.mpr h.2.1
  have hp : 0 < ((wordMat w).c*exactLo i+(wordMat w).d)*((wordMat w).c*exactHi i+(wordMat w).d) := by positivity
  have he := word_difference hw hL0 hH0
  unfold physicalHull widthOf
  by_cases heven : w.length%2=0
  · have hpow : (-1:ℝ)^w.length=1 := by
      rw [show w.length=2*(w.length/2) by omega,pow_mul]; norm_num
    have hn : 0 ≤ wordImage w (exactHi i)-wordImage w (exactLo i) := by
      rw [he,hpow]
      positivity
    rw [if_pos heven,abs_of_nonneg hn]
  · have hpow : (-1:ℝ)^w.length=(-1) := by
      rw [show w.length=2*(w.length/2)+1 by omega,pow_succ,pow_mul]; norm_num
    have hn : wordImage w (exactHi i)-wordImage w (exactLo i) ≤ 0 := by
      rw [he,hpow]
      exact div_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg (by norm_num) hg) hp.le
    rw [if_neg heven,abs_of_nonpos hn,neg_neg]

theorem relative_span {rows : Array (List (Nat × Nat))} {n : Node} {w : PairWords}
    (hn : Admissible rows n) (hw : PairInv rows n w) :
    let row := canonicalRow rows n.id
    let L := physicalHull w.left row.i
    let R := physicalHull w.right row.j
    R.2-R.1 = (if row.sign then -n.ratio else n.ratio)*(L.2-L.1) := by
  let row := canonicalRow rows n.id
  obtain ⟨hi,hj⟩ := canonical_states (rows := rows) hn.1
  obtain ⟨hl,hr,_,_,hRatio,hSign⟩ := hw
  have h0 := widthOf_pos hl hi
  have h1 := span_sign hl hi
  have h2 := span_sign hr hj
  dsimp only
  rw [h1,h2,hRatio,hSign]
  by_cases hL : w.left.length%2=0 <;> by_cases hR : w.right.length%2=0
  all_goals
    first
    | have hs : (w.left.length+w.right.length)%2=0 := by omega
      simp only [hL,hR,hs,if_true,if_false,zero_ne_one,decide_false,Bool.false_eq_true]
      field_simp [h0.ne'] <;> ring
    | have hs : (w.left.length+w.right.length)%2=1 := by omega
      simp only [hL,hR,hs,if_true,if_false,decide_true]
      field_simp [h0.ne'] <;> ring

theorem child_endpoints {w v : List Nat} {i j : Nat}
    (hi : i < 15) (hj : j < 15) (hw : goodDigits w) (hl : legal i v j = true) :
    let p := actualAxis exactData i v j (wordImage w.reverse 0)
    physicalHull (w++v) j = subEndpoints (physicalHull w i) p.1 p.2 (v.length%2=1) := by
  have h := endpoint_order hi
  have h' := endpoint_order hj
  have hMin := legal_word_hull hi hl (x := exactLo j) ⟨le_rfl,h'.2.1⟩
  have hMax := legal_word_hull hi hl (x := exactHi j) ⟨h'.2.1,le_rfl⟩
  have hgap : exactLo i < exactHi i := by linarith [uniform_state_gap i hi]
  have hnon := word_diff_nonzero hw h.1 hgap
  have H1 := normalized_word hw h.1 hMin.1 hMin.2 hgap
  have H2 := normalized_word hw h.1 hMax.1 hMax.2 hgap
  have e1 := (div_eq_iff hnon).mp H1
  have e2 := (div_eq_iff hnon).mp H2
  unfold physicalHull subEndpoints actualAxis actualChild exactData
  simp only [wordImage_append]
  by_cases he : v.length%2=0
  · have ho : ¬ v.length%2=1 := by omega
    simp [he,ho]
    constructor
    · rw [mul_comm (wordImage w (exactHi i)-wordImage w (exactLo i)), ← e1]; ring
    · rw [mul_comm (wordImage w (exactHi i)-wordImage w (exactLo i)), ← e2]; ring
  · have ho : v.length%2=1 := by omega
    simp [he,ho]
    constructor
    · rw [mul_comm (wordImage w (exactHi i)-wordImage w (exactLo i)), ← e1]; ring
    · rw [mul_comm (wordImage w (exactHi i)-wordImage w (exactLo i)), ← e2]; ring

theorem parity_formula (row : RowData) (d : TraceDonor) :
    decide (actualParity row d=1) = parityAfter row.sign (d.left.length%2=1) (d.right.length%2=1) := by
  unfold actualParity parityAfter
  cases h : row.sign <;> by_cases hl : d.left.length%2=1 <;> by_cases hr : d.right.length%2=1 <;>
    simp [h,hl,hr,Bool.xor] <;> omega

theorem flip_formula (row : RowData) (d : TraceDonor) (k : Int) :
    actualFlip row d k = flipAfter row.sign (d.left.length%2=1) (d.right.length%2=1) (decide (0≤k)) := by
  unfold actualFlip flipAfter
  rw [← parity_formula]
  by_cases hl : d.left.length%2=1 <;> by_cases hp : actualParity row d=1 <;> by_cases hk : 0≤k <;>
    simp [hl,hp,hk,Bool.xor] <;> omega

theorem physical_step_height {rows : Array (List (Nat × Nat))} {n m : Node} {w v : PairWords}
    (hn : Admissible rows n) (hw : PairInv rows n w) (h : PairRel rows n m w v) :
    physicalHeight rows n w = physicalHeight rows m v := by
  let row := canonicalRow rows n.id
  obtain ⟨hi,hj⟩ := canonical_states (rows := rows) hn.1
  have hspan := relative_span hn hw
  obtain ⟨hWL,hWR,ha,hb,_,_⟩ := hw
  unfold PairRel at h
  obtain ⟨d,q,k,hdi,hdj,hk1,hk2,hL,hR,hg,hmID,_,_,_,hmX,hAffine,hv⟩ := h
  have hS := rowId_structure hdi hdj (actualParity_lt row d) ⟨hk1,hk2⟩
  dsimp only at hS
  have hI : (canonicalRow rows m.id).i = if k<0 then d.i else d.j := by
    unfold canonicalRow
    simp only
    rw [hmID]
    exact hS.2.1
  have hJ : (canonicalRow rows m.id).j = if k<0 then d.j else d.i := by
    unfold canonicalRow
    simp only
    rw [hmID]
    exact hS.2.2.1
  have hSign : (canonicalRow rows m.id).sign = parityAfter row.sign (d.left.length%2=1) (d.right.length%2=1) := by
    unfold canonicalRow
    simp only
    rw [hmID]
    unfold childId
    rw [hS.2.2.2.1]
    exact parity_formula row d
  have h1 := child_endpoints hi hdi hWL hL
  have h2 := child_endpoints hj hdj hWR hR
  dsimp only at h1 h2
  rw [← ha] at h1
  rw [← hb] at h2
  have H := orientation_preserves row.sign (d.left.length%2=1) (d.right.length%2=1) (decide (0≤k))
    (hr := (show 0≤n.ratio from (by linarith [(ratio_uniform hn).1])))
    (q := q)
    (u := (actualAxis exactData row.i d.left d.i n.a).1)
    (v := (actualAxis exactData row.i d.left d.i n.a).2)
    (u' := (actualAxis exactData row.j d.right d.j n.b).1)
    (v' := (actualAxis exactData row.j d.right d.j n.b).2)
    hspan
  dsimp only at H
  rw [hAffine] at H
  rw [← flip_formula row d k,← hmX,← hSign,← h1,← h2] at H
  unfold physicalHeight
  dsimp only
  rw [hv,hI,hJ]
  by_cases hk : k<0
  · have hk' : ¬ 0≤k := by omega
    simp only [hk,hk',if_true,if_false,decide_false,Bool.false_eq_true] at H ⊢
    rw [H]
  · have hk' : 0≤k := by omega
    simp only [hk,hk',if_true,if_false,decide_true] at H ⊢
    rw [H]

theorem root_physical_height (rows : Array (List (Nat × Nat))) (x : ℝ) :
    physicalHeight rows ⟨1593,18/41,30/43,rootRatio,x⟩ ⟨leftRoot,rightRoot⟩ = rootHeight x := by
  unfold physicalHeight orientedTotal
  have hI : (canonicalRow rows 1593).i=3 := by norm_num [canonicalRow]
  have hJ : (canonicalRow rows 1593).j=4 := by norm_num [canonicalRow]
  have hS : (canonicalRow rows 1593).sign=true := by norm_num [canonicalRow]
  dsimp only
  rw [hI,hJ,hS]
  simp only [if_true]
  unfold rootHeight rootLeft rootRight actualChild physicalHull
  simp [leftRoot,rightRoot]
  ring

theorem bud_root_height_preserved {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (hroot : rootRowCheck rows = true)
    {y : ℝ} (h1 : 4377195833022159576/1000000000000000000 ≤ y)
    (h2 : y ≤ 437739/100000) :
    ∃ seq : Nat → Node, ∃ w : Nat → PairWords,
      (seq 0).id = 1593 ∧ (∀ k, Admissible rows (seq k)) ∧ (∀ k, PairInv rows (seq k) (w k)) ∧
      (∀ k, PairRel rows (seq k) (seq (k+1)) (w k) (w (k+1))) ∧
      w 0 = ⟨leftRoot,rightRoot⟩ ∧ (∀ k, physicalHeight rows (seq k) (w k) = y) ∧
      Filter.Tendsto (fun k => (w k).left.length) Filter.atTop Filter.atTop ∧
      Filter.Tendsto (fun k => (w k).right.length) Filter.atTop Filter.atTop := by
  obtain ⟨x,hx,seq,w,hseq,hs,hr,h0,hw,hpair,hl,hh⟩ := bud_root_physical_growth hc hroot h1 h2
  have H (k : Nat) : physicalHeight rows (seq k) (w k) = y := by
    induction k with
    | zero => rw [hseq,h0,root_physical_height,hx]
    | succ k ih => rw [← physical_step_height (hs k) (hw k) (hpair k),ih]
  exact ⟨seq,w,by rw [hseq],hs,hw,hpair,h0,H,hl,hh⟩

#print axioms bud_root_height_preserved
#print axioms relative_span
#print axioms child_endpoints
#print axioms physical_step_height
end Berstein.AdaptiveBudTraceCheck
