import Mathlib.Analysis.Real.Sqrt
import B19Controls

namespace Berstein.B19Guard

noncomputable def reportedSharp : ℝ :=
  3 + (1234-2*Real.sqrt 10)/1677 + (-2131+6*Real.sqrt 252590)/1379

theorem sqrt_bracket {n lo hi : ℝ}
    (nn : 0 ≤ n) (ll : 0 ≤ lo) (hh : 0 ≤ hi)
    (h₁ : lo^2 < n) (h₂ : n < hi^2) :
    lo < Real.sqrt n ∧ Real.sqrt n < hi := by
  have q := Real.sq_sqrt nn
  have np := Real.sqrt_nonneg n
  constructor
  · by_contra! h
    have v := mul_nonneg (sub_nonneg.mpr h) (add_nonneg ll np)
    nlinarith only [h₁,q,v]
  · by_contra! h
    have v := mul_nonneg (sub_nonneg.mpr h) (add_nonneg np hh)
    nlinarith only [h₂,q,v]

/-- This bounds the value of the reported radical expression. It is not a
proof that this value controls the same Markov family. -/
theorem reported_sharp_bracket :
    (4373473241262/1000000000000 : ℝ) < reportedSharp ∧
    reportedSharp < (4373473241263/1000000000000 : ℝ) := by
  have H := sqrt_bracket (n := 10) (lo := 31622776601683793319988/10^22)
    (hi := 31622776601683793319989/10^22)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have J := sqrt_bracket (n := 252590) (lo := 5025833264245840458102746/10^22)
    (hi := 5025833264245840458102747/10^22)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  unfold reportedSharp
  constructor <;> linarith [H.1,H.2,J.1,J.2]

#print axioms reported_sharp_bracket
end Berstein.B19Guard
