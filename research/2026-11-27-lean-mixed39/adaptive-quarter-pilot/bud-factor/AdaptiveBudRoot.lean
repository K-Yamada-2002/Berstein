import AdaptiveBudLanguage

namespace Berstein.AdaptiveBudPacket
open Berstein.AdaptiveWidthGeometry

def leftRoot : List Nat := [1,1,1,1,3,2]
def rightRoot : List Nat := [1,3,3,2,1]

theorem root_walks : walk 0 leftRoot = some 3 ∧ walk 0 rightRoot = some 4 := by decide +kernel

theorem root_shapes : Encl sides[3]!.shape (18/41) ∧ Encl sides[4]!.shape (30/43) := by
  constructor <;> norm_num [Encl,sides,B,Q]

noncomputable def rootLeft := actualChild leftRoot (exactLo 3) (exactHi 3)
noncomputable def rootRight := actualChild rightRoot (exactLo 4) (exactHi 4)
noncomputable def rootRatio := (rootRight.2-rootRight.1)/(rootLeft.2-rootLeft.1)
def leftBoxes := childBoxes leftRoot 3
def rightBoxes := childBoxes rightRoot 4
def leftWidth := sub leftBoxes.2 leftBoxes.1
def rightWidth := sub rightBoxes.2 rightBoxes.1

theorem root_extrema_enclosed :
    Encl leftBoxes.1 rootLeft.1 ∧ Encl leftBoxes.2 rootLeft.2 ∧
    Encl rightBoxes.1 rootRight.1 ∧ Encl rightBoxes.2 rootRight.2 := by
  exact ⟨(actual_child_encl (exact_data_enclosed 3 (by decide)).1
    (exact_data_enclosed 3 (by decide)).2 (by decide +kernel) (by decide +kernel) (by simp [leftRoot])).1,
    (actual_child_encl (exact_data_enclosed 3 (by decide)).1
    (exact_data_enclosed 3 (by decide)).2 (by decide +kernel) (by decide +kernel) (by simp [leftRoot])).2,
    (actual_child_encl (exact_data_enclosed 4 (by decide)).1
    (exact_data_enclosed 4 (by decide)).2 (by decide +kernel) (by decide +kernel) (by simp [rightRoot])).1,
    (actual_child_encl (exact_data_enclosed 4 (by decide)).1
    (exact_data_enclosed 4 (by decide)).2 (by decide +kernel) (by decide +kernel) (by simp [rightRoot])).2⟩

theorem root_widths :
    Encl leftWidth (rootLeft.2-rootLeft.1) ∧ Encl rightWidth (rootRight.2-rootRight.1) := by
  obtain ⟨h1,h2,h3,h4⟩ := root_extrema_enclosed
  unfold Encl leftWidth rightWidth sub
  simp only [Rat.cast_sub]
  exact ⟨⟨sub_le_sub h2.1 h1.2,sub_le_sub h2.2 h1.1⟩,⟨sub_le_sub h4.1 h3.2,sub_le_sub h4.2 h3.1⟩⟩

theorem root_ratio_box : (ratioLow : ℝ) ≤ rootRatio ∧ rootRatio ≤ (ratioHigh : ℝ) := by
  have hl : (0 : ℝ) < leftWidth.1 := by exact_mod_cast (show 0 < leftWidth.1 by decide +kernel)
  have hr : (0 : ℝ) ≤ rightWidth.1 := by exact_mod_cast (show 0 ≤ rightWidth.1 by decide +kernel)
  have h := div_box hr hl root_widths.2.1 root_widths.2.2 root_widths.1.1 root_widths.1.2
  have h1 : (ratioLow : ℝ) ≤ (rightWidth.1 : ℝ)/leftWidth.2 := by
    exact_mod_cast (show ratioLow ≤ rightWidth.1/leftWidth.2 by decide +kernel)
  have h2 : (rightWidth.2 : ℝ)/leftWidth.1 ≤ ratioHigh := by
    exact_mod_cast (show rightWidth.2/leftWidth.1 ≤ ratioHigh by decide +kernel)
  exact ⟨h1.trans h.1,h.2.trans h2⟩

noncomputable def rootHeight (x : ℝ) : ℝ :=
  3+rootLeft.1+rootRight.1+x*((rootLeft.2-rootLeft.1)+(rootRight.2-rootRight.1))

theorem root_height_bounds :
    rootHeight (2/36) ≤ (4377195833022159576/1000000000000000000 : ℝ) ∧
    (437739/100000 : ℝ) ≤ rootHeight (33/36) := by
  obtain ⟨h1,h2,h3,h4⟩ := root_extrema_enclosed
  have hw := root_widths
  have hu0 : (3 : Rat) + leftBoxes.1.2 + rightBoxes.1.2 + (2/36)*(leftWidth.2+rightWidth.2)
      ≤ 4377195833022159576/1000000000000000000 := by decide +kernel
  have hl0 : (437739/100000:Rat) ≤
      3 + leftBoxes.1.1 + rightBoxes.1.1 + (33/36)*(leftWidth.1+rightWidth.1) := by decide +kernel
  have hu := (Rat.cast_le (K := ℝ)).2 hu0
  have hl := (Rat.cast_le (K := ℝ)).2 hl0
  simp only [Rat.cast_add,Rat.cast_mul,Rat.cast_div,Rat.cast_ofNat] at hu hl
  unfold rootHeight
  constructor
  · linarith [h1.2,h3.2,hw.1.2,hw.2.2]
  · linarith [h1.1,h3.1,hw.1.1,hw.2.1]

theorem root_anchor_values :
    wordImage leftRoot.reverse 0 = (18/41:ℝ) ∧ wordImage rightRoot.reverse 0 = (30/43:ℝ) := by
  norm_num [leftRoot,rightRoot,wordImage]

theorem root_width_positive :
    0 < rootLeft.2-rootLeft.1 ∧ 0 < rootRight.2-rootRight.1 := by
  have h1 : (0 : ℝ) < leftWidth.1 := by exact_mod_cast (show 0 < leftWidth.1 by decide +kernel)
  have h2 : (0 : ℝ) < rightWidth.1 := by exact_mod_cast (show 0 < rightWidth.1 by decide +kernel)
  exact ⟨h1.trans_le root_widths.1.1,h2.trans_le root_widths.2.1⟩

theorem root_height_param {y : ℝ}
    (h1 : 4377195833022159576/1000000000000000000 ≤ y)
    (h2 : y ≤ 437739/100000) :
    ∃ x : ℝ, 2/36 ≤ x ∧ x ≤ 33/36 ∧ rootHeight x = y := by
  let w := (rootLeft.2-rootLeft.1)+(rootRight.2-rootRight.1)
  have hw : 0 < w := add_pos root_width_positive.1 root_width_positive.2
  let x := (y-(3+rootLeft.1+rootRight.1))/w
  refine ⟨x, ?_, ?_, ?_⟩
  · apply (le_div_iff₀ hw).2
    have h := root_height_bounds.1.trans h1
    unfold rootHeight at h
    linarith [show w = _ from rfl]
  · apply (div_le_iff₀ hw).2
    have h := h2.trans root_height_bounds.2
    unfold rootHeight at h
    linarith [show w = _ from rfl]
  · unfold rootHeight x
    change 3+rootLeft.1+rootRight.1 + ((y-(3+rootLeft.1+rootRight.1))/w)*w = y
    rw [div_mul_cancel₀ _ hw.ne']
    ring

/-- Real interval entrance into the checked normalized row. Every desired
height has a positive-digit donor; this does not claim the recursively
chosen child bands have an infinite realization. -/
theorem bud_root_one_step {y : ℝ}
    (h1 : 4377195833022159576/1000000000000000000 ≤ y)
    (h2 : y ≤ 437739/100000) :
    ∃ x : ℝ, rootHeight x = y ∧ ∃ d ∈ donors,
      let a := actualAxis exactData 3 d.left d.i (18/41)
      let b := actualAxis exactData 4 d.right d.j (30/43)
      (cut d.first : ℝ) < rootRatio*(b.2-b.1)/(a.2-a.1) ∧
      rootRatio*(b.2-b.1)/(a.2-a.1) < (cut (d.last+1) : ℝ) ∧
      (List.range (d.last-d.first+1).toNat).all (fun k => rowCheck d (d.first+k)) = true ∧
      0 < d.left.length+d.right.length ∧
      AdaptiveWidth.mix (realKnot a.1 a.2 d.band.1) (realKnot (1-b.2) (1-b.1) d.band.1) rootRatio ≤ x ∧
      x ≤ AdaptiveWidth.mix (realKnot a.1 a.2 d.band.2) (realKnot (1-b.2) (1-b.1) d.band.2) rootRatio := by
  obtain ⟨x,hl,hh,hx⟩ := root_height_param h1 h2
  exact ⟨x,hx,bud1593_exact_cover root_shapes.1 root_shapes.2 root_ratio_box.1 root_ratio_box.2 (Or.inl ⟨hl,hh⟩)⟩

#print axioms bud_root_one_step
#print axioms root_height_param
#print axioms root_shapes
#print axioms root_ratio_box
#print axioms root_height_bounds

end Berstein.AdaptiveBudPacket
