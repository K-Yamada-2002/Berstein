import HazelGuardSpan
import HazelChart
import ExactTailChartShape
import AdaptiveWidthGeometry

/-! Entry arithmetic binds the concrete Hazel roots, including the 69
arms that cannot start from state zero, to their canonical physical rows.
It does not establish that the table is closed. -/
namespace Berstein.HazelEntryGeometry
open Berstein.HazelChart Berstein.ExactTailChart
open Berstein.HazelGuardSpan Berstein.AdaptiveWidthGeometry

def boxImage : List Nat → Box → Box
  | [],b => b
  | d::ds,b => let z := boxImage ds b; (1/((d:Rat)+z.2),1/((d:Rat)+z.1))
def ratImage : List Nat → Rat → Rat
  | [],x => x
  | d::ds,x => 1/((d:Rat)+ratImage ds x)

theorem ratImage_cast (w : List Nat) (x : Rat) : (ratImage w x:ℝ) = wordImage w (x:ℝ) := by
  induction w with
  | nil => rfl
  | cons d ds ih => simp [ratImage,wordImage,ih]

theorem boxImage_cast (w : List Nat) (b : Box) :
    ((boxImage w b).1:ℝ) = (imageBox w (b.1:ℝ) (b.2:ℝ)).1 ∧
    ((boxImage w b).2:ℝ) = (imageBox w (b.1:ℝ) (b.2:ℝ)).2 := by
  induction w with
  | nil => exact ⟨rfl,rfl⟩
  | cons d ds ih =>
    simp only [boxImage,imageBox,Rat.cast_div,Rat.cast_one,Rat.cast_add,Rat.cast_natCast]
    rw [ih.1,ih.2]
    exact ⟨rfl,rfl⟩

theorem boxImage_sound (w : List Nat) {b : Box} {x : ℝ}
    (h : Encl b x) (h0 : 0 ≤ b.1) (hw : ∀ d ∈ w, 0 < d) :
    Encl (boxImage w b) (wordImage w x) := by
  have h0' : (0:ℝ) ≤ b.1 := by exact_mod_cast h0
  have H := imageBox_sound w h0' h.1 h.2 hw
  unfold Encl
  rw [(boxImage_cast w b).1,(boxImage_cast w b).2]
  exact H.2

theorem state_boxes {i : Nat} (hi : i < data.size) :
    Encl data[i]!.loBox data[i]!.lo.val ∧ Encl data[i]!.hiBox data[i]!.hi.val ∧
    0 ≤ data[i]!.loBox.1 ∧ 0 ≤ data[i]!.hiBox.1 := by
  have H := (local_checked checked hi).1
  have H1 := Bool.and_eq_true_iff.mp H
  have H2 := Bool.and_eq_true_iff.mp H1.1
  have ho := of_decide_eq_true H2.1
  have hl := Quad.encl_sound _ _ H2.2
  have hh := Quad.encl_sound _ _ H1.2
  have h0' : (0:ℝ) ≤ data[i]!.loBox.1 := by exact_mod_cast ho.1
  have hg : (data[i]!.loBox.2:ℝ) < data[i]!.hiBox.1 := by exact_mod_cast ho.2.1
  have h0 : (0:ℝ) ≤ data[i]!.hiBox.1 := h0'.trans (hl.1.trans (hl.2.trans hg.le))
  exact ⟨hl,hh,ho.1,by exact_mod_cast h0⟩

def childBoxes (w : List Nat) (i : Nat) : Box × Box :=
  if w.length%2=0 then (boxImage w data[i]!.loBox,boxImage w data[i]!.hiBox)
  else (boxImage w data[i]!.hiBox,boxImage w data[i]!.loBox)

noncomputable def actualEnds (w : List Nat) (i : Nat) : ℝ × ℝ :=
  if w.length%2=0 then (wordImage w data[i]!.lo.val,wordImage w data[i]!.hi.val)
  else (wordImage w data[i]!.hi.val,wordImage w data[i]!.lo.val)

theorem child_encl {w : List Nat} {i : Nat} (hw : ∀ d ∈ w, 0 < d) (hi : i < data.size) :
    Encl (childBoxes w i).1 (actualEnds w i).1 ∧
    Encl (childBoxes w i).2 (actualEnds w i).2 := by
  obtain ⟨hl,hh,h0,h1⟩ := state_boxes hi
  have hL := boxImage_sound w hl h0 hw
  have hH := boxImage_sound w hh h1 hw
  by_cases hp : w.length%2=0
  · simpa [childBoxes,actualEnds,hp] using And.intro hL hH
  · simpa [childBoxes,actualEnds,hp] using And.intro hH hL

def widthBox (w : List Nat) (i : Nat) : Box :=
  ((childBoxes w i).2.1-(childBoxes w i).1.2,
    (childBoxes w i).2.2-(childBoxes w i).1.1)
noncomputable def actualWidth (w : List Nat) (i : Nat) : ℝ :=
  (actualEnds w i).2-(actualEnds w i).1

theorem width_encl {w : List Nat} {i : Nat} (hw : ∀ d ∈ w, 0 < d) (hi : i < data.size) :
    Encl (widthBox w i) (actualWidth w i) := by
  obtain ⟨hl,hh⟩ := child_encl hw hi
  unfold Encl widthBox actualWidth
  push_cast
  exact ⟨sub_le_sub hh.1 hl.2,sub_le_sub hh.2 hl.1⟩

def leftState (e : Entry) := e.row/419/2/42
def rightState (e : Entry) := e.row/419/2%42
def ratioBin (e : Entry) := e.row%419
def parity (e : Entry) := e.row/419%2
def loCoordinate (e : Entry) : Rat := (e.loCell:Rat)/208
def hiCoordinate (e : Entry) : Rat := (e.hiCell:Rat)/208
def ratioLo (e : Entry) : Rat := cuts[ratioBin e]!
def ratioHi (e : Entry) : Rat := cuts[ratioBin e+1]!

def startsCheck (w : List Nat) (i : Nat) : Bool :=
  (List.range data.size).any (fun a => walk data a w == some i)
theorem starts_sound {w : List Nat} {i : Nat} (h : startsCheck w i = true) :
    ∃ a < data.size, walk data a w = some i := by
  obtain ⟨a,ha,he⟩ := List.any_eq_true.mp h
  exact ⟨a,List.mem_range.mp ha,by simpa using he⟩

def digitCheck (w : List Nat) : Bool := w.all (fun d => decide (0 < d ∧ d ≤ 3))
theorem digits_sound {w : List Nat} (h : digitCheck w = true) :
    ∀ d ∈ w, 0 < d ∧ d ≤ 3 :=
  fun d hd => of_decide_eq_true (List.all_eq_true.mp h d hd)

def entryCheck (e : Entry) : Bool :=
  let i := leftState e
  let j := rightState e
  let a := ratImage e.left.reverse 0
  let b := ratImage e.right.reverse 0
  let L := widthBox e.left i
  let R := widthBox e.right j
  decide (e.row < 1478232 ∧ e.loCell < e.hiCell ∧ e.hiCell ≤ 208) &&
  startsCheck e.left i && startsCheck e.right j && digitCheck e.left && digitCheck e.right &&
  decide (parity e = (e.left.length+e.right.length)%2) &&
  decide (data[i]!.shape.1 ≤ a ∧ a ≤ data[i]!.shape.2) &&
  decide (data[j]!.shape.1 ≤ b ∧ b ≤ data[j]!.shape.2) &&
  decide (0 < L.1 ∧ 0 < R.1) &&
  ((e.left == e.right && i == j && decide (ratioLo e ≤ 1 ∧ 1 ≤ ratioHi e)) ||
    decide (ratioLo e ≤ R.1/L.2 ∧ R.2/L.1 ≤ ratioHi e))

structure EntryFacts (e : Entry) : Prop where
  rowBound : e.row < 1478232
  cells : e.loCell < e.hiCell ∧ e.hiCell ≤ 208
  leftLegal : ∃ a < data.size, walk data a e.left = some (leftState e)
  rightLegal : ∃ a < data.size, walk data a e.right = some (rightState e)
  leftDigits : ∀ d ∈ e.left, 0 < d ∧ d ≤ 3
  rightDigits : ∀ d ∈ e.right, 0 < d ∧ d ≤ 3
  sign : parity e = (e.left.length+e.right.length)%2
  leftShape : Encl data[leftState e]!.shape (wordImage e.left.reverse 0)
  rightShape : Encl data[rightState e]!.shape (wordImage e.right.reverse 0)
  leftPos : 0 < actualWidth e.left (leftState e)
  rightPos : 0 < actualWidth e.right (rightState e)
  ratio : Encl (ratioLo e,ratioHi e) (actualWidth e.right (rightState e)/actualWidth e.left (leftState e))

theorem left_lt (e : Entry) (h : e.row < 1478232) : leftState e < data.size := by
  rw [n_states]
  unfold leftState
  omega
theorem right_lt (e : Entry) : rightState e < data.size := by
  rw [n_states]
  unfold rightState
  omega

theorem entry_sound (e : Entry) (h : entryCheck e = true) : EntryFacts e := by
  unfold entryCheck at h
  simp only [Bool.and_eq_true,Bool.or_eq_true,decide_eq_true_eq,beq_iff_eq] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨hrow,hl⟩,hr⟩,hld⟩,hrd⟩,hpar⟩,ha⟩,hb⟩,hp⟩,hRatio⟩ := h
  have hi := left_lt e hrow.1
  have hj := right_lt e
  have hL := digits_sound hld
  have hR := digits_sound hrd
  have A := width_encl (fun d hd => (hL d hd).1) hi
  have B := width_encl (fun d hd => (hR d hd).1) hj
  have hposL : 0 < actualWidth e.left (leftState e) :=
    (by exact_mod_cast hp.1 : (0:ℝ) < (widthBox e.left (leftState e)).1).trans_le A.1
  have hposR : 0 < actualWidth e.right (rightState e) :=
    (by exact_mod_cast hp.2 : (0:ℝ) < (widthBox e.right (rightState e)).1).trans_le B.1
  refine ⟨hrow.1,hrow.2,starts_sound hl,starts_sound hr,hL,hR,hpar,?_,?_,hposL,hposR,?_⟩
  · rw [← show (ratImage e.left.reverse 0:ℝ) = wordImage e.left.reverse 0 by simpa using ratImage_cast e.left.reverse 0]
    exact ⟨by exact_mod_cast ha.1,by exact_mod_cast ha.2⟩
  · rw [← show (ratImage e.right.reverse 0:ℝ) = wordImage e.right.reverse 0 by simpa using ratImage_cast e.right.reverse 0]
    exact ⟨by exact_mod_cast hb.1,by exact_mod_cast hb.2⟩
  · rcases hRatio with h|h
    · obtain ⟨⟨he,hs⟩,hh⟩ := h
      have hEq : actualWidth e.right (rightState e)/actualWidth e.left (leftState e) = 1 := by
        rw [← he,← hs,div_self hposL.ne']
      rw [hEq]
      exact ⟨by exact_mod_cast hh.1,by exact_mod_cast hh.2⟩
    · have hl' : (0:ℝ) < (widthBox e.left (leftState e)).1 := by exact_mod_cast hp.1
      have hr' : (0:ℝ) ≤ (widthBox e.right (rightState e)).1 := by exact_mod_cast hp.2.le
      have H := div_box hr' hl' B.1 B.2 A.1 A.2
      refine ⟨?_,?_⟩
      · exact (by exact_mod_cast h.1 : (ratioLo e:ℝ) ≤ _).trans H.1
      · exact H.2.trans (by exact_mod_cast h.2)

noncomputable def height (e : Entry) (x : ℝ) : ℝ :=
  let L := actualEnds e.left (leftState e)
  let R := actualEnds e.right (rightState e)
  let q := if e.left.length%2=0 then x else 1-x
  3+(1-q)*(L.1+R.1)+q*(L.2+R.2)

def heightLower (e : Entry) (x : Rat) : Rat :=
  let L := childBoxes e.left (leftState e)
  let R := childBoxes e.right (rightState e)
  let q := if e.left.length%2=0 then x else 1-x
  3+(1-q)*(L.1.1+R.1.1)+q*(L.2.1+R.2.1)
def heightUpper (e : Entry) (x : Rat) : Rat :=
  let L := childBoxes e.left (leftState e)
  let R := childBoxes e.right (rightState e)
  let q := if e.left.length%2=0 then x else 1-x
  3+(1-q)*(L.1.2+R.1.2)+q*(L.2.2+R.2.2)

theorem height_sound (e : Entry) (h : EntryFacts e) (x : Rat) (hx : 0≤x ∧ x≤1) :
    (heightLower e x:ℝ) ≤ height e (x:ℝ) ∧ height e (x:ℝ) ≤ (heightUpper e x:ℝ) := by
  obtain ⟨hl0,hl1⟩ := child_encl (fun d hd => (h.leftDigits d hd).1) (left_lt e h.rowBound)
  obtain ⟨hr0,hr1⟩ := child_encl (fun d hd => (h.rightDigits d hd).1) (right_lt e)
  have hx1 : (0:ℝ)≤x := by exact_mod_cast hx.1
  have hx2 : (x:ℝ)≤1 := by exact_mod_cast hx.2
  unfold Encl at hl0 hl1 hr0 hr1
  have hLow0 := add_le_add hl0.1 hr0.1
  have hLow1 := add_le_add hl1.1 hr1.1
  have hHigh0 := add_le_add hl0.2 hr0.2
  have hHigh1 := add_le_add hl1.2 hr1.2
  unfold height heightLower heightUpper
  by_cases hp : e.left.length%2=0
  · simp only [hp,if_true,Rat.cast_add,Rat.cast_sub,Rat.cast_mul,Rat.cast_ofNat,Rat.cast_one]
    constructor
    · linarith [mul_le_mul_of_nonneg_left hLow0 (sub_nonneg.mpr hx2),mul_le_mul_of_nonneg_left hLow1 hx1]
    · linarith [mul_le_mul_of_nonneg_left hHigh0 (sub_nonneg.mpr hx2),mul_le_mul_of_nonneg_left hHigh1 hx1]
  · simp only [hp,if_false,Rat.cast_add,Rat.cast_sub,Rat.cast_mul,Rat.cast_ofNat,Rat.cast_one]
    have hq0 : (0:ℝ) ≤ 1-(1-(x:ℝ)) := by linarith
    have hq1 : (0:ℝ) ≤ 1-(x:ℝ) := by linarith
    constructor
    · linarith [mul_le_mul_of_nonneg_left hLow0 hq0,mul_le_mul_of_nonneg_left hLow1 hq1]
    · linarith [mul_le_mul_of_nonneg_left hHigh0 hq0,mul_le_mul_of_nonneg_left hHigh1 hq1]

def heightCheck (e : Entry) : Bool :=
  decide (min (heightUpper e (loCoordinate e)) (heightUpper e (hiCoordinate e)) ≤ e.low) &&
  decide (e.high ≤ max (heightLower e (loCoordinate e)) (heightLower e (hiCoordinate e)))

theorem height_affine (e : Entry) (x : ℝ) :
    height e x = (1-x)*height e 0+x*height e 1 := by
  unfold height
  split <;> ring

theorem height_between (e : Entry) (l h t : ℝ) (horder : l ≤ h)
    (hmin : min (height e l) (height e h) ≤ t)
    (hmax : t ≤ max (height e l) (height e h)) :
    ∃ x, l ≤ x ∧ x ≤ h ∧ height e x = t := by
  let a := height e 0
  let b := height e 1
  rw [height_affine e l,height_affine e h] at hmin hmax
  change min ((1-l)*a+l*b) ((1-h)*a+h*b) ≤ t at hmin
  change t ≤ max ((1-l)*a+l*b) ((1-h)*a+h*b) at hmax
  by_cases hd : a=b
  · have el : (1-l)*a+l*b=a := by rw [← hd]; ring
    have eh : (1-h)*a+h*b=a := by rw [← hd]; ring
    rw [el,eh,min_self] at hmin
    rw [el,eh,max_self] at hmax
    have he : t=a := le_antisymm hmax hmin
    refine ⟨l,le_rfl,horder,?_⟩
    rw [height_affine e l]
    exact el.trans he.symm
  · let x := (t-a)/(b-a)
    have he : (1-x)*a+x*b=t := by dsimp [x]; field_simp [sub_ne_zero.mpr (Ne.symm hd)]; ring
    refine ⟨x,?_,?_,?_⟩
    · by_cases hb : a < b
      · have hh : (1-l)*a+l*b ≤ (1-h)*a+h*b := by nlinarith [mul_nonneg (sub_nonneg.mpr horder) (sub_nonneg.mpr hb.le)]
        rw [min_eq_left hh] at hmin
        apply (le_div_iff₀ (sub_pos.mpr hb)).2
        linarith
      · have hb' : b<a := lt_of_le_of_ne (le_of_not_gt hb) (Ne.symm hd)
        have hh : (1-h)*a+h*b ≤ (1-l)*a+l*b := by nlinarith [mul_nonneg (sub_nonneg.mpr horder) (sub_nonneg.mpr hb'.le)]
        rw [max_eq_left hh] at hmax
        apply (le_div_iff_of_neg (sub_neg.mpr hb')).2
        linarith
    · by_cases hb : a < b
      · have hh : (1-l)*a+l*b ≤ (1-h)*a+h*b := by nlinarith [mul_nonneg (sub_nonneg.mpr horder) (sub_nonneg.mpr hb.le)]
        rw [max_eq_right hh] at hmax
        apply (div_le_iff₀ (sub_pos.mpr hb)).2
        linarith
      · have hb' : b<a := lt_of_le_of_ne (le_of_not_gt hb) (Ne.symm hd)
        have hh : (1-h)*a+h*b ≤ (1-l)*a+l*b := by nlinarith [mul_nonneg (sub_nonneg.mpr horder) (sub_nonneg.mpr hb'.le)]
        rw [min_eq_right hh] at hmin
        apply (div_le_iff_of_neg (sub_neg.mpr hb')).2
        linarith
    · rw [height_affine e x]
      exact he

theorem entry_coordinate (e : Entry) (h : EntryFacts e) (hh : heightCheck e = true)
    {t : ℝ} (hl : (e.low:ℝ) ≤ t) (hu : t ≤ (e.high:ℝ)) :
    ∃ x : ℝ, (loCoordinate e:ℝ) ≤ x ∧ x ≤ (hiCoordinate e:ℝ) ∧ height e x = t := by
  have ho : loCoordinate e ≤ hiCoordinate e := by
    unfold loCoordinate hiCoordinate
    have hh : (e.loCell:Rat) ≤ e.hiCell := by exact_mod_cast h.cells.1.le
    exact div_le_div_of_nonneg_right hh (by norm_num)
  have h0 : 0 ≤ loCoordinate e := by unfold loCoordinate; positivity
  have h1 : hiCoordinate e ≤ 1 := by
    unfold hiCoordinate
    apply (div_le_iff₀ (by norm_num : (0:Rat)<208)).2
    have hh : (e.hiCell:Rat) ≤ 208 := by exact_mod_cast h.cells.2
    simpa using hh
  have A := height_sound e h (loCoordinate e) ⟨h0,ho.trans h1⟩
  have B := height_sound e h (hiCoordinate e) ⟨h0.trans ho,h1⟩
  have H := Bool.and_eq_true_iff.mp hh
  have hc1 := of_decide_eq_true H.1
  have hc2 := of_decide_eq_true H.2
  apply height_between e _ _ t (by exact_mod_cast ho)
  · exact (min_le_min A.2 B.2).trans ((by exact_mod_cast hc1 : min (heightUpper e (loCoordinate e):ℝ) (heightUpper e (hiCoordinate e):ℝ) ≤ e.low).trans hl)
  · exact hu.trans ((by exact_mod_cast hc2 : (e.high:ℝ) ≤ max (heightLower e (loCoordinate e):ℝ) (heightLower e (hiCoordinate e):ℝ)).trans (max_le_max A.1 B.1))

/-- A true table-closure realization theorem can now be applied at an
explicit root whose digit language, width and height coordinates are
already certified. It is still a premise, not a proved closure. -/
def ClosurePremise (rows : Nat → List (Nat × Nat)) : Prop :=
  ∀ e : Entry, EntryFacts e → (e.loCell,e.hiCell) ∈ rows e.row →
    ∀ x : ℝ, (loCoordinate e:ℝ) ≤ x → x ≤ (hiCoordinate e:ℝ) →
      e.realized (height e x)

def geometryCheck (rows : Nat → List (Nat × Nat)) (e : Entry) : Bool :=
  entryCheck e && heightCheck e && (rows e.row).contains (e.loCell,e.hiCell)

theorem geometry_sound {rows : Nat → List (Nat × Nat)} (hc : ClosurePremise rows)
    (e : Entry) (h : geometryCheck rows e = true) {t : ℝ}
    (hl : (e.low:ℝ) ≤ t) (hu : t ≤ (e.high:ℝ)) : e.realized t := by
  simp only [geometryCheck,Bool.and_eq_true,List.contains_iff_mem] at h
  have hf := entry_sound e h.1.1
  obtain ⟨x,hxl,hxh,hxt⟩ := entry_coordinate e hf h.1.2 hl hu
  rw [← hxt]
  exact hc e hf h.2 x hxl hxh

#print axioms entry_sound
#print axioms entry_coordinate
#print axioms geometry_sound
end Berstein.HazelEntryGeometry
