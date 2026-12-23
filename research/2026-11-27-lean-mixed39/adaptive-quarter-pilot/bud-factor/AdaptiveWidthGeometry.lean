import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity.Basic
import Mathlib.Tactic.NormNum

namespace Berstein.AdaptiveWidthGeometry

noncomputable def coord (m M r x : ℝ) : ℝ :=
  ((x-m)/(M-m))*((1+r*M)/(1+r*x))

noncomputable def factor (a b r : ℝ) : ℝ := (1+r*a)/(1+r*b)

theorem factor_nonneg {a b r : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hr : 0 ≤ r) :
    0 ≤ factor a b r := by
  unfold factor
  positivity

theorem factor_mono {a b r s : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hr : 0 ≤ r)
    (hrs : r ≤ s) (hab : b ≤ a) : factor a b r ≤ factor a b s := by
  have hs := hr.trans hrs
  have h1 : 0 < 1+r*b := by positivity
  have h2 : 0 < 1+s*b := by positivity
  unfold factor
  apply (div_le_div_iff₀ h1 h2).2
  nlinarith [mul_nonneg (sub_nonneg.mpr hrs) (sub_nonneg.mpr hab)]

theorem factor_antitone {a b r s : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hr : 0 ≤ r)
    (hrs : r ≤ s) (hab : a ≤ b) : factor a b s ≤ factor a b r := by
  have hs := hr.trans hrs
  have h1 : 0 < 1+r*b := by positivity
  have h2 : 0 < 1+s*b := by positivity
  unfold factor
  apply (div_le_div_iff₀ h2 h1).2
  nlinarith [mul_nonneg (sub_nonneg.mpr hrs) (sub_nonneg.mpr hab)]

theorem coord_shape_mono {m M x r s : ℝ} (hm : 0 ≤ m) (hmx : m ≤ x)
    (hxM : x ≤ M) (hstrict : m < M) (hr : 0 ≤ r) (hrs : r ≤ s) :
    coord m M r x ≤ coord m M s x := by
  unfold coord
  apply mul_le_mul_of_nonneg_left (factor_mono (hm.trans (hmx.trans hxM))
    (hm.trans hmx) hr hrs hxM)
  exact div_nonneg (sub_nonneg.mpr hmx) (sub_nonneg.mpr hstrict.le)

theorem coord_width {m M u v r : ℝ} (hm : 0 ≤ m) (hmu : m ≤ u)
    (huv : u ≤ v) (hmM : m < M) (hr : 0 ≤ r) :
    coord m M r v - coord m M r u =
      ((v-u)/(M-m))*factor M v r * factor m u r := by
  have h1 : 1+r*u ≠ 0 := ne_of_gt (by have := hm.trans hmu; positivity)
  have h2 : 1+r*v ≠ 0 := ne_of_gt (by have := hm.trans (hmu.trans huv); positivity)
  have h3 : M-m ≠ 0 := sub_ne_zero.mpr hmM.ne'
  unfold coord factor
  field_simp [h1,h2,h3] <;> field_simp [h1,h2,h3] <;> ring

/-- Replace the log-concavity calculation by two elementary monotone factors.
The lower and upper bounds evaluate each factor at its adverse endpoint. -/
theorem width_bounds {m M u v a b r : ℝ} (hm : 0 ≤ m)
    (hmu : m ≤ u) (huv : u ≤ v) (hvM : v ≤ M) (hmM : m < M)
    (ha : 0 ≤ a) (har : a ≤ r) (hrb : r ≤ b) :
    ((v-u)/(M-m))*factor M v a * factor m u b ≤
      coord m M r v - coord m M r u ∧
    coord m M r v - coord m M r u ≤
      ((v-u)/(M-m))*factor M v b * factor m u a := by
  have hu := hm.trans hmu
  have hv := hu.trans huv
  have hM := hv.trans hvM
  have hr := ha.trans har
  have hb := hr.trans hrb
  have hk : 0 ≤ (v-u)/(M-m) := div_nonneg (sub_nonneg.mpr huv) (sub_nonneg.mpr hmM.le)
  rw [coord_width hm hmu huv hmM hr]
  constructor
  · exact mul_le_mul (mul_le_mul_of_nonneg_left (factor_mono hM hv ha har hvM) hk)
      (factor_antitone hm hu hr hrb hmu)
      (factor_nonneg hm hu hb) (mul_nonneg hk (factor_nonneg hM hv hr))
  · exact mul_le_mul (mul_le_mul_of_nonneg_left (factor_mono hM hv hr hrb hvM) hk)
      (factor_antitone hm hu ha har hmu)
      (factor_nonneg hm hu hr) (mul_nonneg hk (factor_nonneg hM hv hb))

theorem factor_box {a b al ah bl bh r : ℝ}
    (hal : 0 ≤ al) (hbl : 0 ≤ bl) (ha : al ≤ a) (ha' : a ≤ ah)
    (hb : bl ≤ b) (hb' : b ≤ bh) (hr : 0 ≤ r) :
    factor al bh r ≤ factor a b r ∧ factor a b r ≤ factor ah bl r := by
  have ha0 := hal.trans ha
  have hb0 := hbl.trans hb
  have hah := ha0.trans ha'
  have hbh := hb0.trans hb'
  unfold factor
  have p1 : 0 ≤ 1+r*al := by positivity
  have p2 : 0 < 1+r*b := by positivity
  have p3 : 0 < 1+r*bl := by positivity
  have p4 : 0 ≤ 1+r*ah := by positivity
  have d1 : 1+r*b ≤ 1+r*bh := by linarith [mul_le_mul_of_nonneg_left hb' hr]
  have d2 : 1+r*bl ≤ 1+r*b := by linarith [mul_le_mul_of_nonneg_left hb hr]
  have n1 : 1+r*al ≤ 1+r*a := by linarith [mul_le_mul_of_nonneg_left ha hr]
  have n2 : 1+r*a ≤ 1+r*ah := by linarith [mul_le_mul_of_nonneg_left ha' hr]
  exact ⟨(div_le_div_of_nonneg_left p1 p2 d1).trans
      (div_le_div_of_nonneg_right n1 p2.le),
    (div_le_div_of_nonneg_right n2 p2.le).trans
      (div_le_div_of_nonneg_left p4 p3 d2)⟩

/-- Compositional positive interval arithmetic; bounds can be checked after
substituting rational endpoints, without an assumption of differentiability. -/
theorem div_box {x y xl xh yl yh : ℝ}
    (hxl : 0 ≤ xl) (hyl : 0 < yl)
    (hx : xl ≤ x) (hx' : x ≤ xh) (hy : yl ≤ y) (hy' : y ≤ yh) :
    xl/yh ≤ x/y ∧ x/y ≤ xh/yl := by
  have hy0 := hyl.trans_le hy
  have hyh := hy0.trans_le hy'
  constructor
  · exact (div_le_div_of_nonneg_left hxl hy0 hy').trans
      (div_le_div_of_nonneg_right hx hy0.le)
  · exact (div_le_div_of_nonneg_right hx' hy0.le).trans
      (div_le_div_of_nonneg_left (hxl.trans (hx.trans hx')) hyl hy)

theorem coord_box {m M x ml mh Ml Mh xl xh r : ℝ}
    (hml : 0 ≤ ml) (hm : ml ≤ m) (hm' : m ≤ mh)
    (hM : Ml ≤ M) (hM' : M ≤ Mh) (hx : xl ≤ x) (hx' : x ≤ xh)
    (hxl : 0 ≤ xl) (gap : mh < Ml) (hmx : m ≤ x) (hxM : x ≤ M) (hr : 0 ≤ r) :
    (max 0 (xl-mh)/(Mh-ml))*factor Ml xh r ≤ coord m M r x ∧
    coord m M r x ≤ ((xh-ml)/(Ml-mh))*factor Mh xl r := by
  have hmx0 : 0 ≤ x-m := sub_nonneg.mpr hmx
  have hden : 0 < Ml-mh := sub_pos.mpr gap
  have hnum : max 0 (xl-mh) ≤ x-m := max_le hmx0 (sub_le_sub hx hm')
  have hd := div_box (le_max_left 0 (xl-mh)) hden hnum
      (sub_le_sub hx' hm) (sub_le_sub hM hm') (sub_le_sub hM' hm)
  have hMl : 0 ≤ Ml := hml.trans (hm.trans (hm'.trans gap.le))
  have hf := factor_box hMl hxl hM hM' hx hx' hr
  have hfa := factor_nonneg hMl (hxl.trans (hx.trans hx')) hr
  have hfu := factor_nonneg (hMl.trans (hM.trans hM')) hxl hr
  have hx0 := hml.trans (hm.trans hmx)
  change _ ≤ ((x-m)/(M-m))*factor M x r ∧ ((x-m)/(M-m))*factor M x r ≤ _
  constructor
  · exact mul_le_mul hd.1 hf.1 hfa
      (div_nonneg hmx0 (hden.le.trans (sub_le_sub hM hm')))
  · exact mul_le_mul hd.2 hf.2 (factor_nonneg (hx0.trans hxM) hx0 hr)
      (div_nonneg (sub_nonneg.mpr (hm.trans (hmx.trans hx'))) hden.le)

theorem width_box {m M u v ml mh Ml Mh ul uh vl vh a b r : ℝ}
    (hml : 0 ≤ ml) (hm : ml ≤ m) (hm' : m ≤ mh)
    (hM : Ml ≤ M) (hM' : M ≤ Mh) (hu : ul ≤ u) (hu' : u ≤ uh)
    (hv : vl ≤ v) (hv' : v ≤ vh)
    (hul : 0 ≤ ul) (hvl : 0 ≤ vl) (gap : mh < Ml) (hgap : uh ≤ vl)
    (hmu : m ≤ u) (huv : u ≤ v) (hvM : v ≤ M)
    (ha : 0 ≤ a) (har : a ≤ r) (hrb : r ≤ b) :
    ((vl-uh)/(Mh-ml))*factor Ml vh a*factor ml uh b ≤
      coord m M r v - coord m M r u ∧
    coord m M r v - coord m M r u ≤
      ((vh-ul)/(Ml-mh))*factor Mh vl b*factor mh ul a := by
  have hMl : 0 ≤ Ml := hml.trans (hm.trans (hm'.trans gap.le))
  have hhm : 0 ≤ m := hml.trans hm
  have hM0 := hMl.trans hM
  have hu0 := hul.trans hu
  have hv0 := hvl.trans hv
  have hb := ha.trans (har.trans hrb)
  have hd := div_box (sub_nonneg.mpr hgap) (sub_pos.mpr gap)
      (sub_le_sub hv hu') (sub_le_sub hv' hu)
      (sub_le_sub hM hm') (sub_le_sub hM' hm)
  have f1 := (factor_box hMl hvl hM hM' hv hv' ha).1
  have f2 := (factor_box hml hul hm hm' hu hu' hb).1
  have f3 := (factor_box hMl hvl hM hM' hv hv' hb).2
  have f4 := (factor_box hml hul hm hm' hu hu' ha).2
  have hw := width_bounds hhm hmu huv hvM (lt_of_le_of_lt hm' (gap.trans_le hM)) ha har hrb
  have kl : 0 ≤ (vl-uh)/(Mh-ml) :=
    div_nonneg (sub_nonneg.mpr hgap) (sub_nonneg.mpr (hm.trans (hm'.trans (gap.le.trans (hM.trans hM')))))
  have k : 0 ≤ (v-u)/(M-m) :=
    div_nonneg (sub_nonneg.mpr huv) (sub_nonneg.mpr (hmu.trans (huv.trans hvM)))
  have ku : 0 ≤ (vh-ul)/(Ml-mh) :=
    div_nonneg (sub_nonneg.mpr (hu.trans (huv.trans hv'))) (sub_nonneg.mpr gap.le)
  constructor
  · apply le_trans _ hw.1
    exact mul_le_mul (mul_le_mul hd.1 f1 (factor_nonneg hMl (hvl.trans (hv.trans hv')) ha) k)
      f2 (factor_nonneg hml (hul.trans (hu.trans hu')) hb)
      (mul_nonneg k (factor_nonneg hM0 hv0 ha))
  · apply hw.2.trans
    exact mul_le_mul (mul_le_mul hd.2 f3 (factor_nonneg hM0 hv0 hb) ku)
      f4 (factor_nonneg hhm hu0 ha)
      (mul_nonneg ku (factor_nonneg (hM0.trans hM') hvl hb))

theorem coord_unit {m M x r : ℝ} (hm : 0 ≤ m) (hmx : m ≤ x)
    (hxM : x ≤ M) (hmM : m < M) (hr : 0 ≤ r) :
    coord m M r x ≤ 1 := by
  have hM := hm.trans (hmx.trans hxM)
  have hx := hm.trans hmx
  have H := coord_width hm hmx hxM hmM hr
  have h0 : 0 ≤ ((M-x)/(M-m))*factor M M r*factor m x r :=
    mul_nonneg (mul_nonneg (div_nonneg (sub_nonneg.mpr hxM) (sub_nonneg.mpr hmM.le))
      (factor_nonneg hM hM hr)) (factor_nonneg hm hx hr)
  have e : coord m M r M = 1 := by
    unfold coord
    rw [div_self (sub_ne_zero.mpr hmM.ne'), div_self (ne_of_gt (show 0 < 1+r*M by positivity))]
    ring
  rw [e] at H
  linarith

noncomputable def wordImage : List ℕ → ℝ → ℝ
  | [], x => x
  | d::ds, x => 1/((d : ℝ)+wordImage ds x)

noncomputable def imageBox : List ℕ → ℝ → ℝ → ℝ × ℝ
  | [], a,b => (a,b)
  | d::ds,a,b => let z := imageBox ds a b; (1/((d : ℝ)+z.2),1/((d : ℝ)+z.1))

theorem imageBox_sound (w : List ℕ) {a b x : ℝ} (ha : 0 ≤ a)
    (hax : a ≤ x) (hxb : x ≤ b) (hw : ∀ d ∈ w, 0 < d) :
    0 ≤ (imageBox w a b).1 ∧ (imageBox w a b).1 ≤ wordImage w x ∧
    wordImage w x ≤ (imageBox w a b).2 := by
  induction w with
  | nil => exact ⟨ha,hax,hxb⟩
  | cons d ds ih =>
    have hd : (0 : ℝ) < d := by exact_mod_cast hw d (by simp)
    obtain ⟨h0,h1,h2⟩ := ih (fun n hn => hw n (List.mem_cons_of_mem _ hn))
    have hx0 := h0.trans h1
    have hb0 := hx0.trans h2
    simp only [imageBox,wordImage]
    exact ⟨by positivity,
      one_div_le_one_div_of_le (by positivity) (add_le_add_right h2 _),
      one_div_le_one_div_of_le (by positivity) (add_le_add_right h1 _)⟩

noncomputable def mobius (a b c d x : ℝ) := (a*x+b)/(c*x+d)

theorem mobius_diff {a b c d x y : ℝ}
    (hx : c*x+d ≠ 0) (hy : c*y+d ≠ 0) :
    mobius a b c d y - mobius a b c d x =
      (a*d-b*c)*(y-x)/((c*x+d)*(c*y+d)) := by
  unfold mobius
  apply (eq_div_iff (mul_ne_zero hx hy)).2
  rw [sub_mul]
  rw [mul_comm (c*x+d) (c*y+d), ← mul_assoc, div_mul_cancel₀ _ hy]
  rw [mul_comm (c*y+d) (c*x+d), ← mul_assoc, div_mul_cancel₀ _ hx]
  ring

/-- Normalizing by the oriented parent endpoints cancels the determinant.
The identity works for either sign; a decreasing orientation is then
reflected in physical coordinates. -/
theorem normalized_mobius {a b c d m M x : ℝ}
    (hc : 0 ≤ c) (hd : 0 < d) (hm : 0 ≤ m) (hmx : m ≤ x)
    (hxM : x ≤ M) (hmM : m < M) (hdet : a*d-b*c ≠ 0) :
    (mobius a b c d x - mobius a b c d m) /
      (mobius a b c d M - mobius a b c d m) = coord m M (c/d) x := by
  have hx := hm.trans hmx
  have hM := hx.trans hxM
  have hmx0 : c*m+d ≠ 0 := ne_of_gt (by positivity)
  have hxx0 : c*x+d ≠ 0 := ne_of_gt (by positivity)
  have hMM0 : c*M+d ≠ 0 := ne_of_gt (by positivity)
  have hgap : M-m ≠ 0 := sub_ne_zero.mpr hmM.ne'
  rw [mobius_diff hmx0 hxx0, mobius_diff hmx0 hMM0]
  unfold coord
  have h1 : 1+c/d*M ≠ 0 := ne_of_gt (by positivity)
  have h2 : 1+c/d*x ≠ 0 := ne_of_gt (by positivity)
  field_simp [hmx0,hxx0,hMM0,hgap,hdet,hd.ne',h1,h2] <;>
    field_simp [hmx0,hxx0,hMM0,hgap,hdet,hd.ne',h1,h2] <;> ring

#print axioms normalized_mobius
#print axioms coord_unit
#print axioms imageBox_sound
#print axioms width_box
#print axioms factor_box
#print axioms coord_box
#print axioms coord_shape_mono
#print axioms coord_width
#print axioms width_bounds

end Berstein.AdaptiveWidthGeometry
