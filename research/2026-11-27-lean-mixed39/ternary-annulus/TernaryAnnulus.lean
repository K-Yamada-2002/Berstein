import PerronClassical

namespace Berstein.TernaryAnnulus

/-- The scale parameter does not need subdivision for a positive
linear-fractional derivative ratio: all extrema occur at its endpoints. -/
theorem ratio_between_endpoints (a₀ a₁ b₀ b₁ t lo hi : ℝ)
    (tb : t ∈ Set.Icc 0 1) (bp₀ : 0 < b₀) (bp₁ : 0 < b₁)
    (h₀ : a₀ / b₀ ∈ Set.Icc lo hi) (h₁ : a₁ / b₁ ∈ Set.Icc lo hi) :
    ((1-t)*a₀ + t*a₁) / ((1-t)*b₀ + t*b₁) ∈ Set.Icc lo hi := by
  have u : 0 ≤ 1-t := by linarith [tb.2]
  have v : 0 ≤ t := tb.1
  have p : 0 < (1-t)*b₀ + t*b₁ := by
    by_cases ht : 0 < t
    · exact add_pos_of_nonneg_of_pos (mul_nonneg u bp₀.le) (mul_pos ht bp₁)
    · have e : t = 0 := le_antisymm (le_of_not_gt ht) v
      simpa [e] using bp₀
  have h0l := (le_div_iff₀ bp₀).mp h₀.1
  have h1l := (le_div_iff₀ bp₁).mp h₁.1
  have h0u := (div_le_iff₀ bp₀).mp h₀.2
  have h1u := (div_le_iff₀ bp₁).mp h₁.2
  constructor
  · apply (le_div_iff₀ p).mpr
    nlinarith only [mul_le_mul_of_nonneg_left h0l u, mul_le_mul_of_nonneg_left h1l v]
  · apply (div_le_iff₀ p).mpr
    nlinarith only [mul_le_mul_of_nonneg_left h0u u, mul_le_mul_of_nonneg_left h1u v]

noncomputable def p : ℝ := (-3 + Real.sqrt 13)/2
noncomputable def q : ℝ := (-3 - Real.sqrt 13)/2
noncomputable def ev : ℝ := (11+3*Real.sqrt 13)/2
noncomputable def rho : ℝ := 1 / ev^2
noncomputable def H (x : ℝ) : ℝ := (x+3)/(3*x+10)
noncomputable def cross (x : ℝ) : ℝ := (x-p)/(x-q)

theorem sqrt13_sq : (Real.sqrt 13)^2 = 13 := Real.sq_sqrt (by norm_num)
theorem sqrt13_nonnegative : 0 ≤ Real.sqrt 13 := Real.sqrt_nonneg _
theorem sqrt13_bounds : (3 : ℝ) < Real.sqrt 13 ∧ Real.sqrt 13 < 4 := by
  have h := sqrt13_nonnegative
  constructor
  · by_contra! e
    nlinarith [mul_nonneg (sub_nonneg.mpr e) (show 0 ≤ Real.sqrt 13 + 3 by positivity),sqrt13_sq]
  · by_contra! e
    nlinarith [mul_nonneg (sub_nonneg.mpr e) (show 0 ≤ Real.sqrt 13 + 4 by positivity),sqrt13_sq]

theorem p_bounds : p ∈ Set.Icc 0 1 := by
  unfold p
  exact ⟨by linarith [sqrt13_bounds.1],by linarith [sqrt13_bounds.2]⟩

theorem q_neg : q < 0 := by unfold q; linarith [sqrt13_nonnegative]
theorem ev_pos : 0 < ev := by unfold ev; linarith [sqrt13_nonnegative]

theorem H_unit (x : ℝ) (hx : x ∈ Set.Icc 0 1) : H x ∈ Set.Icc 0 1 := by
  have hp : 0 < 3*x+10 := by linarith [hx.1]
  exact ⟨div_nonneg (by linarith [hx.1]) hp.le,(div_le_iff₀ hp).2 (by linarith [hx.1])⟩

theorem root_p : p^2 + 3*p = 1 := by unfold p; nlinarith only [sqrt13_sq]
theorem root_q : q^2 + 3*q = 1 := by unfold q; nlinarith only [sqrt13_sq]

theorem cross_step (x : ℝ) (hx : x ∈ Set.Icc 0 1) :
    cross (H x) = rho * cross x := by
  have hp : 0 < 3*x+10 := by linarith [hx.1]
  have hq : 0 < x-q := by linarith [hx.1,q_neg]
  have hHq : 0 < H x-q := by linarith [(H_unit x hx).1,q_neg]
  have step (a : ℝ) (ha : a^2 + 3*a = 1) :
      H x - a = (1-3*a)*(x-a)/(3*x+10) := by
    apply (eq_div_iff hp.ne').2
    unfold H
    rw [sub_mul,div_mul_cancel₀ _ hp.ne']
    nlinarith only [ha]
  have hQ : 1-3*q = ev := by unfold q ev; ring
  have hP : (1-3*p)*ev = 1 := by unfold p ev; nlinarith only [sqrt13_sq]
  have eq : 1-3*p = 1/ev := (eq_div_iff ev_pos.ne').2 hP
  unfold cross rho
  rw [step p root_p,step q root_q,hQ,eq]
  rw [div_div_div_cancel_right₀ hp.ne']
  field_simp [hq.ne',ev_pos.ne']

theorem repeat_cross (x : ℝ) (hx : x ∈ Set.Icc 0 1) (n : ℕ) :
    H^[n] x ∈ Set.Icc 0 1 ∧ cross (H^[n] x) = rho^n * cross x := by
  induction n with
  | zero => simp [hx]
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    exact ⟨H_unit _ ih.1,by rw [cross_step _ ih.1,ih.2,pow_succ]; ring⟩

#print axioms ratio_between_endpoints
#print axioms repeat_cross
end Berstein.TernaryAnnulus
