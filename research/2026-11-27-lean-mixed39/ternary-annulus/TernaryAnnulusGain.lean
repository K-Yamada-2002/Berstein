import TernaryAnnulus
import TagPolynomial

namespace Berstein.TernaryAnnulus
open HallRay.ContinuedFraction Berstein.GuardTree

/-- Recover the denominator's affine dependence on the cross ratio. -/
theorem denominator_affine (c d y s : ℝ) (hy : y ∈ Set.Icc 0 1)
    (hs : cross y = s) :
    (1-s)*(c*y+d) = (c*p+d) + s*(c*(p-q)-(c*p+d)) := by
  have hp : 0 < y-q := by linarith [hy.1,q_neg]
  have h := (div_eq_iff hp.ne').1 hs
  nlinarith only [congrArg (fun z : ℝ => c*z) h]

theorem mobius_diff (a b c d x y : ℝ) (dₓ : c*x+d ≠ 0) (dᵧ : c*y+d ≠ 0) :
    (a*y+b)/(c*y+d) - (a*x+b)/(c*x+d) =
    (a*d-b*c)*(y-x)/((c*y+d)*(c*x+d)) := by
  rw [div_sub_div _ _ dᵧ dₓ]
  congr 1
  ring

/-- Algebraic part of the all-scale #15 calculation. If an even
prefix has determinant one, its displacement from the fixed point
is a linear-fractional function of the cross-ratio scale. -/
theorem prefix_gain (a b c d y s : ℝ) (hc : 0 ≤ c) (hd : 0 < d)
    (hy : y ∈ Set.Icc 0 1) (hdet : a*d-b*c = 1) (hs : cross y = s) :
    (a*y+b)/(c*y+d) - (a*p+b)/(c*p+d) =
    s*(p-q) / ((c*p+d)*((c*p+d) + s*(c*(p-q)-(c*p+d)))) := by
  have yq : 0 < y-q := by linarith [hy.1,q_neg]
  have dy : 0 < c*y+d := add_pos_of_nonneg_of_pos (mul_nonneg hc hy.1) hd
  have dp : 0 < c*p+d := add_pos_of_nonneg_of_pos (mul_nonneg hc p_bounds.1) hd
  have pq : q < p := q_neg.trans_le p_bounds.1
  have H : y-p = s*(y-q) := (div_eq_iff yq.ne').1 hs
  have small : s < 1 := by
    rw [← hs]
    exact (div_lt_iff₀ yq).2 (by linarith)
  have G : (1-s)*(y-q) = p-q := by nlinarith only [H]
  have E : (y-p)*(1-s) = s*(p-q) := by
    rw [H, mul_assoc, mul_comm (y-q) (1-s),G]
  have F := denominator_affine c d y s hy hs
  rw [← F, mobius_diff _ _ _ _ _ _ dp.ne' dy.ne', hdet, one_mul]
  apply (div_eq_div_iff (mul_pos dy dp).ne'
    (mul_pos dp (mul_pos (sub_pos.mpr small) dy)).ne').2
  calc
    (y-p) * ((c*p+d)*((1-s)*(c*y+d))) =
        ((y-p)*(1-s)) * ((c*y+d)*(c*p+d)) := by ring
    _ = _ := by rw [E]

theorem bridge_fixed_height :
    3 + tailMap [one,two,one,two] p + tailMap [one,three,one,one] p =
    (9812 - 53*Real.sqrt 13)/2133 := by
  rw [tailMap_eq_mobius _ _ p_bounds.1, tailMap_eq_mobius _ _ p_bounds.1]
  rw [show mobiusCoeffs [one,two,one,two] = ⟨8,3,11,4⟩ by decide +kernel]
  rw [show mobiusCoeffs [one,three,one,one] = ⟨7,4,9,5⟩ by decide +kernel]
  norm_num
  have hp : 0 ≤ p := p_bounds.1
  have den1 : (11 : ℝ)+4*p ≠ 0 := by positivity
  have den2 : (9 : ℝ)+5*p ≠ 0 := by positivity
  field_simp [den1,den2]
  unfold p
  have cube := congrArg (fun x : ℝ => Real.sqrt 13 * x) sqrt13_sq
  nlinarith only [sqrt13_sq,cube]

#print axioms denominator_affine
#print axioms prefix_gain
#print axioms bridge_fixed_height
end Berstein.TernaryAnnulus
