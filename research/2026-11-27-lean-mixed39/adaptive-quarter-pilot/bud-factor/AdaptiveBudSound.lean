import AdaptiveBudPacket
import AdaptiveWidthProjection
import Mathlib.Data.Rat.Cast.Order

namespace Berstein.AdaptiveBudPacket
open Berstein.AdaptiveWidthGeometry

def Encl (b : Bnd) (x : ℝ) : Prop := (b.1 : ℝ) ≤ x ∧ x ≤ (b.2 : ℝ)

theorem coord_encl {m M x : ℝ} {mb Mb xb : Bnd} {r : Rat}
    (hm : Encl mb m) (hM : Encl Mb M) (hx : Encl xb x)
    (hm0 : 0 ≤ mb.1) (hx0 : 0 ≤ xb.1) (gap : mb.2 < Mb.1)
    (hmx : m ≤ x) (hxM : x ≤ M) (hr : 0 ≤ r) :
    Encl (coord mb Mb xb r) (AdaptiveWidthGeometry.coord m M (r : ℝ) x) := by
  have hm0' : (0 : ℝ) ≤ mb.1 := by exact_mod_cast hm0
  have hx0' : (0 : ℝ) ≤ xb.1 := by exact_mod_cast hx0
  have gap' : (mb.2 : ℝ) < Mb.1 := by exact_mod_cast gap
  have hr' : (0 : ℝ) ≤ r := by exact_mod_cast hr
  have H := coord_box hm0' hm.1 hm.2 hM.1 hM.2 hx.1 hx.2 hx0' gap' hmx hxM hr'
  have hm' := hm0'.trans hm.1
  have hx' := hm'.trans hmx
  have hM' := hx'.trans hxM
  have hgap := hm.2.trans_lt (gap'.trans_le hM.1)
  have hunit := coord_unit hm' hmx hxM hgap hr'
  have hnon : 0 ≤ AdaptiveWidthGeometry.coord m M (r : ℝ) x := by
    unfold AdaptiveWidthGeometry.coord
    have hnum : 0 ≤ x-m := sub_nonneg.mpr hmx
    have hden : 0 < M-m := sub_pos.mpr hgap
    positivity
  unfold Encl coord mul div sub factor
  simp only [Rat.cast_max, Rat.cast_min, Rat.cast_mul, Rat.cast_div, Rat.cast_sub,
    Rat.cast_add, Rat.cast_zero, Rat.cast_one]
  exact ⟨max_le hnon H.1, le_min hunit H.2⟩

def widthB (mb Mb ub vb : Bnd) (a b : Rat) : Bnd :=
  let k := div (sub vb ub) (sub Mb mb)
  ((mul (mul k (factor Mb vb a)) (factor mb ub b)).1,
   (mul (mul k (factor Mb vb b)) (factor mb ub a)).2)

theorem width_encl {m M u v r : ℝ} {mb Mb ub vb : Bnd} {a b : Rat}
    (hm : Encl mb m) (hM : Encl Mb M) (hu : Encl ub u) (hv : Encl vb v)
    (hm0 : 0 ≤ mb.1) (hu0 : 0 ≤ ub.1) (hv0 : 0 ≤ vb.1)
    (gap : mb.2 < Mb.1) (vgap : ub.2 ≤ vb.1)
    (hmu : m ≤ u) (huv : u ≤ v) (hvM : v ≤ M)
    (ha : 0 ≤ a) (har : (a : ℝ) ≤ r) (hrb : r ≤ (b : ℝ)) :
    Encl (widthB mb Mb ub vb a b)
      (AdaptiveWidthGeometry.coord m M r v - AdaptiveWidthGeometry.coord m M r u) := by
  have hm0' : (0 : ℝ) ≤ mb.1 := by exact_mod_cast hm0
  have hu0' : (0 : ℝ) ≤ ub.1 := by exact_mod_cast hu0
  have hv0' : (0 : ℝ) ≤ vb.1 := by exact_mod_cast hv0
  have gap' : (mb.2 : ℝ) < Mb.1 := by exact_mod_cast gap
  have vgap' : (ub.2 : ℝ) ≤ vb.1 := by exact_mod_cast vgap
  have ha' : (0 : ℝ) ≤ a := by exact_mod_cast ha
  have H := width_box hm0' hm.1 hm.2 hM.1 hM.2 hu.1 hu.2 hv.1 hv.2 hu0' hv0'
    gap' vgap' hmu huv hvM ha' har hrb
  unfold Encl widthB mul div sub factor
  simp only [Rat.cast_mul, Rat.cast_div, Rat.cast_sub, Rat.cast_add, Rat.cast_one]
  exact H

theorem image_cast (w : List Nat) (xb : Bnd) :
    ((image w xb).1 : ℝ) = (imageBox w (xb.1 : ℝ) (xb.2 : ℝ)).1 ∧
    ((image w xb).2 : ℝ) = (imageBox w (xb.1 : ℝ) (xb.2 : ℝ)).2 := by
  induction w with
  | nil => exact ⟨rfl,rfl⟩
  | cons d ds ih =>
    simp only [image, imageBox, Rat.cast_div, Rat.cast_one, Rat.cast_add, Rat.cast_natCast]
    rw [ih.1, ih.2]
    exact ⟨rfl,rfl⟩

theorem image_encl (w : List Nat) {xb : Bnd} {x : ℝ}
    (hx : Encl xb x) (h0 : 0 ≤ xb.1) (hw : ∀ d ∈ w, 0 < d) :
    Encl (image w xb) (wordImage w x) := by
  have h0' : (0 : ℝ) ≤ xb.1 := by exact_mod_cast h0
  have H := imageBox_sound w h0' hx.1 hx.2 hw
  unfold Encl
  rw [(image_cast w xb).1, (image_cast w xb).2]
  exact H.2

def EndBounds (z0 z1 : Seg) (u v : ℝ) : Prop :=
  (z0.1.1 : ℝ) ≤ u ∧ u ≤ (z1.1.2 : ℝ) ∧
  (z0.2.1 : ℝ) ≤ v ∧ v ≤ (z1.2.2 : ℝ)

theorem ends_encl {m M u v r : ℝ} {mb Mb ub vb : Bnd} {a b : Rat}
    (hm : Encl mb m) (hM : Encl Mb M) (hu : Encl ub u) (hv : Encl vb v)
    (hm0 : 0 ≤ mb.1) (hu0 : 0 ≤ ub.1) (hv0 : 0 ≤ vb.1)
    (gap : mb.2 < Mb.1) (hmu : m ≤ u) (huv : u ≤ v) (hvM : v ≤ M)
    (ha : 0 ≤ a) (har : (a : ℝ) ≤ r) (hrb : r ≤ (b : ℝ)) :
    EndBounds (coord mb Mb ub a,coord mb Mb vb a) (coord mb Mb ub b,coord mb Mb vb b)
      (AdaptiveWidthGeometry.coord m M r u) (AdaptiveWidthGeometry.coord m M r v) := by
  have ha' : (0 : ℝ) ≤ a := by exact_mod_cast ha
  have hb' : (0 : ℝ) ≤ b := ha'.trans (har.trans hrb)
  have hb : 0 ≤ b := by exact_mod_cast hb'
  have hm0' : (0 : ℝ) ≤ mb.1 := by exact_mod_cast hm0
  have gap' : (mb.2 : ℝ) < Mb.1 := by exact_mod_cast gap
  have hm' := hm0'.trans hm.1
  have hgap := hm.2.trans_lt (gap'.trans_le hM.1)
  have hr := ha'.trans har
  exact ⟨(coord_encl hm hM hu hm0 hu0 gap hmu (huv.trans hvM) ha).1.trans
          (coord_shape_mono hm' hmu (huv.trans hvM) hgap ha' har),
    (coord_shape_mono hm' hmu (huv.trans hvM) hgap hr hrb).trans
          (coord_encl hm hM hu hm0 hu0 gap hmu (huv.trans hvM) hb).2,
    (coord_encl hm hM hv hm0 hv0 gap (hmu.trans huv) hvM ha).1.trans
          (coord_shape_mono hm' (hmu.trans huv) hvM hgap ha' har),
    (coord_shape_mono hm' (hmu.trans huv) hvM hgap hr hrb).trans
          (coord_encl hm hM hv hm0 hv0 gap (hmu.trans huv) hvM hb).2⟩

theorem reflect_bounds {z0 z1 : Seg} {u v : ℝ} (h : EndBounds z0 z1 u v) :
    EndBounds (reflect z1) (reflect z0) (1-v) (1-u) := by
  unfold EndBounds at h ⊢
  simp only [reflect, Rat.cast_sub, Rat.cast_one]
  exact ⟨by linarith [h.2.2.2], by linarith [h.2.2.1],
    by linarith [h.2.1], by linarith [h.1]⟩

noncomputable def realKnot (u v : ℝ) (k : Nat) : ℝ := ((36-(k : ℝ))*u+k*v)/36

theorem knot_bounds {z0 z1 : Seg} {u v : ℝ} (h : EndBounds z0 z1 u v)
    {k : Nat} (hk : k ≤ 36) :
    (knot z0 k false : ℝ) ≤ realKnot u v k ∧ realKnot u v k ≤ (knot z1 k true : ℝ) := by
  have hk' : (k : ℝ) ≤ 36 := by exact_mod_cast hk
  have hn : (0 : ℝ) ≤ k := by positivity
  have hd : (0 : ℝ) ≤ 36-(k : ℝ) := by linarith
  unfold realKnot knot
  simp only [Bool.false_eq_true, if_false, if_true, Rat.cast_div, Rat.cast_mul,
    Rat.cast_sub,Rat.cast_add,Rat.cast_ofNat,Rat.cast_natCast]
  constructor <;> apply div_le_div_of_nonneg_right _ (by norm_num)
  · exact add_le_add (mul_le_mul_of_nonneg_left h.1 hd) (mul_le_mul_of_nonneg_left h.2.2.1 hn)
  · exact add_le_add (mul_le_mul_of_nonneg_left h.2.1 hd) (mul_le_mul_of_nonneg_left h.2.2.2 hn)

theorem ratio_bounds {w t r : ℝ} {wb tb : Bnd} {lo hi : Rat}
    (hw : Encl wb w) (ht : Encl tb t) (hwp : 0 < wb.1) (htp : 0 < tb.1)
    (hl : 0 ≤ lo) (hlr : (lo : ℝ) ≤ r) (hrh : r ≤ (hi : ℝ)) :
    Encl (lo*tb.1/wb.2, hi*tb.2/wb.1) (r*t/w) := by
  have hwp' : (0 : ℝ) < wb.1 := by exact_mod_cast hwp
  have htp' : (0 : ℝ) < tb.1 := by exact_mod_cast htp
  have hl' : (0 : ℝ) ≤ lo := by exact_mod_cast hl
  have hr := hl'.trans hlr
  have ht0 := htp'.le.trans ht.1
  have hhi := hr.trans hrh
  have h1 := mul_le_mul hlr ht.1 htp'.le hr
  have h2 := mul_le_mul hrh ht.2 ht0 hhi
  unfold Encl
  simp only [Rat.cast_div, Rat.cast_mul]
  exact div_box (mul_nonneg hl' htp'.le) hwp' h1 h2 hw.1 hw.2

theorem donor_projection {x0 x1 y0 y1 : Seg} {u v u' v' r : ℝ}
    (hx : EndBounds x0 x1 u v) (hy : EndBounds y0 y1 u' v')
    {a b : Nat} (ha : a ≤ 36) (hb : b ≤ 36)
    {lo hi l h : Rat} (hl : 0 ≤ lo) (hlr : (lo : ℝ) ≤ r) (hrh : r ≤ (hi : ℝ))
    (h1 : mix (knot x1 a true) (knot y1 a true) lo ≤ l)
    (h2 : mix (knot x1 a true) (knot y1 a true) hi ≤ l)
    (h3 : h ≤ mix (knot x0 b false) (knot y0 b false) lo)
    (h4 : h ≤ mix (knot x0 b false) (knot y0 b false) hi) :
    AdaptiveWidth.mix (realKnot u v a) (realKnot u' v' a) r ≤ (l : ℝ) ∧
      (h : ℝ) ≤ AdaptiveWidth.mix (realKnot u v b) (realKnot u' v' b) r := by
  have hl' : (0 : ℝ) ≤ lo := by exact_mod_cast hl
  have H1 : AdaptiveWidth.mix (knot x1 a true : Rat) (knot y1 a true : Rat) (lo : ℝ) ≤ (l : ℝ) := by
    unfold AdaptiveWidth.mix
    exact_mod_cast h1
  have H2 : AdaptiveWidth.mix (knot x1 a true : Rat) (knot y1 a true : Rat) (hi : ℝ) ≤ (l : ℝ) := by
    unfold AdaptiveWidth.mix
    exact_mod_cast h2
  have H3 : (h : ℝ) ≤ AdaptiveWidth.mix (knot x0 b false : Rat) (knot y0 b false : Rat) (lo : ℝ) := by
    unfold AdaptiveWidth.mix
    exact_mod_cast h3
  have H4 : (h : ℝ) ≤ AdaptiveWidth.mix (knot x0 b false : Rat) (knot y0 b false : Rat) (hi : ℝ) := by
    unfold AdaptiveWidth.mix
    exact_mod_cast h4
  exact AdaptiveWidth.inward_mix (knot_bounds hx ha).2 (knot_bounds hy ha).2
    (knot_bounds hx hb).1 (knot_bounds hy hb).1 hl' hlr hrh H1 H2 H3 H4

def NumericFacts (d : Donor) : Prop :=
  let (x0,x1,w) := axis 3 d.left d.i
  let (y0,y1,t) := axis 4 d.right d.j
  let z0 := reflect y1
  let z1 := reflect y0
  legal 3 d.left d.i = true ∧ legal 4 d.right d.j = true ∧
  0 < d.left.length+d.right.length ∧ d.left.length+d.right.length ≤ 5 ∧
  0 < w.1 ∧ 0 < t.1 ∧
  cut d.first < ratioLow*t.1/w.2 ∧ ratioHigh*t.2/w.1 < cut (d.last+1) ∧
  (List.range (d.last-d.first+1).toNat).all (fun k => rowCheck d (d.first+k)) = true ∧
  mix (knot x1 d.band.1 true) (knot z1 d.band.1 true) ratioLow ≤ d.inner.1 ∧
  mix (knot x1 d.band.1 true) (knot z1 d.band.1 true) ratioHigh ≤ d.inner.1 ∧
  d.inner.2 ≤ mix (knot x0 d.band.2 false) (knot z0 d.band.2 false) ratioLow ∧
  d.inner.2 ≤ mix (knot x0 d.band.2 false) (knot z0 d.band.2 false) ratioHigh

theorem check_facts {d : Donor} (hc : check d = true) : NumericFacts d := by
  unfold check at hc
  simp only [Bool.and_eq_true, decide_eq_true_eq] at hc
  unfold NumericFacts
  aesop

def AxisMeaning (i : Nat) (w : List Nat) (j : Nat) (u v : ℝ) : Prop :=
  let (x0,x1,wb) := axis i w j
  EndBounds x0 x1 u v ∧ Encl wb (v-u)

def childBoxes (w : List Nat) (j : Nat) : Bnd × Bnd :=
  let t := sides[j]!
  if w.length % 2 = 0 then (image w t.m,image w t.M)
    else (image w t.M,image w t.m)

def axisCheck (i : Nat) (w : List Nat) (j : Nat) : Bool :=
  let s := sides[i]!
  let (ub,vb) := childBoxes w j
  0 ≤ s.m.1 && s.m.2 < s.M.1 &&
  0 ≤ ub.1 && 0 ≤ vb.1 && ub.2 ≤ vb.1 && 0 ≤ s.shape.1

theorem axis_meaning {i j : Nat} {w : List Nat}
    (hc : axisCheck i w j = true) {m M u v r : ℝ}
    (hm : Encl sides[i]!.m m) (hM : Encl sides[i]!.M M)
    (hu : Encl (childBoxes w j).1 u) (hv : Encl (childBoxes w j).2 v)
    (hmu : m ≤ u) (huv : u ≤ v) (hvM : v ≤ M)
    (hr : Encl sides[i]!.shape r) :
    AxisMeaning i w j (AdaptiveWidthGeometry.coord m M r u) (AdaptiveWidthGeometry.coord m M r v) := by
  unfold axisCheck at hc
  simp only [Bool.and_eq_true, decide_eq_true_eq] at hc
  obtain ⟨⟨⟨⟨⟨hm0,hgap⟩,hu0⟩,hv0⟩,hvgap⟩,ha⟩ := hc
  have he := ends_encl hm hM hu hv hm0 hu0 hv0 hgap hmu huv hvM ha hr.1 hr.2
  have hw := width_encl hm hM hu hv hm0 hu0 hv0 hgap hvgap hmu huv hvM ha hr.1 hr.2
  unfold AxisMeaning axis
  change EndBounds _ _ _ _ ∧ Encl _ _
  exact ⟨he,hw⟩

noncomputable def actualChild (w : List Nat) (l h : ℝ) : ℝ × ℝ :=
  if w.length % 2 = 0 then (wordImage w l,wordImage w h)
    else (wordImage w h,wordImage w l)

theorem actual_child_encl {w : List Nat} {j : Nat} {l h : ℝ}
    (hl : Encl sides[j]!.m l) (hh : Encl sides[j]!.M h)
    (hl0 : 0 ≤ sides[j]!.m.1) (hh0 : 0 ≤ sides[j]!.M.1)
    (hw : ∀ d ∈ w, 0 < d) :
    Encl (childBoxes w j).1 (actualChild w l h).1 ∧
    Encl (childBoxes w j).2 (actualChild w l h).2 := by
  have H1 := image_encl w hl hl0 hw
  have H2 := image_encl w hh hh0 hw
  unfold childBoxes actualChild
  split <;> simp_all

theorem axes_checked : donors.all (fun d => axisCheck 3 d.left d.i &&
    axisCheck 4 d.right d.j) = true := by decide +kernel

theorem bands_checked : donors.all (fun d => decide (d.band.1 ≤ 36) &&
    decide (d.band.2 ≤ 36)) = true := by decide +kernel

#print axioms axis_meaning
#print axioms actual_child_encl
#print axioms axes_checked
theorem checked_donor {d : Donor} (hc : check d = true)
    (hba : d.band.1 ≤ 36) (hbb : d.band.2 ≤ 36)
    {u v u' v' r : ℝ}
    (hx : AxisMeaning 3 d.left d.i u v)
    (hy : AxisMeaning 4 d.right d.j u' v')
    (hlr : (ratioLow : ℝ) ≤ r) (hrh : r ≤ (ratioHigh : ℝ)) :
    (cut d.first : ℝ) < r*(v'-u')/(v-u) ∧ r*(v'-u')/(v-u) < (cut (d.last+1) : ℝ) ∧
    AdaptiveWidth.mix (realKnot u v d.band.1) (realKnot (1-v') (1-u') d.band.1) r ≤ (d.inner.1 : ℝ) ∧
    (d.inner.2 : ℝ) ≤ AdaptiveWidth.mix (realKnot u v d.band.2) (realKnot (1-v') (1-u') d.band.2) r := by
  have hn := check_facts hc
  unfold NumericFacts at hn
  obtain ⟨_,_,_,_,hw,ht,hlo,hhi,_,hp1,hp2,hp3,hp4⟩ := hn
  unfold AxisMeaning at hx hy
  have h0 : 0 ≤ ratioLow := by decide +kernel
  have hr := ratio_bounds hx.2 hy.2 hw ht h0 hlr hrh
  have hlow : (cut d.first : ℝ) < ((ratioLow*(axis 4 d.right d.j).2.2.1/(axis 3 d.left d.i).2.2.2 : Rat) : ℝ) := by exact_mod_cast hlo
  have hhigh : ((ratioHigh*(axis 4 d.right d.j).2.2.2/(axis 3 d.left d.i).2.2.1 : Rat) : ℝ) < (cut (d.last+1) : ℝ) := by exact_mod_cast hhi
  exact ⟨hlow.trans_le hr.1, hr.2.trans_lt hhigh,
    donor_projection hx.1 (reflect_bounds hy.1) hba hbb h0 hlr hrh hp1 hp2 hp3 hp4⟩

/-- A literal finite-row certificate, conditional on the state tail extrema
and the two parent shapes. This does not assume the child mask has
already been realized as infinite continued fractions. -/
structure TailData where
  lo : Nat → ℝ
  hi : Nat → ℝ

def ChartExtrema (z : TailData) : Prop :=
  ∀ i, i < 15 → Encl sides[i]!.m (z.lo i) ∧ Encl sides[i]!.M (z.hi i)

noncomputable def actualAxis (z : TailData) (i : Nat) (w : List Nat) (j : Nat) (shape : ℝ) : ℝ × ℝ :=
  let c := actualChild w (z.lo j) (z.hi j)
  (AdaptiveWidthGeometry.coord (z.lo i) (z.hi i) shape c.1,
   AdaptiveWidthGeometry.coord (z.lo i) (z.hi i) shape c.2)

def LegalHull (z : TailData) (i : Nat) (w : List Nat) (j : Nat) : Prop :=
  let c := actualChild w (z.lo j) (z.hi j)
  z.lo i ≤ c.1 ∧ c.1 ≤ c.2 ∧ c.2 ≤ z.hi i

theorem checked_axis_actual {z : TailData} {i j : Nat} {w : List Nat} {r : ℝ}
    (hc : axisCheck i w j = true)
    (hZ : ChartExtrema z) (hi : i < 15) (hj : j < 15)
    (h0 : 0 ≤ sides[j]!.m.1 ∧ 0 ≤ sides[j]!.M.1)
    (hd : ∀ d ∈ w, 0 < d) (hH : LegalHull z i w j) (hr : Encl sides[i]!.shape r) :
    AxisMeaning i w j (actualAxis z i w j r).1 (actualAxis z i w j r).2 := by
  obtain ⟨hu,hv⟩ := actual_child_encl (hZ j hj).1 (hZ j hj).2 h0.1 h0.2 hd
  exact axis_meaning hc (hZ i hi).1 (hZ i hi).2 hu hv hH.1 hH.2.1 hH.2.2 hr

def inputsCheck (d : Donor) : Bool :=
  d.i < 15 && d.j < 15 &&
  0 ≤ sides[d.i]!.m.1 && 0 ≤ sides[d.i]!.M.1 &&
  0 ≤ sides[d.j]!.m.1 && 0 ≤ sides[d.j]!.M.1 &&
  d.left.all (fun n => decide (0 < n)) && d.right.all (fun n => decide (0 < n))

theorem inputs_checked : donors.all inputsCheck = true := by decide +kernel

theorem actual_donor_geometry {d : Donor} (hd : d ∈ donors) {z : TailData} {a b r : ℝ}
    (hZ : ChartExtrema z) (ha : Encl sides[3]!.shape a) (hb : Encl sides[4]!.shape b)
    (hL : LegalHull z 3 d.left d.i) (hR : LegalHull z 4 d.right d.j)
    (hlr : (ratioLow : ℝ) ≤ r) (hrh : r ≤ (ratioHigh : ℝ)) :
    let x := actualAxis z 3 d.left d.i a
    let y := actualAxis z 4 d.right d.j b
    (cut d.first : ℝ) < r*(y.2-y.1)/(x.2-x.1) ∧
      r*(y.2-y.1)/(x.2-x.1) < (cut (d.last+1) : ℝ) ∧
      AdaptiveWidth.mix (realKnot x.1 x.2 d.band.1) (realKnot (1-y.2) (1-y.1) d.band.1) r ≤ (d.inner.1 : ℝ) ∧
      (d.inner.2 : ℝ) ≤ AdaptiveWidth.mix (realKnot x.1 x.2 d.band.2) (realKnot (1-y.2) (1-y.1) d.band.2) r := by
  have hc := List.all_eq_true.mp fourDonorsChecked d hd
  obtain ⟨hl,hr⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp axes_checked d hd)
  have hi := List.all_eq_true.mp inputs_checked d hd
  unfold inputsCheck at hi
  simp only [Bool.and_eq_true, decide_eq_true_eq] at hi
  obtain ⟨⟨⟨⟨⟨⟨⟨hli,hrj⟩,hl0⟩,hl1⟩,hr0⟩,hr1⟩,hld⟩,hrd⟩ := hi
  have hL' := checked_axis_actual hl hZ (by decide : 3 < 15) hli ⟨hl0,hl1⟩
    (fun n hn => of_decide_eq_true (List.all_eq_true.mp hld n hn)) hL ha
  have hR' := checked_axis_actual hr hZ (by decide : 4 < 15) hrj ⟨hr0,hr1⟩
    (fun n hn => of_decide_eq_true (List.all_eq_true.mp hrd n hn)) hR hb
  obtain ⟨hba,hbb⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp bands_checked d hd)
  exact checked_donor hc (of_decide_eq_true hba) (of_decide_eq_true hbb) hL' hR' hlr hrh

theorem rootBandCovered {x : ℝ}
    (hx : (2/36 ≤ x ∧ x ≤ 33/36) ∨ (34/36 ≤ x ∧ x ≤ 35/36)) :
    ∃ d ∈ donors, (d.inner.1 : ℝ) ≤ x ∧ x ≤ (d.inner.2 : ℝ) := by
  let a := donors[0]!
  let b := donors[1]!
  let c := donors[2]!
  let d := donors[3]!
  have hm1 : a ∈ donors := by simp [a, donors]
  have hm2 : b ∈ donors := by simp [b, donors]
  have hm3 : c ∈ donors := by simp [c, donors]
  have hm4 : d ∈ donors := by simp [d, donors]
  have c1 : (a.inner.1 : ℝ) ≤ 2/36 := by norm_num [a, donors]
  have c2 : (b.inner.1 : ℝ) ≤ a.inner.2 := by norm_num [a,b,donors]
  have c3 : (c.inner.1 : ℝ) ≤ b.inner.2 := by norm_num [b,c,donors]
  have c4 : 33/36 ≤ (c.inner.2 : ℝ) := by norm_num [c,donors]
  have c5 : (d.inner.1 : ℝ) ≤ 34/36 := by norm_num [d,donors]
  have c6 : 35/36 ≤ (d.inner.2 : ℝ) := by norm_num [d,donors]
  rcases hx with hx | hx
  · by_cases h1 : x ≤ a.inner.2
    · exact ⟨a,hm1,c1.trans hx.1,h1⟩
    · by_cases h2 : x ≤ b.inner.2
      · exact ⟨b,hm2,c2.trans (le_of_lt (lt_of_not_ge h1)),h2⟩
      · exact ⟨c,hm3,c3.trans (le_of_lt (lt_of_not_ge h2)),hx.2.trans c4⟩
  · exact ⟨d,hm4,c5.trans hx.1,hx.2.trans c6⟩

theorem bud1593_geometric_cover {z : TailData} {a b r x : ℝ}
    (hZ : ChartExtrema z) (ha : Encl sides[3]!.shape a) (hb : Encl sides[4]!.shape b)
    (hHull : ∀ d ∈ donors, LegalHull z 3 d.left d.i ∧ LegalHull z 4 d.right d.j)
    (hlr : (ratioLow : ℝ) ≤ r) (hrh : r ≤ (ratioHigh : ℝ))
    (hx : (2/36 ≤ x ∧ x ≤ 33/36) ∨ (34/36 ≤ x ∧ x ≤ 35/36)) :
    ∃ d ∈ donors,
      let y := actualAxis z 3 d.left d.i a
      let t := actualAxis z 4 d.right d.j b
      (cut d.first : ℝ) < r*(t.2-t.1)/(y.2-y.1) ∧
      r*(t.2-t.1)/(y.2-y.1) < (cut (d.last+1) : ℝ) ∧
      (List.range (d.last-d.first+1).toNat).all (fun k => rowCheck d (d.first+k)) = true ∧
      0 < d.left.length+d.right.length ∧
      AdaptiveWidth.mix (realKnot y.1 y.2 d.band.1) (realKnot (1-t.2) (1-t.1) d.band.1) r ≤ x ∧
      x ≤ AdaptiveWidth.mix (realKnot y.1 y.2 d.band.2) (realKnot (1-t.2) (1-t.1) d.band.2) r := by
  obtain ⟨d,hd,h1,h2⟩ := rootBandCovered hx
  obtain ⟨hL,hR⟩ := hHull d hd
  obtain ⟨hr1,hr2,hp1,hp2⟩ := actual_donor_geometry hd hZ ha hb hL hR hlr hrh
  have hf := check_facts (List.all_eq_true.mp fourDonorsChecked d hd)
  unfold NumericFacts at hf
  obtain ⟨_,_,hgrow,_,_,_,_,_,hrows,_,_,_,_⟩ := hf
  exact ⟨d,hd,hr1,hr2,hrows,hgrow,hp1.trans h1,h2.trans hp2⟩

#print axioms rootBandCovered
#print axioms bud1593_geometric_cover
#print axioms actual_donor_geometry
#print axioms check_facts
#print axioms checked_donor
#print axioms donor_projection
#print axioms ratio_bounds
#print axioms ends_encl
#print axioms coord_encl
#print axioms width_encl
#print axioms image_encl
end Berstein.AdaptiveBudPacket
