import SemanticAtlas

namespace Berstein.SemanticAtlas
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.GuardCases
open Berstein.PeriodicLabels Berstein.TernaryGraphLift Berstein.SuffixTransport
open Berstein.ActualShape Berstein.TagPolynomial Berstein.DirectChart
variable {I : Input} {D : Atlas} {p : Profile}

def WellWord (I : Input) (D : Atlas) (p : Profile) (i : Nat) (w : Word) : Prop :=
  (∀ d ∈ w, d.val ≤ 3) ∧ Avoids p (w.map Subtype.val) ∧
  Summary p (desc D i).suffix (w.map Subtype.val) ∧
  (side I i).parity = decide (w.length%2=1) ∧ (desc D i).shape.mem (denominatorRatio w) ∧ i < I.states

theorem sign_eq (n : Nat) : (-1 : ℝ)^n = if n%2=1 then -1 else 1 := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [pow_succ,ih]
    by_cases h : n%2=1
    · have h' : ¬ (n+1)%2=1 := by omega
      simp [h,h']
    · have h' : (n+1)%2=1 := by omega
      simp [h,h']

structure SideFacts (I : Input) (D : Atlas) (i : Nat) : Prop where
  header : let F := side I i; let E := move I i 0; let S := desc D i
    F.anchor < F.tails.size ∧ E.lowerId = F.anchor ∧ E.upperId < F.tails.size ∧
    E.state = (i : Int) ∧ F.transitions.size = I.extensions ∧ S.idx.size = F.tails.size ∧ 0 ≤ F.shape.lo
  shape : 0 ≤ (desc D i).shape.lo ∧ (desc D i).shape.lo ≤ (desc D i).shape.hi ∧ (desc D i).shape.hi ≤ 1
  shapeOuter : (side I i).shape.lo ≤ (desc D i).shape.lo ∧
    (desc D i).shape.hi ≤ (side I i).shape.hi
  order : let X := lbox D (idx D i (move I i 0).lowerId)
    let Y := lbox D (idx D i (move I i 0).upperId)
    if (side I i).parity then Y.hi ≤ X.lo else X.hi ≤ Y.lo
  raw : ∀ j < (side I i).tails.size, checkRaw I D i j = true

theorem Good.side_facts (G : Good I D p) (i : ℕ) (h : i < I.states) : SideFacts I D i := by
  have Q := G.sides i h
  simp only [checkSide,validTail,qSub,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range] at Q
  obtain ⟨⟨⟨⟨hd,hs⟩,ho⟩,hc⟩,hr⟩ := Q
  refine ⟨hd,hs,ho,?_,hr⟩
  split <;> rename_i k
  · exact of_decide_eq_true (by simpa only [k,if_true] using hc)
  · exact of_decide_eq_true (by simpa [k] using hc)

theorem Good.label_facts (G : Good I D p) (j : Nat) (h : j < D.labels.size) :
    (label D j).per ≠ [] ∧ 0 ≤ (lbox D j).lo ∧ (lbox D j).mem (val (label D j)) := by
  have H := G.labels j h
  simp only [checkLabel,allDigits,validTail,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] at H
  obtain ⟨⟨⟨⟨hp,hq⟩,hne⟩,hm⟩,eq⟩ := H
  exact ⟨by intro e; simp [e] at hne,hm.1,eq ▸ encloseLabel_sound _ _ hp hq⟩

theorem Good.raw_facts (G : Good I D p) (i : ℕ) (hi : i < I.states) (j : ℕ)
    (hj : j < (side I i).tails.size) :
    (label D (idx D i j)).per ≠ [] ∧
    0 ≤ (lbox D (idx D i j)).lo ∧
    (lbox D (idx D i j)).mem (val (label D (idx D i j))) ∧
    ((side I i).tails[j]?.getD default).mem (val (label D (idx D i j))) := by
  have Q := (G.side_facts i hi).raw j hj
  simp only [checkRaw,qSub,Bool.and_eq_true,decide_eq_true_eq] at Q
  obtain ⟨a,b,c⟩ := G.label_facts _ Q.1
  exact ⟨a,b,c,(Rat.cast_le.mpr Q.2.1).trans c.1,c.2.trans (Rat.cast_le.mpr Q.2.2)⟩

noncomputable def Good.model (G : Good I D p) : Model I p where
  raw := fun i j => val (label D (idx D i j))
  ext := ext D
  ok := WellWord I D p
  cuts := fun k => cutQ I k
  tags := fun k => ((tag D k).getD default).factor
  cutMem := by
    intro k hk
    have C := G.cuts k hk
    simp only [checkCut,decide_eq_true_eq] at C
    exact ⟨Rat.cast_le.mpr C.1,Rat.cast_le.mpr C.2.1⟩
  cutUnit := by
    intro k hk
    have C := G.cuts k hk
    simp only [checkCut,decide_eq_true_eq] at C
    refine ⟨?_,Rat.cast_le.mpr C.2.2.2⟩
    have hc := Rat.cast_le (K := ℝ) |>.mpr C.2.2.1
    simpa using hc
  bandUnit := by
    intro j hj
    have C := G.bands j hj
    simp only [checkBand,decide_eq_true_eq] at C
    exact ⟨C.1,C.2.2⟩
  wordDigit := fun i w h => h.1
  wordLegal := fun i w h => h.2.1
  rawMem := fun i hi j hj => (G.raw_facts i hi j hj).2.2.2
  rawUnit := fun _ _ => val_unit _
  shape := by
    intro i w h
    obtain ⟨_,_,_,_,hs,hi⟩ := h
    have H := (G.side_facts i hi).shapeOuter
    exact ⟨(Rat.cast_le.mpr H.1).trans hs.1,hs.2.trans (Rat.cast_le.mpr H.2)⟩
  shape0 := fun i hi => (G.side_facts i hi).header.2.2.2.2.2.2
  parity := by
    intro i w h
    have e := h.2.2.2.1
    rw [sign_eq,e]
    by_cases z : w.length % 2 = 1 <;> simp [z]
  anchorIdx := fun i hi => (G.side_facts i hi).header.1
  emptyIdx := fun i hi => (G.side_facts i hi).header.2.1
  ordered := by
    intro i w h
    obtain ⟨_,_,_,hpar,_,hi⟩ := h
    let L := val (label D (idx D i (move I i 0).lowerId))
    let R := val (label D (idx D i (move I i 0).upperId))
    have sf := G.side_facts i hi
    have hlo : (move I i 0).lowerId < (side I i).tails.size := by
      rw [sf.header.2.1]; exact sf.header.1
    have A := (G.raw_facts i hi _ hlo).2.2.1
    have B := (G.raw_facts i hi _ sf.header.2.2.1).2.2.1
    have X : 0 ≤ L := (val_unit _).1
    have Y : 0 ≤ R := (val_unit _).1
    have C : (0 : ℝ) < (mobiusCoeffs w).C := by exact_mod_cast mobius_C_pos w
    have E := Normalization.tailMap_sub w X Y
    have den : 0 < (((mobiusCoeffs w).C : ℝ)+(mobiusCoeffs w).D*L) *
        (((mobiusCoeffs w).C : ℝ)+(mobiusCoeffs w).D*R) := by positivity
    change tailMap w L ≤ tailMap w R
    apply sub_nonpos.mp
    rw [E,sign_eq]
    have order := sf.order
    by_cases parity : w.length%2=1
    · have hP : (side I i).parity = true := by simp [hpar,parity]
      rw [if_pos parity]
      have lt : R ≤ L := B.2.trans ((Rat.cast_le.mpr (by simpa [hP] using order)).trans A.1)
      exact div_nonpos_of_nonpos_of_nonneg (by linarith) den.le
    · have hP : (side I i).parity = false := by simp [hpar,parity]
      rw [if_neg parity]
      have lt : L ≤ R := A.2.trans ((Rat.cast_le.mpr (by simpa [hP] using order)).trans B.1)
      exact div_nonpos_of_nonpos_of_nonneg (by linarith) den.le
  progress := by
    intro j hj
    have C := G.pairs j hj
    simp only [checkPair,decide_eq_true_eq] at C
    exact C.2.2

#print axioms Good.model
end Berstein.SemanticAtlas
