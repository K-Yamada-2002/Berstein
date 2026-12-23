import OutwardPoint
import R7PointExact

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree
open Berstein.PeriodicLabels Berstein.TagPolynomial

theorem point_radical : ∃ z : ℝ, 0 < z ∧ z^2 = 2 ∧
    outwardPoint = (9790328964773537 - 191667487*z)/2238568810877567 := by
  let y := val ⟨[],[two]⟩
  have hy : 0 ≤ y := (val_unit _).1
  have hy2 : y^2+2*y = 1 := by
    have H := period_root [two] (by decide)
    change eval (periodPoly [two]) y = 0 at H
    have cf : mobiusCoeffs [two] = ⟨1,0,2,1⟩ := by decide +kernel
    unfold eval periodPoly at H
    rw [cf] at H
    norm_num at H
    linarith
  refine ⟨y+1,by linarith,by nlinarith only [hy2],?_⟩
  have L : mobiusCoeffs pointLeft = ⟨19161,7850,30001,12291⟩ := by decide +kernel
  have R : mobiusCoeffs pointRight = ⟨209862,86219,285605,117337⟩ := by decide +kernel
  have lf : tailMap pointLeft y = (7349110-(y+1))/11506738 := by
    rw [tailMap_eq_mobius _ _ hy,L]
    norm_num
    apply (div_eq_div_iff (by positivity) (by norm_num)).2
    nlinarith only [hy2]
  have rf : tailMap pointRight y = ((y+1)+571802718)/778176686 := by
    rw [tailMap_eq_mobius _ _ hy,R]
    norm_num
    apply (div_eq_div_iff (by positivity) (by norm_num)).2
    nlinarith only [hy2]
  unfold outwardPoint
  rw [Berstein.R7Point.constantLabel,Berstein.R7Point.constantLabel]
  change (3 : ℝ) + tailMap pointLeft y + tailMap pointRight y = _
  rw [lf,rf]
  ring

#print axioms point_radical
end Berstein.OutwardGuard
