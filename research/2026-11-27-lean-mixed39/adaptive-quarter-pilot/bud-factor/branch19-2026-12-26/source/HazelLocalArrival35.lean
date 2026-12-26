import HazelBranch19
import AdaptiveWidthProjection

/-! Mathematical core of the local-arrival repair. The selected
child-height subinterval can be certified by endpoint inequalities:
the numerical search for first/last grid points is not trusted.
This layer is independent of the still-unported inverse donor census. -/
namespace Berstein.HazelLocalArrival35
open Berstein.AdaptiveWidth
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

noncomputable def affine (a b x : ℝ) : ℝ := (1-x)*a+x*b

theorem affine_mono {a b : ℝ} (hab : a≤b) : Monotone (affine a b) := by
  intro x y h
  unfold affine
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hab)]

theorem affine_bounds {a b a₀ a₁ b₀ b₁ x : ℝ}
    (ha₀ : a₀≤a) (ha₁ : a≤a₁) (hb₀ : b₀≤b) (hb₁ : b≤b₁)
    (hx : 0≤x) (hx' : x≤1) :
    affine a₀ b₀ x ≤ affine a b x ∧ affine a b x ≤ affine a₁ b₁ x := by
  unfold affine
  have H : 0≤1-x := by linarith
  constructor <;> gcongr

noncomputable def projection (a b c d r h : ℝ) : ℝ :=
  mix (affine a b h) (affine c d h) r

theorem projection_mono {a b c d r : ℝ}
    (hab : a≤b) (hcd : c≤d) (hr : 0≤r) :
    Monotone (projection a b c d r) := by
  intro x y h
  exact mix_le_mix (affine_mono hab h) (affine_mono hcd h) hr

noncomputable def lowEnvelope (a b c d r₀ r₁ h : ℝ) : ℝ :=
  min (projection a b c d r₀ h) (projection a b c d r₁ h)

noncomputable def highEnvelope (a b c d r₀ r₁ h : ℝ) : ℝ :=
  max (projection a b c d r₀ h) (projection a b c d r₁ h)

theorem low_mono {a b c d r₀ r₁ : ℝ} (hab : a≤b) (hcd : c≤d)
    (hr₀ : 0≤r₀) (hr₁ : 0≤r₁) : Monotone (lowEnvelope a b c d r₀ r₁) :=
  fun _ _ h => min_le_min (projection_mono hab hcd hr₀ h) (projection_mono hab hcd hr₁ h)

theorem high_mono {a b c d r₀ r₁ : ℝ} (hab : a≤b) (hcd : c≤d)
    (hr₀ : 0≤r₀) (hr₁ : 0≤r₁) : Monotone (highEnvelope a b c d r₀ r₁) :=
  fun _ _ h => max_le_max (projection_mono hab hcd hr₀ h) (projection_mono hab hcd hr₁ h)

theorem ratio_edges {x y r₀ r r₁ : ℝ} (hr₀ : 0≤r₀) (hl : r₀≤r) (hu : r≤r₁) :
    min (mix x y r₀) (mix x y r₁) ≤ mix x y r ∧
    mix x y r ≤ max (mix x y r₀) (mix x y r₁) := by
  by_cases h : x≤y
  · exact ⟨(min_le_left _ _).trans (mix_mono_ratio hr₀ hl h),
      (mix_mono_ratio (hr₀.trans hl) hu h).trans (le_max_right _ _)⟩
  · have h' : y≤x := le_of_not_ge h
    exact ⟨(min_le_right _ _).trans (mix_antitone_ratio (hr₀.trans hl) hu h'),
      (mix_antitone_ratio hr₀ hl h').trans (le_max_left _ _)⟩

theorem projection_enclosed {a b c d A₀ A₁ B₀ B₁ C₀ C₁ D₀ D₁ r₀ r r₁ h : ℝ}
    (ha : A₀≤a ∧ a≤A₁) (hb : B₀≤b ∧ b≤B₁)
    (hc : C₀≤c ∧ c≤C₁) (hd : D₀≤d ∧ d≤D₁)
    (hr₀ : 0≤r₀) (hl : r₀≤r) (hu : r≤r₁)
    (hh : 0≤h) (hh' : h≤1) :
    lowEnvelope A₀ B₀ C₀ D₀ r₀ r₁ h ≤ projection a b c d r h ∧
    projection a b c d r h ≤ highEnvelope A₁ B₁ C₁ D₁ r₀ r₁ h := by
  have hAB := affine_bounds ha.1 ha.2 hb.1 hb.2 hh hh'
  have hCD := affine_bounds hc.1 hc.2 hd.1 hd.2 hh hh'
  have L := (ratio_edges (x:=affine A₀ B₀ h) (y:=affine C₀ D₀ h) hr₀ hl hu).1
  have U := (ratio_edges (x:=affine A₁ B₁ h) (y:=affine C₁ D₁ h) hr₀ hl hu).2
  exact ⟨L.trans (mix_le_mix hAB.1 hCD.1 (hr₀.trans hl)),
    (mix_le_mix hAB.2 hCD.2 (hr₀.trans hl)).trans U⟩

/-- The search only has to return a closed interval and prove its two
cut tests. Strict outer comparisons are necessary; equality is retained. -/
theorem preimage_box_of_edges {L U : ℝ → ℝ} {lo hi left right a b q z : ℝ}
    (hL : Monotone L) (hU : Monotone U)
    (hql : lo≤q) (hqh : q≤hi)
    (hz : L q≤z ∧ z≤U q) (hn : a≤z ∧ z≤b)
    (hleft : left≤lo ∨ U left<a)
    (hright : hi≤right ∨ b<L right) :
    left≤q ∧ q≤right := by
  constructor
  · rcases hleft with h|h
    · exact h.trans hql
    · by_contra hn'
      have H := hU (le_of_lt (lt_of_not_ge hn'))
      linarith
  · rcases hright with h|h
    · exact hqh.trans h
    · by_contra hn'
      have H := hL (le_of_lt (lt_of_not_ge hn'))
      linarith

/-- The same certified box may be represented in either orientation. -/
theorem reflect_arrival {q l r : ℝ} (h : l≤q ∧ q≤r) :
    1-r≤1-q ∧ 1-q≤1-l := by constructor <;> linarith [h.1,h.2]

theorem raw_ratio_enclosed {r w t r₀ r₁ w₀ w₁ t₀ t₁ : ℝ}
    (hr : r₀≤r ∧ r≤r₁) (hw : w₀≤w ∧ w≤w₁) (ht : t₀≤t ∧ t≤t₁)
    (hr₀ : 0<r₀) (hw₀ : 0<w₀) (ht₀ : 0<t₀) :
    r₀*t₀/w₁ ≤ r*t/w ∧ r*t/w ≤ r₁*t₁/w₀ := by
  have hr' : 0<r := hr₀.trans_le hr.1
  have hw' : 0<w := hw₀.trans_le hw.1
  have ht' : 0<t := ht₀.trans_le ht.1
  have h1 : 0<w₁ := hw'.trans_le hw.2
  have h2 : 0<r₁ := hr'.trans_le hr.2
  have h3 : 0<t₁ := ht'.trans_le ht.2
  constructor
  · apply (div_le_div_iff₀ h1 hw').2
    gcongr <;> first | exact hr.1 | exact hr.2 | exact hw.1 | exact hw.2 | exact ht.1 | exact ht.2 | linarith [hw.2]
  · apply (div_le_div_iff₀ hw' hw₀).2
    gcongr <;> first | exact hr.1 | exact hr.2 | exact hw.1 | exact hw.2 | exact ht.1 | exact ht.2 | linarith [hw.2]

theorem swapped_ratio_enclosed {r w t r₀ r₁ w₀ w₁ t₀ t₁ : ℝ}
    (hr : r₀≤r ∧ r≤r₁) (hw : w₀≤w ∧ w≤w₁) (ht : t₀≤t ∧ t≤t₁)
    (hr₀ : 0<r₀) (hw₀ : 0<w₀) (ht₀ : 0<t₀) :
    w₀/(r₁*t₁) ≤ w/(r*t) ∧ w/(r*t) ≤ w₁/(r₀*t₀) := by
  have hr' : 0<r := hr₀.trans_le hr.1
  have hw' : 0<w := hw₀.trans_le hw.1
  have ht' : 0<t := ht₀.trans_le ht.1
  have h2 : 0<r₁ := hr'.trans_le hr.2
  have h3 : 0<t₁ := ht'.trans_le ht.2
  constructor
  · apply (div_le_div_iff₀ (mul_pos h2 h3) (mul_pos hr' ht')).2
    gcongr <;> first | exact hr.1 | exact hr.2 | exact hw.1 | exact hw.2 | exact ht.1 | exact ht.2 | linarith [hw.2]
  · apply (div_le_div_iff₀ (mul_pos hr' ht') (mul_pos hr₀ ht₀)).2
    gcongr <;> first | exact hr.1 | exact hr.2 | exact hw.1 | exact hw.2 | exact ht.1 | exact ht.2 | linarith [hw.2]

#print axioms projection_enclosed
#print axioms preimage_box_of_edges
#print axioms raw_ratio_enclosed
#print axioms swapped_ratio_enclosed
end Berstein.HazelLocalArrival35
