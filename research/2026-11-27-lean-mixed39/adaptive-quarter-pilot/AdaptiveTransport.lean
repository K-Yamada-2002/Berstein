import AdaptiveQuarter
import Berstein.IntervalArithmetic

namespace Berstein.AdaptiveQuarter

open Berstein QBounds

def Qjoin (a b : QBounds) : QBounds := ⟨min a.lo b.lo, max a.hi b.hi⟩

def ratioAt (r : ℚ) (a x : QBounds) : QBounds :=
  ((point 1).add ((point r).mul a)).divPos
    ((point 1).add ((point r).mul x))

def ratioBox (shape a x : QBounds) : QBounds :=
  Qjoin (ratioAt shape.lo a x) (ratioAt shape.hi a x)

noncomputable def valueRatio (r a x : ℝ) : ℝ := (1+r*a)/(1+r*x)

theorem ratioAt_sound {r : ℚ} {a x : QBounds} {A X : ℝ}
    (hr : 0 ≤ r) (hX : 0 ≤ x.lo) (ha : a.mem A) (hx : x.mem X) :
    (ratioAt r a x).mem (valueRatio r A X) := by
  have hdiv : 0 < ((point 1).add ((point r).mul x)).lo := by
    simp only [QBounds.add, QBounds.point, QBounds.mul]
    exact add_pos_of_pos_of_nonneg (by norm_num)
      (by simp only [le_min_iff]; refine ⟨⟨?_, ?_⟩, ?_, ?_⟩ <;>
          apply mul_nonneg hr <;> (first | exact hX | exact hX.trans (by exact_mod_cast hx.1.trans hx.2)))
  exact divPos_sound _ _ _ _ (add_sound _ _ _ _ (by simpa using point_sound 1)
    (mul_sound _ _ _ _ (point_sound r) ha)) (add_sound _ _ _ _ (by simpa using point_sound 1)
    (mul_sound _ _ _ _ (point_sound r) hx)) hdiv

theorem valueRatio_mono_of {a x r s : ℝ} (hx : 0 ≤ x)
    (hrs : 0 ≤ r) (hle : r ≤ s) (hax : x ≤ a) :
    valueRatio r a x ≤ valueRatio s a x := by
  have rpos : 0 < 1+r*x := by nlinarith [mul_nonneg hrs hx]
  have spos : 0 < 1+s*x := by nlinarith [mul_nonneg (hrs.trans hle) hx]
  apply (div_le_div_iff₀ rpos spos).2
  nlinarith [mul_nonneg (sub_nonneg.mpr hle) (sub_nonneg.mpr hax)]

theorem valueRatio_antitone_of {a x r s : ℝ} (hx : 0 ≤ x)
    (hrs : 0 ≤ r) (hle : r ≤ s) (hax : a ≤ x) :
    valueRatio s a x ≤ valueRatio r a x := by
  have rpos : 0 < 1+r*x := by nlinarith [mul_nonneg hrs hx]
  have spos : 0 < 1+s*x := by nlinarith [mul_nonneg (hrs.trans hle) hx]
  apply (div_le_div_iff₀ spos rpos).2
  nlinarith [mul_nonneg (sub_nonneg.mpr hle) (sub_nonneg.mpr hax)]

theorem ratioBox_sound {shape a x : QBounds} {r A X : ℝ}
    (hs : shape.mem r) (hshape : 0 ≤ shape.lo)
    (hx0 : 0 ≤ x.lo) (ha : a.mem A) (hx : x.mem X) :
    (ratioBox shape a x).mem (valueRatio r A X) := by
  have hshape' : (0 : ℝ) ≤ (shape.lo : ℝ) := by exact_mod_cast hshape
  have hX : (0 : ℝ) ≤ X := (by exact_mod_cast hx0 : (0 : ℝ) ≤ (x.lo : ℝ)).trans hx.1
  have hi0 : 0 ≤ shape.hi := by exact_mod_cast hshape'.trans (hs.1.trans hs.2)
  have h1 := ratioAt_sound hshape hx0 ha hx
  have h2 := ratioAt_sound hi0 hx0 ha hx
  have hm1 : ((ratioBox shape a x).lo : ℝ) ≤ ((ratioAt shape.lo a x).lo : ℝ) := by
    exact_mod_cast (min_le_left _ _ : (ratioBox shape a x).lo ≤ _)
  have hm2 : ((ratioBox shape a x).lo : ℝ) ≤ ((ratioAt shape.hi a x).lo : ℝ) := by
    exact_mod_cast (min_le_right _ _ : (ratioBox shape a x).lo ≤ _)
  have hM1 : ((ratioAt shape.lo a x).hi : ℝ) ≤ ((ratioBox shape a x).hi : ℝ) := by
    exact_mod_cast (le_max_left _ _ : _ ≤ (ratioBox shape a x).hi)
  have hM2 : ((ratioAt shape.hi a x).hi : ℝ) ≤ ((ratioBox shape a x).hi : ℝ) := by
    exact_mod_cast (le_max_right _ _ : _ ≤ (ratioBox shape a x).hi)
  rcases le_total X A with h | h
  · exact ⟨hm1.trans (h1.1.trans (valueRatio_mono_of hX hshape' hs.1 h)),
      (valueRatio_mono_of hX (hshape'.trans hs.1) hs.2 h).trans (h2.2.trans hM2)⟩
  · exact ⟨hm2.trans (h2.1.trans (valueRatio_antitone_of hX (hshape'.trans hs.1) hs.2 h)),
      (valueRatio_antitone_of hX hshape' hs.1 h).trans (h1.2.trans hM1)⟩

noncomputable def coord (parity : Bool) (r a x : ℝ) : ℝ :=
  (if parity then -1 else 1) * (x-a)*valueRatio r a x

theorem coord_diff {parity : Bool} {r a x y : ℝ}
    (hr : 0 ≤ r) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    coord parity r a x - coord parity r a y =
      (if parity then -1 else 1) *
        ((x-y)*(valueRatio r a x * valueRatio r a y)) := by
  have px : 1+r*x ≠ 0 := ne_of_gt (by nlinarith [mul_nonneg hr hx])
  have py : 1+r*y ≠ 0 := ne_of_gt (by nlinarith [mul_nonneg hr hy])
  unfold coord valueRatio
  field_simp
  ring

def deltaBox (parity : Bool) (shape a x y : QBounds) (xa ya : Bool) : QBounds :=
  let rx := if xa then point 1 else ratioBox shape a x
  let ry := if ya then point 1 else ratioBox shape a y
  let base := (x.sub y).mul (rx.mul ry)
  if parity then base.neg else base

theorem deltaBox_sound {parity xa ya : Bool} {shape a x y : QBounds}
    {r A X Y : ℝ}
    (hs : shape.mem r) (h0 : 0 ≤ shape.lo)
    (ha : a.mem A) (hx : x.mem X) (hy : y.mem Y)
    (hx0 : 0 ≤ x.lo) (hy0 : 0 ≤ y.lo)
    (hxa : xa = true → X = A) (hya : ya = true → Y = A) :
    (deltaBox parity shape a x y xa ya).mem (coord parity r A X - coord parity r A Y) := by
  have r0 : 0 ≤ r := (by exact_mod_cast h0 : (0 : ℝ) ≤ (shape.lo : ℝ)).trans hs.1
  have X0 : 0 ≤ X := (by exact_mod_cast hx0 : (0 : ℝ) ≤ (x.lo : ℝ)).trans hx.1
  have Y0 : 0 ≤ Y := (by exact_mod_cast hy0 : (0 : ℝ) ≤ (y.lo : ℝ)).trans hy.1
  have rx : (if xa then point 1 else ratioBox shape a x).mem (valueRatio r A X) := by
    cases xa with
    | false => exact ratioBox_sound hs h0 hx0 ha hx
    | true =>
      change (point 1).mem _
      have p : 1+r*X ≠ 0 := ne_of_gt (by nlinarith [mul_nonneg r0 X0])
      rw [valueRatio, ← hxa rfl, div_self p]
      exact_mod_cast point_sound 1
  have ry : (if ya then point 1 else ratioBox shape a y).mem (valueRatio r A Y) := by
    cases ya with
    | false => exact ratioBox_sound hs h0 hy0 ha hy
    | true =>
      change (point 1).mem _
      have p : 1+r*Y ≠ 0 := ne_of_gt (by nlinarith [mul_nonneg r0 Y0])
      rw [valueRatio, ← hya rfl, div_self p]
      exact_mod_cast point_sound 1
  have h := mul_sound _ _ _ _ (sub_sound _ _ _ _ hx hy) (mul_sound _ _ _ _ rx ry)
  cases parity
  · rw [coord_diff r0 X0 Y0]
    simpa [deltaBox] using h
  · rw [coord_diff r0 X0 Y0]
    simpa [deltaBox, neg_one_mul] using neg_sound _ _ h


structure TransportTerm where
  x : Nat
  y : Nat
  weight : ℚ
  deriving Repr

def termLower (parity : Bool) (shape : QBounds) (a : Nat)
    (T : Nat → QBounds) (term : TransportTerm) : ℚ :=
  term.weight * (deltaBox parity shape (T a) (T term.x) (T term.y)
    (decide (term.x = a)) (decide (term.y = a))).lo

def transportLower (parity : Bool) (shape : QBounds) (a : Nat)
    (T : Nat → QBounds) (terms : List TransportTerm) : ℚ :=
  (terms.map (termLower parity shape a T)).sum

noncomputable def transportEval (F : Nat → ℝ) (terms : List TransportTerm) : ℝ :=
  (terms.map (fun t => (t.weight : ℝ) * (F t.x - F t.y))).sum

theorem transport_sound {parity : Bool} {shape : QBounds} {a : Nat}
    {T : Nat → QBounds} {t : Nat → ℝ} {r : ℝ} {terms : List TransportTerm}
    (hr : shape.mem r) (hr0 : 0 ≤ shape.lo)
    (ht : ∀ i, (T i).mem (t i)) (ht0 : ∀ i, 0 ≤ (T i).lo)
    (hw : ∀ k ∈ terms, 0 ≤ k.weight) :
    (transportLower parity shape a T terms : ℝ) ≤
      transportEval (coord parity r (t a) ∘ t) terms := by
  induction terms with
  | nil => simp [transportLower, transportEval]
  | cons k ks ih =>
    have d := deltaBox_sound (parity := parity) (xa := decide (k.x = a)) (ya := decide (k.y = a)) hr hr0 (ht a) (ht k.x) (ht k.y) (ht0 k.x) (ht0 k.y)
      (fun e => by simpa using congrArg t (of_decide_eq_true e))
      (fun e => by simpa using congrArg t (of_decide_eq_true e))
    have hw' : (0 : ℝ) ≤ (k.weight : ℝ) := by exact_mod_cast hw k (by simp)
    simp only [transportLower, transportEval, List.map_cons, List.sum_cons, Rat.cast_add]
    refine add_le_add ?_ (ih (fun m hm => hw m (by simp [hm])))
    simpa [termLower, Function.comp_def] using mul_le_mul_of_nonneg_left d.1 hw'

end Berstein.AdaptiveQuarter
