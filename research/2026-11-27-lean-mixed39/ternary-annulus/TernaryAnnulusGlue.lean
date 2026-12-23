import TernaryAnnulusDen

namespace Berstein.TernaryAnnulus
open Filter

/-- Overlapping bands connect the lower edge of the first band to the
upper edge of any later band, without requiring monotonic endpoints. -/
theorem below_glue {S : Set ℝ} {lo hi : ℕ → ℝ} {b : ℝ}
    (hb : b ∈ S) (bands : ∀ n, Set.Icc (lo n) (hi n) ⊆ S)
    (next : ∀ n, lo (n+1) ≤ hi n)
    (limit : Tendsto hi atTop (nhds b)) : Set.Icc (lo 0) b ⊆ S := by
  have step (n : ℕ) : Set.Icc (lo 0) (hi n) ⊆ S := by
    induction n with
    | zero => exact bands 0
    | succ n ih =>
      intro x hx
      by_cases e : x ≤ hi n
      · exact ih ⟨hx.1,e⟩
      · exact bands (n+1) ⟨(next n).trans (lt_of_not_ge e).le,hx.2⟩
  intro x hx
  rcases lt_or_eq_of_le hx.2 with e | e
  · obtain ⟨n, hn⟩ := (limit.eventually (eventually_gt_nhds e)).exists
    exact step n ⟨hx.1,hn.le⟩
  · simpa [e] using hb

/-- The corresponding upward-oriented gluing lemma. -/
theorem above_glue {S : Set ℝ} {lo hi : ℕ → ℝ} {b : ℝ}
    (hb : b ∈ S) (bands : ∀ n, Set.Icc (lo n) (hi n) ⊆ S)
    (next : ∀ n, lo n ≤ hi (n+1))
    (limit : Tendsto lo atTop (nhds b)) : Set.Icc b (hi 0) ⊆ S := by
  have step (n : ℕ) : Set.Icc (lo n) (hi 0) ⊆ S := by
    induction n with
    | zero => exact bands 0
    | succ n ih =>
      intro x hx
      by_cases e : lo n ≤ x
      · exact ih ⟨e,hx.2⟩
      · exact bands (n+1) ⟨hx.1,(lt_of_not_ge e).le.trans (next n)⟩
  intro x hx
  rcases lt_or_eq_of_le hx.1 with e | e
  · obtain ⟨n, hn⟩ := (limit.eventually (eventually_lt_nhds e)).exists
    exact step n ⟨hn.le,hx.2⟩
  · simpa [←e] using hb

/-- Reduce two infinite stacks of overlapping bands to one interval. -/
theorem annulus_glue {S : Set ℝ} {l₀ l₁ r₀ r₁ : ℕ → ℝ} {b : ℝ}
    (hb : b ∈ S) (left : ∀ n, Set.Icc (l₀ n) (l₁ n) ⊆ S)
    (right : ∀ n, Set.Icc (r₀ n) (r₁ n) ⊆ S)
    (linkLeft : ∀ n, l₀ (n+1) ≤ l₁ n) (linkRight : ∀ n, r₀ n ≤ r₁ (n+1))
    (limitLeft : Tendsto l₁ atTop (nhds b)) (limitRight : Tendsto r₀ atTop (nhds b)) :
    Set.Icc (l₀ 0) (r₁ 0) ⊆ S := by
  intro x hx
  by_cases e : x ≤ b
  · exact below_glue hb left linkLeft limitLeft ⟨hx.1,e⟩
  · exact above_glue hb right linkRight limitRight ⟨(lt_of_not_ge e).le,hx.2⟩

/-- At every scale, real-height overlap is equivalent to a comparison in the
normalized bands. Positivity of the scale, not monotonicity of a chain, is used. -/
theorem normalized_overlap (b t u v : ℝ) (ht : 0 < t) :
    (b + (rho*t)*u ≤ b + t*v) ↔ rho*u ≤ v := by
  rw [add_le_add_iff_left]
  rw [show (rho*t)*u = t*(rho*u) by ring]
  exact mul_le_mul_iff_right₀ ht

/-- All-scale checker contract for two chains about their common limiting
height. It suffices to compare neighboring normalized bands for t ∈ [0,1]. -/
theorem normalized_annulus {S : Set ℝ} {l₀ l₁ r₀ r₁ : ℝ → ℝ} {b : ℝ}
    (hb : b ∈ S)
    (left : ∀ n : ℕ, Set.Icc (b + rho^n*l₀ (rho^n)) (b + rho^n*l₁ (rho^n)) ⊆ S)
    (right : ∀ n : ℕ, Set.Icc (b + rho^n*r₀ (rho^n)) (b + rho^n*r₁ (rho^n)) ⊆ S)
    (linkLeft : ∀ t ∈ Set.Icc (0 : ℝ) 1, rho*l₀ (rho*t) ≤ l₁ t)
    (linkRight : ∀ t ∈ Set.Icc (0 : ℝ) 1, r₀ t ≤ rho*r₁ (rho*t))
    (contLeft : ContinuousAt l₁ 0) (contRight : ContinuousAt r₀ 0) :
    Set.Icc (b+l₀ 1) (b+r₁ 1) ⊆ S := by
  have bounds (n : ℕ) : rho^n ∈ Set.Icc (0 : ℝ) 1 :=
    ⟨(pow_pos rho_pos n).le, pow_le_one₀ rho_pos.le rho_lt_one.le⟩
  have toward (f : ℝ → ℝ) (h : ContinuousAt f 0) :
      Tendsto (fun n : ℕ => b+rho^n * f (rho^n)) atTop (nhds b) := by
    simpa using (tendsto_const_nhds (x := b)).add
      (scales_tend_to_zero.mul (h.tendsto.comp scales_tend_to_zero))
  have ll (n : ℕ) : b + rho^(n+1)*l₀ (rho^(n+1)) ≤ b + rho^n*l₁ (rho^n) := by
    rw [pow_succ', add_le_add_iff_left]
    simpa [mul_assoc, mul_left_comm rho (rho^n)] using
      mul_le_mul_of_nonneg_left (linkLeft _ (bounds n)) (bounds n).1
  have lr (n : ℕ) : b + rho^n*r₀ (rho^n) ≤ b + rho^(n+1)*r₁ (rho^(n+1)) := by
    rw [pow_succ', add_le_add_iff_left]
    simpa [mul_assoc, mul_left_comm rho (rho^n)] using
      mul_le_mul_of_nonneg_left (linkRight _ (bounds n)) (bounds n).1
  simpa using annulus_glue hb left right ll lr (toward l₁ contLeft) (toward r₀ contRight)

#print axioms annulus_glue
#print axioms normalized_annulus
end Berstein.TernaryAnnulus
