import AdaptiveBudEntryBand

namespace Berstein.AdaptiveBudTraceCheck
open Berstein.AdaptiveBudPacket Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry

def ratImage : List Nat → Rat → Rat
  | [], x => x
  | d::ds,x => 1/((d:Rat)+ratImage ds x)

theorem ratImage_cast (w : List Nat) (x : Rat) :
    (ratImage w x : ℝ) = wordImage w (x:ℝ) := by
  induction w with
  | nil => rfl
  | cons d ds ih => simp [ratImage,wordImage,ih]

def boxWidth (w : List Nat) (i : Nat) : Bnd :=
  sub (childBoxes w i).2 (childBoxes w i).1

theorem child_encl {w : List Nat} {i : Nat} (hw : goodDigits w) (hi : i < 15) :
    Encl (childBoxes w i).1 (actualChild w (exactLo i) (exactHi i)).1 ∧
    Encl (childBoxes w i).2 (actualChild w (exactLo i) (exactHi i)).2 := by
  have H : (List.range 15).all (fun j => decide (0≤sides[j]!.m.1) && decide (0≤sides[j]!.M.1)) = true := by decide +kernel
  have h := List.all_eq_true.mp H i (List.mem_range.mpr hi)
  simp only [Bool.and_eq_true,decide_eq_true_eq] at h
  exact actual_child_encl (exact_data_enclosed i hi).1 (exact_data_enclosed i hi).2 h.1 h.2 (fun d hd => (hw d hd).1)

theorem child_diff_width {w : List Nat} {i : Nat} (hw : goodDigits w) (hi : i < 15) :
    (actualChild w (exactLo i) (exactHi i)).2-(actualChild w (exactLo i) (exactHi i)).1 = widthOf w i := by
  have h := span_sign hw hi
  unfold physicalHull at h
  unfold actualChild
  split
  · rename_i e
    simpa [e] using h
  · rename_i e
    simp [e] at h
    linarith

theorem boxWidth_sound {w : List Nat} {i : Nat} (hw : goodDigits w) (hi : i < 15) :
    Encl (boxWidth w i) (widthOf w i) := by
  obtain ⟨hl,hh⟩ := child_encl hw hi
  rw [← child_diff_width hw hi]
  unfold Encl boxWidth sub
  simp only [Rat.cast_sub]
  exact ⟨sub_le_sub hh.1 hl.2,sub_le_sub hh.2 hl.1⟩

def entryI (id : Nat) := id/16/2/15
def entryJ (id : Nat) := id/16/2%15
def entrySign (id : Nat) : Bool := id/16%2=1
def entryK (id : Nat) : Int := (id%16:Int)-16

noncomputable def entryNode (id : Nat) (w : PairWords) : Node :=
  ⟨id,wordImage w.left.reverse 0,wordImage w.right.reverse 0,
    widthOf w.right (entryJ id)/widthOf w.left (entryI id),0⟩

def entryGeomCheck (id : Nat) (w : PairWords) : Bool :=
  let i := entryI id
  let j := entryJ id
  let k := entryK id
  let a := ratImage w.left.reverse 0
  let b := ratImage w.right.reverse 0
  let L := boxWidth w.left i
  let R := boxWidth w.right j
  decide (id<7200) && legal 0 w.left i && legal 0 w.right j &&
  (entrySign id == decide ((w.left.length+w.right.length)%2=1)) &&
  decide (sides[i]!.shape.1 ≤ a ∧ a ≤ sides[i]!.shape.2) &&
  decide (sides[j]!.shape.1 ≤ b ∧ b ≤ sides[j]!.shape.2) &&
  decide (0<L.1 ∧ 0≤R.1) &&
  ((w.left == w.right && i == j && decide (cut k≤1 ∧ 1≤cut (k+1))) ||
    decide (cut k≤R.1/L.2 ∧ R.2/L.1≤cut (k+1)))

theorem entryGeom_sound (rows : Array (List (Nat × Nat))) (id : Nat) (w : PairWords)
    (hc : entryGeomCheck id w = true) :
    id < 7200 ∧
    InBox (canonicalBox (canonicalRow rows id) id) (entryNode id w).a (entryNode id w).b (entryNode id w).ratio ∧
    PairInv rows (entryNode id w) w ∧
    legal 0 w.left (canonicalRow rows id).i = true ∧ legal 0 w.right (canonicalRow rows id).j = true := by
  unfold entryGeomCheck at hc
  simp only [Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq, beq_iff_eq] at hc
  obtain ⟨⟨⟨⟨⟨⟨⟨hid,hl⟩,hr⟩,hs⟩,ha⟩,hb⟩,hp⟩,hRatio⟩ := hc
  have hi : entryI id < 15 := (canonical_states (rows := rows) hid).1
  have hj : entryJ id < 15 := (canonical_states (rows := rows) hid).2
  have hL := legal_good_digits hl
  have hR := legal_good_digits hr
  have hBoxA : Contains sides[entryI id]!.shape (entryNode id w).a := by
    simp only [Contains, entryNode]
    rw [← show (ratImage w.left.reverse 0 : ℝ) = wordImage w.left.reverse 0 by simpa using ratImage_cast w.left.reverse 0]
    exact ⟨by exact_mod_cast ha.1,by exact_mod_cast ha.2⟩
  have hBoxB : Contains sides[entryJ id]!.shape (entryNode id w).b := by
    simp only [Contains, entryNode]
    rw [← show (ratImage w.right.reverse 0 : ℝ) = wordImage w.right.reverse 0 by simpa using ratImage_cast w.right.reverse 0]
    exact ⟨by exact_mod_cast hb.1,by exact_mod_cast hb.2⟩
  have hBoxR : Contains (cut (entryK id),cut (entryK id+1)) (entryNode id w).ratio := by
    rcases hRatio with h|h
    · obtain ⟨⟨he,hi'⟩,hc⟩ := h
      have hr : (entryNode id w).ratio = 1 := by
        unfold entryNode
        simp only
        rw [← he,← hi',div_self (widthOf_pos hL hi).ne']
      rw [hr]
      exact ⟨by exact_mod_cast hc.1,by exact_mod_cast hc.2⟩
    · have hl' : (0:ℝ) < (boxWidth w.left (entryI id)).1 := by exact_mod_cast hp.1
      have hr' : (0:ℝ) ≤ (boxWidth w.right (entryJ id)).1 := by exact_mod_cast hp.2
      have A := boxWidth_sound hL hi
      have B := boxWidth_sound hR hj
      have H := div_box hr' hl' B.1 B.2 A.1 A.2
      unfold Contains entryNode
      exact ⟨(by exact_mod_cast h.1 : (cut (entryK id):ℝ) ≤ _).trans H.1,
        H.2.trans (by exact_mod_cast h.2)⟩
  refine ⟨hid,⟨hBoxA,hBoxB,hBoxR⟩, ⟨hL,hR,rfl,rfl,rfl,?_⟩,hl,hr⟩
  exact hs

theorem entry_height_eq (rows : Array (List (Nat × Nat))) (id : Nat) (w : PairWords) (x : ℝ)
    (hs : entrySign id = decide ((w.left.length+w.right.length)%2=1)) :
    let L := actualChild w.left (exactLo (entryI id)) (exactHi (entryI id))
    let R := actualChild w.right (exactLo (entryJ id)) (exactHi (entryJ id))
    let q := if w.left.length%2=0 then x else 1-x
    physicalHeight rows (withCoordinate (entryNode id w) x) w =
      3+(1-q)*(L.1+R.1)+q*(L.2+R.2) := by
  change 3+orientedTotal (physicalHull w.left (entryI id)) (physicalHull w.right (entryJ id)) (entrySign id) x = _
  rw [hs]
  unfold orientedTotal physicalHull actualChild
  by_cases hl : w.left.length%2=0 <;> by_cases hr : w.right.length%2=0
  all_goals
    have H : ((w.left.length+w.right.length)%2=1) ↔ ¬ (w.left.length%2=0 ↔ w.right.length%2=0) := by omega
    simp [hl,hr,H] <;> ring

def entryHeightUpper (id : Nat) (w : PairWords) (x : Rat) : Rat :=
  let L := childBoxes w.left (entryI id)
  let R := childBoxes w.right (entryJ id)
  let q := if w.left.length%2=0 then x else 1-x
  3+(1-q)*(L.1.2+R.1.2)+q*(L.2.2+R.2.2)

def entryHeightLower (id : Nat) (w : PairWords) (x : Rat) : Rat :=
  let L := childBoxes w.left (entryI id)
  let R := childBoxes w.right (entryJ id)
  let q := if w.left.length%2=0 then x else 1-x
  3+(1-q)*(L.1.1+R.1.1)+q*(L.2.1+R.2.1)

theorem entryHeight_sound (rows : Array (List (Nat × Nat))) (id : Nat) (w : PairWords)
    (hc : entryGeomCheck id w = true) (x : Rat) (hx : 0≤x ∧ x≤1) :
    (entryHeightLower id w x : ℝ) ≤ physicalHeight rows (withCoordinate (entryNode id w) x) w ∧
    physicalHeight rows (withCoordinate (entryNode id w) x) w ≤ (entryHeightUpper id w x : ℝ) := by
  obtain ⟨hid,_,hInv,hleg⟩ := entryGeom_sound rows id w hc
  have hi : entryI id < 15 := (canonical_states (rows := rows) hid).1
  have hj : entryJ id < 15 := (canonical_states (rows := rows) hid).2
  rw [entry_height_eq rows id w x hInv.2.2.2.2.2]
  obtain ⟨hl0,hl1⟩ := child_encl hInv.1 hi
  obtain ⟨hr0,hr1⟩ := child_encl hInv.2.1 hj
  have hx1 : (0:ℝ)≤x := by exact_mod_cast hx.1
  have hx2 : (x:ℝ)≤1 := by exact_mod_cast hx.2
  unfold Encl at hl0 hl1 hr0 hr1
  have hLow0 := add_le_add hl0.1 hr0.1
  have hLow1 := add_le_add hl1.1 hr1.1
  have hHigh0 := add_le_add hl0.2 hr0.2
  have hHigh1 := add_le_add hl1.2 hr1.2
  unfold entryHeightLower entryHeightUpper
  by_cases hp : w.left.length%2=0
  · simp only [hp,if_true,Rat.cast_add,Rat.cast_sub,Rat.cast_mul,Rat.cast_ofNat,Rat.cast_one]
    exact ⟨add_le_add (add_le_add_right (mul_le_mul_of_nonneg_left hLow0 (sub_nonneg.mpr hx2)) 3)
        (mul_le_mul_of_nonneg_left hLow1 hx1),
      add_le_add (add_le_add_right (mul_le_mul_of_nonneg_left hHigh0 (sub_nonneg.mpr hx2)) 3)
        (mul_le_mul_of_nonneg_left hHigh1 hx1)⟩
  · simp only [hp,if_false,Rat.cast_add,Rat.cast_sub,Rat.cast_mul,Rat.cast_ofNat,Rat.cast_one]
    have hq0 : (0:ℝ) ≤ 1-(1-(x:ℝ)) := by linarith
    have hq1 : (0:ℝ) ≤ 1-(x:ℝ) := by linarith
    exact ⟨add_le_add (add_le_add_right (mul_le_mul_of_nonneg_left hLow0 hq0) 3)
        (mul_le_mul_of_nonneg_left hLow1 hq1),
      add_le_add (add_le_add_right (mul_le_mul_of_nonneg_left hHigh0 hq0) 3)
        (mul_le_mul_of_nonneg_left hHigh1 hq1)⟩

def entryHeightCheck (id : Nat) (w : PairWords) (band : Band) (low high : Rat) : Bool :=
  decide (0≤band.1 ∧ band.1≤band.2 ∧ band.2≤1) &&
  decide (min (entryHeightUpper id w band.1) (entryHeightUpper id w band.2) ≤ low) &&
  decide (high ≤ max (entryHeightLower id w band.1) (entryHeightLower id w band.2))

theorem entryHeightCheck_sound (rows : Array (List (Nat × Nat))) (id : Nat) (w : PairWords)
    (hc : entryGeomCheck id w = true) (band : Band) (low high : Rat)
    (hh : entryHeightCheck id w band low high = true) :
    band.1 ≤ band.2 ∧
    min (physicalHeight rows (withCoordinate (entryNode id w) band.1) w)
      (physicalHeight rows (withCoordinate (entryNode id w) band.2) w) ≤ (low:ℝ) ∧
    (high:ℝ) ≤ max (physicalHeight rows (withCoordinate (entryNode id w) band.1) w)
      (physicalHeight rows (withCoordinate (entryNode id w) band.2) w) := by
  unfold entryHeightCheck at hh
  simp only [Bool.and_eq_true,decide_eq_true_eq] at hh
  obtain ⟨⟨⟨h0,hord,h1⟩,hmin⟩,hmax⟩ := hh
  have A := entryHeight_sound rows id w hc band.1 ⟨h0,hord.trans h1⟩
  have B := entryHeight_sound rows id w hc band.2 ⟨h0.trans hord,h1⟩
  refine ⟨hord,(min_le_min A.2 B.2).trans ?_,?_⟩
  · exact_mod_cast hmin
  · exact le_trans (by exact_mod_cast hmax) (max_le_max A.1 B.1)

#print axioms entryHeightCheck_sound
#print axioms entryGeom_sound
end Berstein.AdaptiveBudTraceCheck
