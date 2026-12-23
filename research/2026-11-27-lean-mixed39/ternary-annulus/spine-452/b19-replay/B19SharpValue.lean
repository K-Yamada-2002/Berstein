import B19SharpBase
import SecondBoth

namespace Berstein.B19Sharp
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.PeriodicLabels Berstein.TagPolynomial
set_option maxRecDepth 9000
set_option maxHeartbeats 0

noncomputable def peak : ℝ := 3 + val inwardLabel + val commonLabel

theorem peak_exact : peak = B19Guard.reportedSharp := by
  let p : Word := [three,one,three,two]
  let q : Word := commonLabel.per
  let u : Word := inwardLabel.pre
  let x := val ⟨[],p⟩
  let y := val ⟨[],q⟩
  have hx0 : 0 ≤ x := (val_unit _).1
  have hy0 : 0 ≤ y := (val_unit _).1
  have hx : 15*x^2 + 30*x = 9 := by
    have H := period_root p (by decide +kernel)
    change eval (periodPoly p) x = 0 at H
    unfold eval periodPoly at H
    rw [show mobiusCoeffs p = ⟨9,4,34,15⟩ by decide +kernel] at H
    norm_num at H
    linarith
  have hy : 1379*y^2 + 4262*y = 3301 := by
    have H := period_root q (by decide +kernel)
    change eval (periodPoly q) y = 0 at H
    unfold eval periodPoly at H
    rw [show mobiusCoeffs q = ⟨6602,1769,10293,2758⟩ by decide +kernel] at H
    norm_num at H
    linarith
  let z := (5*x+5)/2
  let w := (1379*y+2131)/6
  have hz : 0 ≤ z := by dsimp [z]; linarith
  have hw : 0 ≤ w := by dsimp [w]; linarith
  have zz : z^2 = 10 := by dsimp only [z]; nlinarith only [hx]
  have ww : w^2 = 252590 := by dsimp only [w]; nlinarith only [hy]
  have ez : z = Real.sqrt 10 := by rw [← zz,Real.sqrt_sq hz]
  have ew : w = Real.sqrt 252590 := by rw [← ww,Real.sqrt_sq hw]
  have L : mobiusCoeffs u = ⟨347,153,474,209⟩ := by decide +kernel
  have lf : tailMap u x = (1234 - 2*z)/1677 := by
    rw [tailMap_eq_mobius _ _ hx0,L]
    norm_num
    apply (div_eq_div_iff (by positivity) (by norm_num)).2
    dsimp only [z]
    nlinarith only [hx]
  have rf : y = (6*w-2131)/1379 := by dsimp only [w]; ring
  unfold peak inwardLabel
  rw [val_prepend]
  change 3 + tailMap u x + y = _
  rw [lf,rf,ez,ew]
  unfold B19Guard.reportedSharp
  ring

theorem test_le_peak : (testFloor : ℝ) ≤ peak := by
  have h₀ : (testFloor : ℝ) ≤ ((3 + (bounds60 inwardLabel).lo +
      (bounds60 commonLabel).lo : ℚ) : ℝ) := by
    apply Rat.cast_le.mpr
    decide +kernel
  have h₁ := bounds60_sound inwardLabel (by decide +kernel) (by decide +kernel)
  have h₂ := bounds60_sound commonLabel (by decide +kernel) (by decide +kernel)
  push_cast at h₀
  unfold peak
  linarith [h₁.1,h₂.1]

#print axioms peak_exact
#print axioms test_le_peak
end Berstein.B19Sharp
