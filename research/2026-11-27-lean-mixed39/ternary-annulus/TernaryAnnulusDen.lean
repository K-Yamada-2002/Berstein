import TernaryAnnulusGain

namespace Berstein.TernaryAnnulus
open Filter HallRay.ContinuedFraction Berstein.GuardTree

theorem ev_gt_one : 1 < ev := by unfold ev; linarith [sqrt13_nonnegative]
theorem rho_pos : 0 < rho := by
  unfold rho
  exact one_div_pos.mpr (sq_pos_of_pos ev_pos)
theorem rho_lt_one : rho < 1 := by
  unfold rho
  apply (div_lt_iff₀ (sq_pos_of_pos ev_pos)).2
  nlinarith [ev_gt_one,mul_pos (sub_pos.mpr ev_gt_one) (show 0 < ev+1 by linarith [ev_pos])]

theorem scales_tend_to_zero :
    Tendsto (fun n : ℕ => rho^n) atTop (nhds (0 : ℝ)) :=
  tendsto_pow_atTop_nhds_zero_of_lt_one rho_pos.le rho_lt_one

/-- Denominator of the repeated 33 map before the normalization by its
dominant eigenvalue. -/
noncomputable def periodDen (x : ℝ) : ℕ → ℝ
  | 0 => 1
  | n+1 => periodDen x n * (3*(H^[n] x)+10)

theorem iterate_den (x : ℝ) (hx : x ∈ Set.Icc 0 1) (n : ℕ) :
    ((H^[n] x)-q)*periodDen x n = ev^n*(x-q) := by
  have one (y : ℝ) (hy : y ∈ Set.Icc 0 1) :
      (H y-q)*(3*y+10) = ev*(y-q) := by
    have h : 0 < 3*y+10 := by linarith [hy.1]
    unfold H
    rw [sub_mul,div_mul_cancel₀ _ h.ne']
    have hh : 1-3*q = ev := by unfold q ev; ring
    rw [← hh]
    nlinarith only [root_q]
  induction n with
  | zero => simp [periodDen]
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    change (H (H^[n] x)-q)*(periodDen x n * (3*(H^[n] x)+10)) = _
    calc
      _ = ((H (H^[n] x)-q)*(3*(H^[n] x)+10))*periodDen x n := by ring
      _ = ev * (((H^[n] x)-q)*periodDen x n) := by
        rw [one _ (repeat_cross x hx n).1]
        ring
      _ = _ := by rw [ih,pow_succ]; ring

/-- This is the affine expression used for each arm's denominator in the
rational bin checks of the ternary 33 bridge. The additional seed-suffix
denominator is constant in n and can be multiplied separately. -/
theorem normalized_den (x c d : ℝ) (hx : x ∈ Set.Icc 0 1) (n : ℕ) :
    (c*(H^[n] x)+d)*periodDen x n / ev^n =
    ((c*p+d) + (rho^n * cross x)*(c*(p-q)-(c*p+d))) * (x-q)/(p-q) := by
  let y := H^[n] x
  let s := rho^n * cross x
  have hy : y ∈ Set.Icc 0 1 := (repeat_cross x hx n).1
  have hcross : cross y = s := (repeat_cross x hx n).2
  have pq : 0 < p-q := sub_pos.mpr (q_neg.trans_le p_bounds.1)
  have yq : 0 < y-q := by linarith [hy.1,q_neg]
  have HD : (y-q)*periodDen x n = ev^n*(x-q) := iterate_den x hx n
  have HY : y-p = s*(y-q) := (div_eq_iff yq.ne').1 hcross
  have E : (1-s)*(y-q) = p-q := by nlinarith only [HY]
  have F := denominator_affine c d y s hy hcross
  change (c*y+d)*periodDen x n / ev^n = ((c*p+d) + s*(c*(p-q)-(c*p+d))) * (x-q)/(p-q)
  rw [← F]
  have evn : 0 < ev^n := pow_pos ev_pos n
  apply (div_eq_div_iff evn.ne' pq.ne').2
  calc
    (c*y+d)*periodDen x n*(p-q) = (1-s)*(c*y+d)*((y-q)*periodDen x n) := by rw [← E]; ring
    _ = _ := by rw [HD]; ring

theorem H_is_word_33 (x : ℝ) (hx : 0 ≤ x) :
    HallRay.ContinuedFraction.tailMap [Berstein.GuardTree.three,Berstein.GuardTree.three] x = H x := by
  rw [tailMap_eq_mobius _ _ hx]
  rw [show mobiusCoeffs [Berstein.GuardTree.three,Berstein.GuardTree.three] = ⟨3,1,10,3⟩ by decide +kernel]
  unfold H
  norm_num <;> ring

theorem all_scale_displacement (x a b c d : ℝ) (hx : x ∈ Set.Icc 0 1)
    (hc : 0 ≤ c) (hd : 0 < d) (det : a*d-b*c = 1) (n : ℕ) :
    let y := H^[n] x
    let s := rho^n*cross x
    (a*y+b)/(c*y+d) - (a*p+b)/(c*p+d) =
      s*(p-q) / ((c*p+d)*((c*p+d) + s*(c*(p-q)-(c*p+d)))) :=
  prefix_gain a b c d _ _ hc hd (repeat_cross x hx n).1 det (repeat_cross x hx n).2

#print axioms H_is_word_33
#print axioms all_scale_displacement
#print axioms scales_tend_to_zero
#print axioms normalized_den
end Berstein.TernaryAnnulus
