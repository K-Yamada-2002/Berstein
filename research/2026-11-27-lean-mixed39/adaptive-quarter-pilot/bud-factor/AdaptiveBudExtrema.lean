import AdaptiveBudSound
import Mathlib.Analysis.Real.Sqrt

namespace Berstein.AdaptiveBudPacket
open Berstein.AdaptiveWidthGeometry

noncomputable def exactLo (i : Nat) : ℝ := match i with
  | 0 => (-82/127) + (0)*Real.sqrt 10 + (3/127)*Real.sqrt 1495
  | 1 => (-1) + (2/5)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 2 => (-65/142) + (0)*Real.sqrt 10 + (3/142)*Real.sqrt 1495
  | 3 => (-1) + (2/5)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 4 => (-77/142) + (0)*Real.sqrt 10 + (3/142)*Real.sqrt 1495
  | 5 => (-1) + (2/5)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 6 => (-45/127) + (0)*Real.sqrt 10 + (3/127)*Real.sqrt 1495
  | 7 => (-1) + (2/5)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 8 => (-1/2) + (1/4)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 9 => (-1) + (2/5)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 10 => (-82/127) + (0)*Real.sqrt 10 + (3/127)*Real.sqrt 1495
  | 11 => (-1) + (2/5)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 12 => (-1) + (2/5)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 13 => (-77/142) + (0)*Real.sqrt 10 + (3/142)*Real.sqrt 1495
  | 14 => (-1/2) + (1/4)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | _ => 0
noncomputable def exactHi (i : Nat) : ℝ := match i with
  | 0 => (-1/2) + (0)*Real.sqrt 10 + (1/30)*Real.sqrt 1495
  | 1 => (-77/53) + (0)*Real.sqrt 10 + (3/53)*Real.sqrt 1495
  | 2 => (-1/2) + (0)*Real.sqrt 10 + (1/30)*Real.sqrt 1495
  | 3 => (-1) + (0)*Real.sqrt 10 + (3/65)*Real.sqrt 1495
  | 4 => (-1/2) + (0)*Real.sqrt 10 + (1/30)*Real.sqrt 1495
  | 5 => (-82/53) + (0)*Real.sqrt 10 + (3/53)*Real.sqrt 1495
  | 6 => (-1/2) + (0)*Real.sqrt 10 + (1/30)*Real.sqrt 1495
  | 7 => (-4/3) + (2/3)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 8 => (-1/2) + (0)*Real.sqrt 10 + (1/30)*Real.sqrt 1495
  | 9 => (-5/3) + (2/3)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 10 => (-5/3) + (2/3)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 11 => (-5/3) + (2/3)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 12 => (-5/3) + (2/3)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 13 => (-5/3) + (2/3)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | 14 => (-5/3) + (2/3)*Real.sqrt 10 + (0)*Real.sqrt 1495
  | _ => 0
noncomputable def exactData : TailData := ⟨exactLo,exactHi⟩
theorem sqrt10_bounds : (316227766016837933199/100000000000000000000 : ℝ) ≤ Real.sqrt 10 ∧ Real.sqrt 10 ≤ 316227766016837933200/100000000000000000000 := by
  have hs := Real.sq_sqrt (show (0 : ℝ) ≤ 10 by norm_num)
  have hp := Real.sqrt_nonneg 10
  constructor
  · by_contra! h
    have hp2 := mul_pos (sub_pos.mpr h) (show 0 < 316227766016837933199/100000000000000000000 + Real.sqrt 10 by positivity)
    nlinarith
  · by_contra! h
    have hp2 := mul_pos (sub_pos.mpr h) (show 0 < Real.sqrt 10 + 316227766016837933200/100000000000000000000 by positivity)
    nlinarith

theorem sqrt1495_bounds : (3866522985836240958528/100000000000000000000 : ℝ) ≤ Real.sqrt 1495 ∧ Real.sqrt 1495 ≤ 3866522985836240958529/100000000000000000000 := by
  have hs := Real.sq_sqrt (show (0 : ℝ) ≤ 1495 by norm_num)
  have hp := Real.sqrt_nonneg 1495
  constructor
  · by_contra! h
    have hp2 := mul_pos (sub_pos.mpr h) (show 0 < 3866522985836240958528/100000000000000000000 + Real.sqrt 1495 by positivity)
    nlinarith
  · by_contra! h
    have hp2 := mul_pos (sub_pos.mpr h) (show 0 < Real.sqrt 1495 + 3866522985836240958529/100000000000000000000 by positivity)
    nlinarith

theorem exact_data_enclosed : ChartExtrema exactData := by
  intro i hi
  have h1 := sqrt10_bounds
  have h2 := sqrt1495_bounds
  have H : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 ∨ i = 5 ∨ i = 6 ∨ i = 7 ∨ i = 8 ∨ i = 9 ∨ i = 10 ∨ i = 11 ∨ i = 12 ∨ i = 13 ∨ i = 14 := by omega
  rcases H with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  all_goals
    norm_num [exactData,exactLo,exactHi,Encl,sides,B,Q] <;>
      constructor <;> constructor <;> linarith [h1.1,h1.2,h2.1,h2.2]

theorem legalHull_enclosed {i j : Nat} {w : List Nat}
    (hi : i < 15) (hj : j < 15)
    (h0 : 0 ≤ sides[j]!.m.1 ∧ 0 ≤ sides[j]!.M.1)
    (hw : ∀ d ∈ w, 0 < d)
    (hgap : (childBoxes w j).1.2 ≤ (childBoxes w j).2.1)
    (hl : sides[i]!.m.2 ≤ (childBoxes w j).1.1 ∨
      exactData.lo i = (actualChild w (exactData.lo j) (exactData.hi j)).1)
    (hh : (childBoxes w j).2.2 ≤ sides[i]!.M.1 ∨
      (actualChild w (exactData.lo j) (exactData.hi j)).2 = exactData.hi i) :
    LegalHull exactData i w j := by
  obtain ⟨hm,hM⟩ := exact_data_enclosed i hi
  obtain ⟨hml,hMh⟩ := exact_data_enclosed j hj
  obtain ⟨hu,hv⟩ := actual_child_encl hml hMh h0.1 h0.2 hw
  have hg' : ((childBoxes w j).1.2 : ℝ) ≤ (childBoxes w j).2.1 := by exact_mod_cast hgap
  refine ⟨?_, hu.2.trans (hg'.trans hv.1), ?_⟩
  · rcases hl with hl|hl
    · have hl' : (sides[i]!.m.2 : ℝ) ≤ (childBoxes w j).1.1 := by exact_mod_cast hl
      exact hm.2.trans (hl'.trans hu.1)
    · exact hl.le
  · rcases hh with hh|hh
    · have hh' : ((childBoxes w j).2.2 : ℝ) ≤ sides[i]!.M.1 := by exact_mod_cast hh
      exact hv.2.trans (hh'.trans hM.1)
    · exact hh.le

theorem exact_0_to_4 : (actualChild [1] (exactData.lo 0) (exactData.hi 0)).2 =
    exactData.hi 4 := by
  have h := sqrt1495_bounds
  have hs := Real.sq_sqrt (show (0 : ℝ) ≤ 1495 by norm_num)
  norm_num [actualChild,wordImage,exactData,exactLo,exactHi]
  rw [← one_div]
  apply (div_eq_iff (by linarith [h.1])).2
  nlinarith

theorem exact_4_to_3 : (actualChild [1] (exactData.lo 4) (exactData.hi 4)).2 =
    exactData.hi 3 := by
  have h := sqrt1495_bounds
  have hs := Real.sq_sqrt (show (0 : ℝ) ≤ 1495 by norm_num)
  norm_num [actualChild,wordImage,exactData,exactLo,exactHi]
  rw [← one_div]
  apply (div_eq_iff (by linarith [h.1])).2
  nlinarith

theorem actual_hulls : ∀ d ∈ donors,
    LegalHull exactData 3 d.left d.i ∧ LegalHull exactData 4 d.right d.j := by
  intro d hd
  simp only [donors, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl|rfl|rfl|rfl
  all_goals constructor
  all_goals
    apply legalHull_enclosed (by decide) (by decide) (by decide +kernel)
    · simp
    · decide +kernel
    · first | exact Or.inl (by decide +kernel) | exact Or.inr rfl
    · first | exact Or.inl (by decide +kernel) | exact Or.inr rfl |
        exact Or.inr exact_0_to_4 | exact Or.inr exact_4_to_3

/-- Explicit quadratic endpoints satisfy the geometric one-step cover.
This theorem does not yet identify them with the actual infinite-tail
extrema of the forbidden-word shift. -/
theorem bud1593_exact_cover {a b r x : ℝ}
    (ha : Encl sides[3]!.shape a) (hb : Encl sides[4]!.shape b)
    (hlr : (ratioLow : ℝ) ≤ r) (hrh : r ≤ (ratioHigh : ℝ))
    (hx : (2/36 ≤ x ∧ x ≤ 33/36) ∨ (34/36 ≤ x ∧ x ≤ 35/36)) :
    ∃ d ∈ donors,
      let y := actualAxis exactData 3 d.left d.i a
      let t := actualAxis exactData 4 d.right d.j b
      (cut d.first : ℝ) < r*(t.2-t.1)/(y.2-y.1) ∧
      r*(t.2-t.1)/(y.2-y.1) < (cut (d.last+1) : ℝ) ∧
      (List.range (d.last-d.first+1).toNat).all (fun k => rowCheck d (d.first+k)) = true ∧
      0 < d.left.length+d.right.length ∧
      AdaptiveWidth.mix (realKnot y.1 y.2 d.band.1) (realKnot (1-t.2) (1-t.1) d.band.1) r ≤ x ∧
      x ≤ AdaptiveWidth.mix (realKnot y.1 y.2 d.band.2) (realKnot (1-t.2) (1-t.1) d.band.2) r :=
  bud1593_geometric_cover exact_data_enclosed ha hb actual_hulls hlr hrh hx

#print axioms bud1593_exact_cover
#print axioms actual_hulls
#print axioms exact_data_enclosed
end Berstein.AdaptiveBudPacket
