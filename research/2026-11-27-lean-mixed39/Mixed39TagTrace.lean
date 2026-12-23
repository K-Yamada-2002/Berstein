import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Berstein.Mixed39.TagTrace

/-- For a fixed point of a determinant-one Möbius map, the denominator
is the larger eigenvalue if the bottom right entry dominates the top left. -/
theorem fixedPoint_eigenvalue {a b c d y : ℝ}
    (hfix : (a*y+b)/(c*y+d) = y)
    (hdet : a*d-b*c = 1)
    (hden : c*y+d ≠ 0) :
    (c*y+d)^2 - (a+d)*(c*y+d) + 1 = 0 := by
  have hy := (div_eq_iff hden).mp hfix
  linear_combination -c * hy - hdet

theorem same_upper_root {T l r : ℝ}
    (hl : l^2 - T*l + 1 = 0) (hr : r^2 - T*r + 1 = 0)
    (hTl : T < 2*l) (hTr : T < 2*r) : l = r := by
  have hmul : (l-r)*(l+r-T) = 0 := by linear_combination hl - hr
  have hpos : 0 < l+r-T := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp hmul).resolve_right (ne_of_gt hpos))

theorem same_fixed_denominator_of_trace
    {a b c d y A B C D Y : ℝ}
    (hfix : (a*y+b)/(c*y+d) = y) (hdet : a*d-b*c = 1)
    (hFix : (A*Y+B)/(C*Y+D) = Y) (hDet : A*D-B*C = 1)
    (hden : 0 < c*y+d) (hDen : 0 < C*Y+D)
    (hl : a+d < 2*(c*y+d)) (hr : A+D < 2*(C*Y+D))
    (htrace : a+d = A+D) : c*y+d = C*Y+D := by
  apply same_upper_root (T := a+d)
    (fixedPoint_eigenvalue hfix hdet (ne_of_gt hden))
  · rw [htrace]
    exact fixedPoint_eigenvalue hFix hDet (ne_of_gt hDen)
  · exact hl
  · rw [htrace]
    exact hr

/-- If the extension sends the child anchor to the parent anchor, its
relative derivative factor loses all dependence on the prefix's shape ratio. -/
theorem anchored_scale_transport {a b c d y x r : ℝ}
    (hxy : (a*y+b)/(c*y+d) = x)
    (hchild : c*y+d ≠ 0) (hparent : 1+r*x ≠ 0) :
    ((1+r*x)/(d+r*b+(c+r*a)*y))^2 = 1/(c*y+d)^2 := by
  have heq : d+r*b+(c+r*a)*y = (1+r*x)*(c*y+d) := by
    have h := (div_eq_iff hchild).mp hxy
    linear_combination r * h
  rw [heq]
  field_simp

#print axioms same_fixed_denominator_of_trace
#print axioms anchored_scale_transport
end Berstein.Mixed39.TagTrace
