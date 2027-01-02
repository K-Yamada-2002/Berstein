import HazelFineAxis19

/-! Compare endpoints in the same source cylinder before mixing the two
arms. In particular, the common shape is NOT chosen independently
for each of the two successor bands. -/
namespace Berstein.HazelCommonSource19
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry
open Berstein.AdaptiveHazelTraceCheck

def negateB (x : Bnd) : Bnd := (-x.2,-x.1)
def subB (x y : Bnd) : Bnd := (x.1-y.2,x.2-y.1)

theorem negate_sound {b : Bnd} {x : ℝ} (h : Encl b x) :
    Encl (negateB b) (-x) := by
  exact ⟨by simpa [negateB] using neg_le_neg h.2,
    by simpa [negateB] using neg_le_neg h.1⟩

theorem sub_sound {b c : Bnd} {x y : ℝ} (hx : Encl b x) (hy : Encl c y) :
    Encl (subB b c) (x-y) := by
  exact ⟨by simpa [subB] using sub_le_sub hx.1 hy.2,
    by simpa [subB] using sub_le_sub hx.2 hy.1⟩

/-- Same-source signed difference, with a correlated width bound whenever
the endpoint intervals establish their order. Only overlapping endpoint
enclosures fall back to the older independent coordinate bounds. -/
def sourceDiff (mb Mb xb yb : Bnd) (a b : Rat) : Bnd :=
  if yb.2 ≤ xb.1 then widthB mb Mb yb xb a b
  else if xb.2 ≤ yb.1 then negateB (widthB mb Mb xb yb a b)
  else subB ((coord mb Mb xb a).1,(coord mb Mb xb b).2)
      ((coord mb Mb yb a).1,(coord mb Mb yb b).2)

theorem source_diff_sound {m M x y r : ℝ} {mb Mb xb yb : Bnd} {a b : Rat}
    (hm : Encl mb m) (hM : Encl Mb M) (hx : Encl xb x) (hy : Encl yb y)
    (hm0 : 0≤mb.1) (hx0 : 0≤xb.1) (hy0 : 0≤yb.1)
    (gap : mb.2<Mb.1) (hmx : m≤x) (hxM : x≤M) (hmy : m≤y) (hyM : y≤M)
    (ha : 0≤a) (har : (a:ℝ)≤r) (hrb : r≤(b:ℝ)) :
    Encl (sourceDiff mb Mb xb yb a b)
      (AdaptiveWidthGeometry.coord m M r x-AdaptiveWidthGeometry.coord m M r y) := by
  unfold sourceDiff
  split
  · rename_i h
    have h' : (yb.2:ℝ)≤xb.1 := by exact_mod_cast h
    exact width_encl hm hM hy hx hm0 hy0 hx0 gap h hmy
      (hy.2.trans (h'.trans hx.1)) hxM ha har hrb
  · split
    · rename_i h
      have h' : (xb.2:ℝ)≤yb.1 := by exact_mod_cast h
      have H := width_encl hm hM hx hy hm0 hx0 hy0 gap h hmx
        (hx.2.trans (h'.trans hy.1)) hyM ha har hrb
      have hn := negate_sound H
      convert hn using 1 <;> ring
    · have hX := AdaptiveBudPacket.ends_encl hm hM hx hx hm0 hx0 hx0 gap hmx le_rfl hxM ha har hrb
      have hY := AdaptiveBudPacket.ends_encl hm hM hy hy hm0 hy0 hy0 gap hmy le_rfl hyM ha har hrb
      exact sub_sound ⟨hX.1,hX.2.1⟩ ⟨hY.1,hY.2.1⟩

/-- Couple two convex combinations by matching their weights.
This decomposition only needs three same-source differences, rather
than four independent endpoint coordinates. -/
theorem knot_diff_left {u v x y k l : ℝ} (h : k≤l) :
    ((208-k)*u+k*v)/208 - ((208-l)*x+l*y)/208 =
      ((208-l)*(u-x)+k*(v-y)+(l-k)*(u-y))/208 := by ring

theorem knot_diff_right {u v x y k l : ℝ} (h : l≤k) :
    ((208-k)*u+k*v)/208 - ((208-l)*x+l*y)/208 =
      ((208-k)*(u-x)+l*(v-y)+(k-l)*(v-x))/208 := by ring

def weighted3 (u v w : Bnd) (a b c : Rat) : Bnd :=
  ((a*u.1+b*v.1+c*w.1)/208,(a*u.2+b*v.2+c*w.2)/208)

theorem weighted3_sound {u v w : Bnd} {x y z : ℝ} {a b c : Rat}
    (hu : Encl u x) (hv : Encl v y) (hw : Encl w z)
    (ha : 0≤a) (hb : 0≤b) (hc : 0≤c) :
    Encl (weighted3 u v w a b c) (((a:ℝ)*x+b*y+c*z)/208) := by
  have ha' : (0:ℝ)≤a := by exact_mod_cast ha
  have hb' : (0:ℝ)≤b := by exact_mod_cast hb
  have hc' : (0:ℝ)≤c := by exact_mod_cast hc
  unfold weighted3 Encl AdaptiveBudPacket.Encl
  push_cast
  constructor <;> apply div_le_div_of_nonneg_right _ (by norm_num)
  · exact add_le_add (add_le_add (mul_le_mul_of_nonneg_left hu.1 ha')
        (mul_le_mul_of_nonneg_left hv.1 hb')) (mul_le_mul_of_nonneg_left hw.1 hc')
  · exact add_le_add (add_le_add (mul_le_mul_of_nonneg_left hu.2 ha')
        (mul_le_mul_of_nonneg_left hv.2 hb')) (mul_le_mul_of_nonneg_left hw.2 hc')

def knotDiff (mb Mb ub vb xb yb : Bnd) (a b : Rat) (k l : Nat) : Bnd :=
  let p := sourceDiff mb Mb ub xb a b
  let q := sourceDiff mb Mb vb yb a b
  if k≤l then weighted3 p q (sourceDiff mb Mb ub yb a b) (208-(l:Rat)) k (l-k:Rat)
  else weighted3 p q (sourceDiff mb Mb vb xb a b) (208-(k:Rat)) l (k-l:Rat)

theorem knot_diff_sound {m M u v x y r : ℝ} {mb Mb ub vb xb yb : Bnd} {a b : Rat} {k l : Nat}
    (hm : Encl mb m) (hM : Encl Mb M) (hu : Encl ub u) (hv : Encl vb v)
    (hx : Encl xb x) (hy : Encl yb y) (hm0 : 0≤mb.1) (hu0 : 0≤ub.1)
    (hv0 : 0≤vb.1) (hx0 : 0≤xb.1) (hy0 : 0≤yb.1) (gap : mb.2<Mb.1)
    (hmu : m≤u) (huM : u≤M) (hmv : m≤v) (hvM : v≤M)
    (hmx : m≤x) (hxM : x≤M) (hmy : m≤y) (hyM : y≤M)
    (ha : 0≤a) (har : (a:ℝ)≤r) (hrb : r≤(b:ℝ)) (hk : k≤208) (hl : l≤208) :
    Encl (knotDiff mb Mb ub vb xb yb a b k l)
      (realKnot (AdaptiveWidthGeometry.coord m M r u) (AdaptiveWidthGeometry.coord m M r v) k -
       realKnot (AdaptiveWidthGeometry.coord m M r x) (AdaptiveWidthGeometry.coord m M r y) l) := by
  have p := source_diff_sound hm hM hu hx hm0 hu0 hx0 gap hmu huM hmx hxM ha har hrb
  have q := source_diff_sound hm hM hv hy hm0 hv0 hy0 gap hmv hvM hmy hyM ha har hrb
  unfold knotDiff realKnot
  split
  · rename_i h
    have hl' : (l:ℚ)≤208 := by exact_mod_cast hl
    have h' : (k:ℚ)≤l := by exact_mod_cast h
    have H := weighted3_sound p q (source_diff_sound hm hM hu hy hm0 hu0 hy0 gap hmu huM hmy hyM ha har hrb)
      (sub_nonneg.mpr hl') (by positivity : (0:ℚ)≤k) (sub_nonneg.mpr h')
    rw [knot_diff_left (by exact_mod_cast h)]
    convert H using 1 <;> push_cast <;> ring
  · rename_i h
    have hk' : (k:ℚ)≤208 := by exact_mod_cast hk
    have h' : (l:ℚ)≤k := by exact_mod_cast (le_of_not_ge h : l≤k)
    have H := weighted3_sound p q (source_diff_sound hm hM hv hx hm0 hv0 hx0 gap hmv hvM hmx hxM ha har hrb)
      (sub_nonneg.mpr hk') (by positivity : (0:ℚ)≤l) (sub_nonneg.mpr h')
    rw [knot_diff_right (by exact_mod_cast (le_of_not_ge h : l≤k))]
    convert H using 1 <;> push_cast <;> ring

#print axioms source_diff_sound
#print axioms knot_diff_sound
end Berstein.HazelCommonSource19
