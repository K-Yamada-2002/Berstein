import HazelLongDonor

/-! Refine the numerical enclosures of the established exact quadratic
endpoints. The graph, actual endpoint values, shape/ratio chart, row
identity, and actual continued fractions are not altered. -/
namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudPacket (ends_encl reflect_bounds ratio_bounds)
open Berstein.AdaptiveBudCoverTree
open Berstein.AdaptiveWidthGeometry
open Berstein.ExactTailChart (Quad)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def fineQuadBox (q : Quad) : Bnd :=
  let a := q.a + q.b*q.sqrtLo
  let b := q.a + q.b*q.sqrtHi
  (min a b, max a b)

def fineLo (i : Nat) : Bnd := fineQuadBox sides[i]!.lo
def fineHi (i : Nat) : Bnd := fineQuadBox sides[i]!.hi

def fineDataCheck (i : Nat) : Bool :=
  sides[i]!.lo.enclCheck (fineLo i) &&
  sides[i]!.hi.enclCheck (fineHi i) &&
  decide (0 ≤ (fineLo i).1 ∧ 0 ≤ (fineHi i).1)

theorem fine_data_checked : (List.range 42).all fineDataCheck = true := by decide +kernel

theorem fine_data_enclosed {i : Nat} (hi : i < 42) :
    Encl (fineLo i) (exactLo i) ∧ Encl (fineHi i) (exactHi i) := by
  have H := List.all_eq_true.mp fine_data_checked i (List.mem_range.mpr hi)
  simp only [fineDataCheck, Bool.and_eq_true] at H
  exact ⟨Berstein.ExactTailChart.Quad.encl_sound _ _ H.1.1, Berstein.ExactTailChart.Quad.encl_sound _ _ H.1.2⟩

theorem fine_data_nonneg {i : Nat} (hi : i < 42) :
    0 ≤ (fineLo i).1 ∧ 0 ≤ (fineHi i).1 := by
  have H := List.all_eq_true.mp fine_data_checked i (List.mem_range.mpr hi)
  simp only [fineDataCheck, Bool.and_eq_true, decide_eq_true_eq] at H
  exact H.2

def fineChildBoxes (w : List Nat) (i : Nat) : Bnd × Bnd :=
  if w.length%2=0 then (HazelEntryGeometry.boxImage w (fineLo i),HazelEntryGeometry.boxImage w (fineHi i))
  else (HazelEntryGeometry.boxImage w (fineHi i),HazelEntryGeometry.boxImage w (fineLo i))

theorem fine_child_encl {w : List Nat} {i : Nat} (hw : ∀ d ∈ w, 0 < d) (hi : i < 42) :
    Encl (fineChildBoxes w i).1 (actualChild w (exactLo i) (exactHi i)).1 ∧
    Encl (fineChildBoxes w i).2 (actualChild w (exactLo i) (exactHi i)).2 := by
  obtain ⟨hl,hh⟩ := fine_data_enclosed hi
  obtain ⟨h0,h1⟩ := fine_data_nonneg hi
  have hL := HazelEntryGeometry.boxImage_sound w hl h0 hw
  have hH := HazelEntryGeometry.boxImage_sound w hh h1 hw
  by_cases hp : w.length%2=0
  · simpa [fineChildBoxes,actualChild,AdaptiveBudPacket.actualChild,AdaptiveHazelPacket.Encl,AdaptiveBudPacket.Encl,Berstein.ExactTailChart.Encl,hp] using And.intro hL hH
  · simpa [fineChildBoxes,actualChild,AdaptiveBudPacket.actualChild,AdaptiveHazelPacket.Encl,AdaptiveBudPacket.Encl,Berstein.ExactTailChart.Encl,hp] using And.intro hH hL

def fineAxisCheck (i : Nat) (w : List Nat) (j : Nat) : Bool :=
  let s := sides[i]!
  let (ub,vb) := fineChildBoxes w j
  0 ≤ (fineLo i).1 && (fineLo i).2 < (fineHi i).1 &&
  0 ≤ ub.1 && 0 ≤ vb.1 && ub.2 ≤ vb.1 && 0 ≤ s.shape.1

def fineAxisAt (i : Nat) (w : List Nat) (j : Nat) (shape : Bnd) : Seg × Seg × Bnd :=
  let (ub,vb) := fineChildBoxes w j
  let (a,b) := shape
  let low := extremeFlag i w j true
  let high := extremeFlag i w j false
  let seg (r:Rat) : Seg :=
    (if low then (0,0) else coord (fineLo i) (fineHi i) ub r,
      if high then (1,1) else coord (fineLo i) (fineHi i) vb r)
  let x0 := seg a
  let x1 := seg b
  (x0,x1,tighten x0 x1 (widthB (fineLo i) (fineHi i) ub vb a b))

theorem fineAxisAt_sound {i j : Nat} {w : List Nat} {r : ℝ} {shape : Bnd}
    (hi : i < 42) (hj : j < 42) (hl : legal i w j = true)
    (hc : fineAxisCheck i w j = true) (ha : 0 ≤ shape.1) (hr : Encl shape r)
    (hword : ∀ d ∈ w, 0 < d) :
    let (x0,x1,wb) := fineAxisAt i w j shape
    let x := actualAxis i w j r
    EndBounds x0 x1 x.1 x.2 ∧ Encl wb (x.2-x.1) := by
  let m := exactLo i
  let M := exactHi i
  let u := (actualChild w (exactLo j) (exactHi j)).1
  let v := (actualChild w (exactLo j) (exactHi j)).2
  let ub := (fineChildBoxes w j).1
  let vb := (fineChildBoxes w j).2
  obtain ⟨hm,hM⟩ := fine_data_enclosed hi
  obtain ⟨hml,hMh⟩ := fine_data_enclosed hj
  have hz := endpoint_order hj
  obtain ⟨hu,hv⟩ : Encl ub u ∧ Encl vb v := fine_child_encl hword hj
  have hU : m ≤ u ∧ u ≤ M := by
    unfold u m M actualChild AdaptiveBudPacket.actualChild
    split
    · exact legal_word_hull hi hl ⟨le_rfl,hz.2.1⟩
    · exact legal_word_hull hi hl ⟨hz.2.1,le_rfl⟩
  have hV : m ≤ v ∧ v ≤ M := by
    unfold v m M actualChild AdaptiveBudPacket.actualChild
    split
    · exact legal_word_hull hi hl ⟨hz.2.1,le_rfl⟩
    · exact legal_word_hull hi hl ⟨le_rfl,hz.2.1⟩
  unfold fineAxisCheck at hc
  simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
  obtain ⟨⟨⟨⟨⟨hm0,hgap⟩,hu0⟩,hv0⟩,hvgap⟩,_⟩ := hc
  have hgap' : ((fineChildBoxes w j).1.2:ℝ) ≤ (fineChildBoxes w j).2.1 := by exact_mod_cast hvgap
  have huv : u ≤ v := hu.2.trans (hgap'.trans hv.1)
  have he := ends_encl hm hM hu hv hm0 hu0 hv0 hgap hU.1 huv hV.2 ha hr.1 hr.2
  have hw := width_encl hm hM hu hv hm0 hu0 hv0 hgap hvgap hU.1 huv hV.2 ha hr.1 hr.2
  have hr0 : 0 ≤ r := (show (0:ℝ) ≤ shape.1 by exact_mod_cast ha).trans hr.1
  have hgapR : ((fineLo i).2:ℝ) < (fineHi i).1 := by exact_mod_cast hgap
  have hgapM : m < M := hm.2.trans_lt (hgapR.trans_le hM.1)
  have hM0 := (endpoint_order hi).1.trans (endpoint_order hi).2.1
  have hh0 : extremeFlag i w j true = true → AdaptiveWidthGeometry.coord m M r u = 0 := by
    intro h
    have H : u=m := by simpa [u,m,endpoint,ExactTailChart.endpoint] using extremeFlag_value hi h
    rw [H,coord_at_min]
  have hh1 : extremeFlag i w j false = true → AdaptiveWidthGeometry.coord m M r v = 1 := by
    intro h
    have H : v=M := by simpa [v,M,endpoint,ExactTailChart.endpoint] using extremeFlag_value hi h
    rw [H,coord_at_max hgapM hM0 hr0]
  have hends : EndBounds (fineAxisAt i w j shape).1 (fineAxisAt i w j shape).2.1
      (AdaptiveWidthGeometry.coord m M r u) (AdaptiveWidthGeometry.coord m M r v) := by
    unfold fineAxisAt
    unfold EndBounds AdaptiveBudPacket.EndBounds
    by_cases h1 : extremeFlag i w j true = true
    · by_cases h2 : extremeFlag i w j false = true
      · simp [h1,h2,hh0 h1,hh1 h2]
      · simp only [h1,h2,Bool.false_eq_true,if_true,if_false,hh0 h1,Rat.cast_zero]
        exact ⟨le_rfl,le_rfl,he.2.2.1,he.2.2.2⟩
    · by_cases h2 : extremeFlag i w j false = true
      · simp only [h1,h2,Bool.false_eq_true,if_true,if_false,hh1 h2,Rat.cast_one]
        exact ⟨he.1,he.2.1,le_rfl,le_rfl⟩
      · simp only [h1,h2,Bool.false_eq_true,if_false]
        exact he
  refine ⟨hends,?_⟩
  exact tight_sound hends hw

#print axioms fineAxisAt_sound
end Berstein.AdaptiveHazelTraceCheck
