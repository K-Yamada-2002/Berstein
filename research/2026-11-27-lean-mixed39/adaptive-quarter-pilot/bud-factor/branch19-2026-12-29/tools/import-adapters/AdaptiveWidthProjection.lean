import AdaptiveWidthGeometry

namespace Berstein.AdaptiveWidth

/-- Position of the sum of two normalized cylinder coordinates,
when the (positive) parent widths have ratio t. -/
noncomputable def mix (x y t : ℝ) : ℝ := (x+t*y)/(1+t)

theorem mix_le_mix {x x' y y' t : ℝ} (hx : x ≤ x') (hy : y ≤ y') (ht : 0 ≤ t) :
    mix x y t ≤ mix x' y' t := by
  unfold mix
  exact div_le_div_of_nonneg_right (add_le_add hx (mul_le_mul_of_nonneg_left hy ht))
    (by linarith)

theorem mix_shift {x y a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    mix x y b - mix x y a = (b-a)*(y-x)/((1+a)*(1+b)) := by
  unfold mix
  have haa : 1+a ≠ 0 := by linarith
  have hbb : 1+b ≠ 0 := by linarith
  field_simp [haa,hbb]
  ring

theorem mix_mono_ratio {x y a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hxy : x ≤ y) :
    mix x y a ≤ mix x y b := by
  have hb : 0 ≤ b := ha.trans hab
  have hp : 0 ≤ (b-a)*(y-x)/((1+a)*(1+b)) :=
    div_nonneg (mul_nonneg (by linarith) (by linarith))
      (mul_nonneg (by linarith) (by linarith))
  rw [← mix_shift ha hb] at hp
  linarith

theorem mix_antitone_ratio {x y a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hyx : y ≤ x) :
    mix x y b ≤ mix x y a := by
  have hb : 0 ≤ b := ha.trans hab
  have hp : (b-a)*(y-x)/((1+a)*(1+b)) ≤ 0 :=
    div_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith))
      (mul_nonneg (by linarith) (by linarith))
  rw [← mix_shift ha hb] at hp
  linarith

/-- The exact corner arithmetic used for inward projection: lower-end
corners are bounded above, and upper-end corners are bounded below. -/
theorem inward_mix {x₀ y₀ x₁ y₁ x₀hi y₀hi x₁lo y₁lo low high t a b : ℝ}
    (h₀x : x₀ ≤ x₀hi) (h₀y : y₀ ≤ y₀hi) (h₁x : x₁lo ≤ x₁) (h₁y : y₁lo ≤ y₁)
    (hlow : 0 ≤ low) (htl : low ≤ t) (hth : t ≤ high)
    (ha0 : mix x₀hi y₀hi low ≤ a) (ha1 : mix x₀hi y₀hi high ≤ a)
    (hb0 : b ≤ mix x₁lo y₁lo low) (hb1 : b ≤ mix x₁lo y₁lo high) :
    mix x₀ y₀ t ≤ a ∧ b ≤ mix x₁ y₁ t := by
  have ht := hlow.trans htl
  constructor
  · apply (mix_le_mix h₀x h₀y ht).trans
    rcases le_total x₀hi y₀hi with h|h
    · exact (mix_mono_ratio ht hth h).trans ha1
    · exact (mix_antitone_ratio hlow htl h).trans ha0
  · apply le_trans _ (mix_le_mix h₁x h₁y ht)
    rcases le_total x₁lo y₁lo with h|h
    · exact hb0.trans (mix_mono_ratio hlow htl h)
    · exact hb1.trans (mix_antitone_ratio ht hth h)

#print axioms inward_mix
end Berstein.AdaptiveWidth
