import HazelChartSemantics
import HazelEntryGeometry
import AdaptiveBudSound
import WidthBernstein

/-! Reuse the Bud rational Möbius bounds unchanged, with Hazel's certified
chart and its own 208-point height grid. -/
namespace Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry
open HallRay.ContinuedFraction
abbrev Bnd := AdaptiveBudPacket.Bnd
abbrev Seg := AdaptiveBudPacket.Seg
abbrev Q := AdaptiveBudPacket.Q
abbrev Encl := AdaptiveBudPacket.Encl
abbrev coord := AdaptiveBudPacket.coord
def bernWidthB (mb Mb ub vb : Bnd) (a b : Rat) : Bnd :=
  ((vb.1-ub.2)/(Mb.2-mb.1)*WidthBernstein.coeffLo a b mb.1 Mb.1 ub.2 vb.2,
   (vb.2-ub.1)/(Mb.1-mb.2)*WidthBernstein.coeffHi a b mb.2 Mb.2 ub.1 vb.1)

def widthB (mb Mb ub vb : Bnd) (a b : Rat) : Bnd :=
  let old := AdaptiveBudPacket.widthB mb Mb ub vb a b
  let new := bernWidthB mb Mb ub vb a b
  (max old.1 new.1,min old.2 new.2)

theorem width_encl {m M u v r : ℝ} {mb Mb ub vb : Bnd} {a b : Rat}
    (hm : Encl mb m) (hM : Encl Mb M) (hu : Encl ub u) (hv : Encl vb v)
    (hm0 : 0 ≤ mb.1) (hu0 : 0 ≤ ub.1) (hv0 : 0 ≤ vb.1)
    (gap : mb.2 < Mb.1) (vgap : ub.2 ≤ vb.1)
    (hmu : m ≤ u) (huv : u ≤ v) (hvM : v ≤ M)
    (ha : 0 ≤ a) (har : (a : ℝ) ≤ r) (hrb : r ≤ (b : ℝ)) :
    Encl (widthB mb Mb ub vb a b)
      (AdaptiveWidthGeometry.coord m M r v - AdaptiveWidthGeometry.coord m M r u) := by
  have ho := AdaptiveBudPacket.width_encl hm hM hu hv hm0 hu0 hv0 gap vgap hmu huv hvM ha har hrb
  have hn := WidthBernstein.width_bernstein
    (by exact_mod_cast hm0) hm.1 hm.2 hM.1 hM.2 hu.1 hu.2 hv.1 hv.2
    (by exact_mod_cast hu0) (by exact_mod_cast hv0) (by exact_mod_cast gap) (by exact_mod_cast vgap)
    hmu huv hvM (by exact_mod_cast ha) har hrb
  have hnew : Encl (bernWidthB mb Mb ub vb a b)
      (AdaptiveWidthGeometry.coord m M r v - AdaptiveWidthGeometry.coord m M r u) := by
    unfold Encl AdaptiveBudPacket.Encl bernWidthB
    simp only [Rat.cast_mul,Rat.cast_div,Rat.cast_sub,WidthBernstein.coeffLo,WidthBernstein.coeffHi,
      WidthBernstein.p0,WidthBernstein.p1,Rat.cast_min,Rat.cast_max,Rat.cast_add,Rat.cast_one,Rat.cast_ofNat]
    simpa [WidthBernstein.coeffLo,WidthBernstein.coeffHi,WidthBernstein.p0,WidthBernstein.p1] using hn
  unfold Encl AdaptiveBudPacket.Encl widthB
  simp only [Rat.cast_max,Rat.cast_min]
  exact ⟨max_le ho.1 hnew.1, le_min ho.2 hnew.2⟩

abbrev reflect := AdaptiveBudPacket.reflect
abbrev mix := AdaptiveBudPacket.mix
abbrev EndBounds := AdaptiveBudPacket.EndBounds
abbrev sides := HazelChart.data
abbrev edge := ExactTailChart.edge sides
abbrev walk := ExactTailChart.walk sides
abbrev choice := ExactTailChart.choice sides
abbrev child := ExactTailChart.child sides
noncomputable abbrev exactLo (i : Nat) := sides[i]!.lo.val
noncomputable abbrev exactHi (i : Nat) := sides[i]!.hi.val
noncomputable abbrev endpoint := ExactTailChart.endpoint sides
abbrev childBoxes := HazelEntryGeometry.childBoxes
noncomputable abbrev actualChild (w : List Nat) (l h : ℝ) := AdaptiveBudPacket.actualChild w l h

def cut (k : Int) : Rat :=
  if k ≤ 0 then HazelChart.cuts[(419+k).toNat]! else 1/HazelChart.cuts[(419-k).toNat]!

def rowId (k : Int) (i j parity : Nat) : Nat :=
  ((2*(if k < 0 then i*42+j else j*42+i)+parity+1)*419 : Int).toNat
    - (if k < 0 then (-k).toNat else (k+1).toNat)

def knot (z : Seg) (k : Nat) (upper : Bool) : Rat :=
  let a := if upper then z.1.2 else z.1.1
  let b := if upper then z.2.2 else z.2.1
  ((208-k)*a+k*b)/208

noncomputable def actualAxis (i : Nat) (w : List Nat) (j : Nat) (r : ℝ) : ℝ × ℝ :=
  let c := actualChild w (exactLo j) (exactHi j)
  (AdaptiveWidthGeometry.coord (exactLo i) (exactHi i) r c.1,
    AdaptiveWidthGeometry.coord (exactLo i) (exactHi i) r c.2)

theorem exact_data_enclosed {i : Nat} (hi : i < 42) :
    Encl sides[i]!.loBox (exactLo i) ∧ Encl sides[i]!.hiBox (exactHi i) := by
  have hh : i < sides.size := by simpa [HazelChart.n_states] using hi
  exact ⟨(HazelEntryGeometry.state_boxes hh).1, (HazelEntryGeometry.state_boxes hh).2.1⟩

theorem endpoint_order {i : Nat} (hi : i < 42) :
    0 ≤ exactLo i ∧ exactLo i ≤ exactHi i ∧ exactHi i ≤ 1 := by
  have hh : i < sides.size := by simpa [HazelChart.n_states] using hi
  obtain ⟨h1,h2,h3⟩ := ExactTailChart.endpoint_order HazelChart.checked hh
  exact ⟨h1,h2.le,h3⟩

theorem state_size {i : Nat} (hi : i < 42) : i < sides.size := by simpa [HazelChart.n_states] using hi
theorem edge_state {i d j : Nat} (he : edge i d = some j) :
    i < 42 ∧ 0 < d ∧ j < 42 := by
  have H : i < sides.size ∧ 1 ≤ d ∧ d ≤ 3 := by
    unfold edge ExactTailChart.edge at he
    split at he
    · assumption
    · contradiction
  have J := (ExactTailChart.edge_bounds HazelChart.checked H.1 he).1
  exact ⟨by simpa [HazelChart.n_states] using H.1,by omega,by simpa [HazelChart.n_states] using J⟩

def legal (i : Nat) (w : List Nat) (j : Nat) : Bool :=
  match walk i w with
  | none => false
  | some k => j == k || sides[k]!.restrictTo == some j

theorem walk_digits {i j : Nat} {w : List Nat} (h : walk i w = some j) :
    ∀ d ∈ w, 0 < d := by
  induction w generalizing i j with
  | nil => simp
  | cons a w ih =>
    change (edge i a).bind (fun k => walk k w) = some j at h
    cases he : edge i a with
    | none => simp [he] at h
    | some k =>
      have hw : walk k w = some j := by simpa [he] using h
      intro d hd
      rcases List.mem_cons.mp hd with rfl|hd
      · exact (edge_state he).2.1
      · exact ih hw d hd

theorem legal_digits {i j : Nat} {w : List Nat} (h : legal i w j = true) :
    ∀ d ∈ w, 0 < d := by
  unfold legal at h
  split at h
  · contradiction
  · rename_i k hk
    exact walk_digits hk

theorem walk_valid_state {i j : Nat} {w : List Nat} (hi : i < 42)
    (hw : walk i w = some j) : j < 42 := by
  induction w generalizing i j with
  | nil => exact (Option.some.inj hw) ▸ hi
  | cons d w ih =>
    change (edge i d).bind (fun k => walk k w) = some j at hw
    cases he : edge i d with
    | none => simp [he] at hw
    | some k => exact ih (edge_state he).2.2 (by simpa [he] using hw)

theorem word_hull {i j : Nat} {w : List Nat} (hi : i < 42)
    (hw : walk i w = some j) {x : ℝ} (hx : exactLo j ≤ x ∧ x ≤ exactHi j) :
    j < 42 ∧ exactLo i ≤ wordImage w x ∧ wordImage w x ≤ exactHi i := by
  induction w generalizing i j x with
  | nil =>
    have e : i=j := Option.some.inj hw
    subst j
    exact ⟨hi,hx⟩
  | cons d w ih =>
    change (edge i d).bind (fun k => walk k w) = some j at hw
    cases he : edge i d with
    | none => simp [he] at hw
    | some k =>
      have H := edge_state he
      obtain ⟨hj,hh⟩ := ih H.2.2 (by simpa [he] using hw) hx
      have E := ExactTailChart.edge_maps_hull HazelChart.checked (state_size hi)
        (d := ⟨d,H.2.1⟩) he hh
      exact ⟨hj,E⟩

theorem legal_word_hull {i j : Nat} {w : List Nat} (hi : i < 42)
    (hw : legal i w j = true) {x : ℝ} (hx : exactLo j ≤ x ∧ x ≤ exactHi j) :
    exactLo i ≤ wordImage w x ∧ wordImage w x ≤ exactHi i := by
  unfold legal at hw
  split at hw
  · contradiction
  · rename_i k hk
    simp only [Bool.or_eq_true,beq_iff_eq] at hw
    rcases hw with rfl|h
    · exact (word_hull hi hk hx).2
    · have hk' := walk_valid_state hi hk
      have H := ExactTailChart.restriction_sound HazelChart.checked HazelChart.checked_shapes (state_size hk') h
      exact (word_hull hi hk ⟨H.2.2.2.1.trans hx.1,hx.2.trans H.2.2.2.2.1⟩).2

theorem append_image (u v : List Nat) (x : ℝ) :
    wordImage (u++v) x = wordImage u (wordImage v x) := by
  induction u with
  | nil => rfl
  | cons a as ih => simp [wordImage,ih]

theorem walk_shape {i j : Nat} {w : List Nat} (hi : i < 42)
    (hw : walk i w = some j) {r : ℝ} (hr : Encl sides[i]!.shape r) :
    j < 42 ∧ Encl sides[j]!.shape (wordImage w.reverse r) := by
  induction w generalizing i j r with
  | nil =>
    have h : i=j := Option.some.inj hw
    subst j
    exact ⟨hi,hr⟩
  | cons d w ih =>
    change (edge i d).bind (fun k => walk k w) = some j at hw
    cases he : edge i d with
    | none => simp [he] at hw
    | some k =>
      have H := edge_state he
      have hshape := ExactTailChart.shape_step HazelChart.checked_shapes (state_size hi) he hr
      have E := ih H.2.2 (by simpa [he] using hw) hshape
      simpa [List.reverse_cons,append_image,wordImage] using E

theorem legal_shape {i j : Nat} {w : List Nat} (hi : i < 42)
    (hw : legal i w j = true) {r : ℝ} (hr : Encl sides[i]!.shape r) :
    Encl sides[j]!.shape (wordImage w.reverse r) := by
  unfold legal at hw
  split at hw
  · contradiction
  · rename_i k hk
    have H := walk_shape hi hk hr
    simp only [Bool.or_eq_true,beq_iff_eq] at hw
    rcases hw with he|he
    · simpa [he] using H.2
    · exact (ExactTailChart.restriction_sound HazelChart.checked HazelChart.checked_shapes (state_size H.1) he).2.2.1 _ H.2

def greedyFollow (i : Nat) (low : Bool) : List Nat → Option (Nat × Bool)
  | [] => some (i,low)
  | d::ds => if d = choice i low then greedyFollow (child i low) (!low) ds else none

theorem greedy_follow_value {i j : Nat} {low low' : Bool} {w : List Nat}
    (hi : i < 42) (h : greedyFollow i low w = some (j,low')) :
    j < 42 ∧ wordImage w (endpoint j low') = endpoint i low := by
  induction w generalizing i low with
  | nil =>
    simp [greedyFollow] at h
    obtain ⟨rfl,rfl⟩ := h
    exact ⟨hi,rfl⟩
  | cons d ds ih =>
    unfold greedyFollow at h
    split at h
    · rename_i hd
      have H := ExactTailChart.choices_valid HazelChart.checked (state_size hi) low
      have hj' : child i low < 42 := by simpa [HazelChart.n_states] using H.2.1
      obtain ⟨hj,he⟩ := ih hj' h
      refine ⟨hj,?_⟩
      rw [wordImage,he,hd]
      exact (ExactTailChart.step_exact HazelChart.checked (state_size hi) low).symm
    · contradiction

def endpointQuad (i : Nat) (low : Bool) : ExactTailChart.Quad :=
  if low then sides[i]!.lo else sides[i]!.hi

theorem endpointQuad_eq (i : Nat) (low : Bool) : (endpointQuad i low).val = endpoint i low := by
  cases low <;> rfl

def extremeFlag (i : Nat) (w : List Nat) (j : Nat) (low : Bool) : Bool :=
  match greedyFollow i low w with
  | none => false
  | some (s,t) => (endpointQuad s t).sameCheck (endpointQuad j t)

theorem restricted_greedy_value {i k j : Nat} {low low' : Bool} {w : List Nat}
    (hi : i < 42) (h : greedyFollow i low w = some (k,low'))
    (hr : (endpointQuad k low').sameCheck (endpointQuad j low') = true) :
    wordImage w (endpoint j low') = endpoint i low := by
  obtain ⟨hk,he⟩ := greedy_follow_value hi h
  have H := ExactTailChart.Quad.same_sound hr
  rw [endpointQuad_eq,endpointQuad_eq] at H
  rwa [← H]

def axisCheck (i : Nat) (w : List Nat) (j : Nat) : Bool :=
  let s := sides[i]!
  let (ub,vb) := childBoxes w j
  0 ≤ s.loBox.1 && s.loBox.2 < s.hiBox.1 &&
  0 ≤ ub.1 && 0 ≤ vb.1 && ub.2 ≤ vb.1 && 0 ≤ s.shape.1

/-- Intersect ratio-factor bounds with the already proved coordinate
enclosures. Full captured arms attain width exactly one. -/
def tighten (x0 x1 : Seg) (w : Bnd) : Bnd :=
  (max w.1 (x0.2.1-x1.1.2),min w.2 (x1.2.2-x0.1.1))

def axisAt (i : Nat) (w : List Nat) (j : Nat) (shape : Bnd) : Seg × Seg × Bnd :=
  let s := sides[i]!
  let (ub,vb) := childBoxes w j
  let (a,b) := shape
  let low := extremeFlag i w j true
  let high := extremeFlag i w j false
  let seg (r:Rat) : Seg :=
    (if low then (0,0) else coord s.loBox s.hiBox ub r,
      if high then (1,1) else coord s.loBox s.hiBox vb r)
  let x0 := seg a
  let x1 := seg b
  (x0,x1,tighten x0 x1 (widthB s.loBox s.hiBox ub vb a b))

noncomputable def realKnot (u v : ℝ) (k : Nat) : ℝ := ((208-(k : ℝ))*u+k*v)/208

theorem knot_bounds {z0 z1 : Seg} {u v : ℝ} (h : EndBounds z0 z1 u v)
    {k : Nat} (hk : k ≤ 208) :
    (knot z0 k false : ℝ) ≤ realKnot u v k ∧ realKnot u v k ≤ (knot z1 k true : ℝ) := by
  have hk' : (k : ℝ) ≤ 208 := by exact_mod_cast hk
  have hn : (0 : ℝ) ≤ k := by positivity
  have hd : (0 : ℝ) ≤ 208-(k : ℝ) := by linarith
  unfold realKnot knot
  simp only [Bool.false_eq_true, if_false, if_true, Rat.cast_div, Rat.cast_mul,
    Rat.cast_sub,Rat.cast_add,Rat.cast_ofNat,Rat.cast_natCast]
  constructor <;> apply div_le_div_of_nonneg_right _ (by norm_num)
  · exact add_le_add (mul_le_mul_of_nonneg_left h.1 hd) (mul_le_mul_of_nonneg_left h.2.2.1 hn)
  · exact add_le_add (mul_le_mul_of_nonneg_left h.2.1 hd) (mul_le_mul_of_nonneg_left h.2.2.2 hn)

theorem donor_projection {x0 x1 y0 y1 : Seg} {u v u' v' r : ℝ}
    (hx : EndBounds x0 x1 u v) (hy : EndBounds y0 y1 u' v')
    {a b : Nat} (ha : a ≤ 208) (hb : b ≤ 208)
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


noncomputable def affineBand (u v u' v' r q : ℝ) :=
  AdaptiveWidth.mix u u' r + AdaptiveWidth.mix (v-u) (v'-u') r*q

/-- The child band is an affine copy of the parent's weighted projection.
No searching or topological argument is involved in the coordinate change. -/
theorem affine_projection {u v u' v' r q : ℝ} (hr : 0 ≤ r) :
    AdaptiveWidth.mix (u+(v-u)*q) (u'+(v'-u')*q) r = affineBand u v u' v' r q := by
  unfold affineBand AdaptiveWidth.mix
  have h : 1+r ≠ 0 := by linarith
  field_simp [h]
  ring

theorem realKnot_affine (u v : ℝ) (k : Nat) :
    realKnot u v k = u+(v-u)*(k/208:ℝ) := by
  unfold realKnot
  ring

theorem affine_positive {u v u' v' r : ℝ} (hu : u < v) (hv : u' < v') (hr : 0 ≤ r) :
    0 < AdaptiveWidth.mix (v-u) (v'-u') r := by
  unfold AdaptiveWidth.mix
  have hx := sub_pos.mpr hu
  have hy := sub_pos.mpr hv
  positivity

theorem inverse_child_band {u v u' v' r x : ℝ} {a b : Nat}
    (hu : u < v) (hv : u' < v') (hr : 0 ≤ r)
    (hl : AdaptiveWidth.mix (realKnot u v a) (realKnot u' v' a) r ≤ x)
    (hh : x ≤ AdaptiveWidth.mix (realKnot u v b) (realKnot u' v' b) r) :
    ∃ q : ℝ, (a/208:ℝ) ≤ q ∧ q ≤ (b/208:ℝ) ∧ affineBand u v u' v' r q = x := by
  let w := AdaptiveWidth.mix (v-u) (v'-u') r
  let l := AdaptiveWidth.mix u u' r
  have hw : 0 < w := affine_positive hu hv hr
  let q := (x-l)/w
  rw [realKnot_affine,realKnot_affine,affine_projection hr] at hl hh
  unfold affineBand at hl hh
  refine ⟨q, ?_, ?_, ?_⟩
  · apply (le_div_iff₀ hw).2
    change (a/208:ℝ)*w ≤ x-l
    linarith [show w = _ from rfl, show l = _ from rfl]
  · apply (div_le_iff₀ hw).2
    change x-l ≤ (b/208:ℝ)*w
    linarith [show w = _ from rfl, show l = _ from rfl]
  · unfold affineBand q
    change l+w*((x-l)/w) = x
    rw [mul_comm w, div_mul_cancel₀ _ hw.ne']
    ring

/-- Substituting the child width ratio into its pair coordinate commutes
with mapping back into the parent, for arbitrary child points. -/
theorem child_mix_commutes {u v u' v' r p q : ℝ}
    (hu : u < v) (hv : u' < v') (hr : 0 ≤ r) :
    affineBand u v u' v' r (AdaptiveWidth.mix p q (r*(v'-u')/(v-u))) =
      AdaptiveWidth.mix (u+(v-u)*p) (u'+(v'-u')*q) r := by
  have hx := sub_pos.mpr hu
  have hy := sub_pos.mpr hv
  have h1 : 1+r ≠ 0 := by positivity
  have h2 : 1+r*(v'-u')/(v-u) ≠ 0 := by positivity
  unfold affineBand AdaptiveWidth.mix
  field_simp [h1,h2,hx.ne'] <;> ring

theorem mix_reflect {p q t : ℝ} (ht : 0 ≤ t) :
    AdaptiveWidth.mix (1-p) (1-q) t = 1-AdaptiveWidth.mix p q t := by
  unfold AdaptiveWidth.mix
  field_simp [show 1+t ≠ 0 by positivity]
  ring

theorem mix_swap {p q t : ℝ} (ht : 0 < t) :
    AdaptiveWidth.mix q p (1/t) = AdaptiveWidth.mix p q t := by
  unfold AdaptiveWidth.mix
  have h1 : 1+t ≠ 0 := by positivity
  have h2 : 1+1/t ≠ 0 := by positivity
  field_simp [h1,h2,ht.ne'] <;> ring

theorem finite_cut_landing (f : Int → ℝ) (k : Int) (n : Nat) {x : ℝ}
    (hn : 0 < n) (hl : f k ≤ x) (hh : x ≤ f (k+n)) :
    ∃ j < n, f (k+j) ≤ x ∧ x ≤ f (k+j+1) := by
  induction n generalizing k with
  | zero => omega
  | succ n ih =>
    by_cases H : x ≤ f (k+1)
    · exact ⟨0,by omega,by simpa using hl,by simpa using H⟩
    · have hn' : 0 < n := by
        by_contra! h
        have hn0 : n=0 := by omega
        subst n
        exact H (by simpa using hh)
      obtain ⟨j,hj,ha,hb⟩ := ih (k+1) hn' (le_of_lt (lt_of_not_ge H))
        (by simpa [add_assoc,add_comm,add_left_comm] using hh)
      refine ⟨j+1,by omega,?_,?_⟩
      · simpa [add_assoc,add_comm,add_left_comm] using ha
      · simpa [add_assoc,add_comm,add_left_comm] using hb


#print axioms inverse_child_band
#print axioms legal_word_hull
#print axioms legal_shape
#print axioms restricted_greedy_value
#print axioms donor_projection
end Berstein.AdaptiveHazelPacket
