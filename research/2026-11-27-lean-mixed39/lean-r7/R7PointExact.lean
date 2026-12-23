import R7Point
import TagPolynomial

namespace Berstein.R7Point
open HallRay.ContinuedFraction Berstein.GuardTree
open Berstein.PeriodicLabels Berstein.TagPolynomial

theorem constantLabel (w : Word) : value 0 (digits w) = tailMap w (val ⟨[],[two]⟩) := by
  have eq : digits w = digit (prepend w ⟨[],[two]⟩) := by
    funext n
    by_cases h : n < w.length
    · simp [digits,digit,prepend,h]
    · simp [digits,digit,prepend,h,Nat.mod_one]
  rw [eq]
  exact val_prepend _ _

/-- Positive `z` with `z²=2` specifies the radical without changing
the pinned upstream imports to depend on the square-root library. -/
theorem exact_radical : ∃ z : ℝ, 0 < z ∧ z^2 = 2 ∧ point = (148667+294*z)/34087 := by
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
  have L : mobiusCoeffs leftPrefix = ⟨23,7,36,11⟩ := by decide +kernel
  have R : mobiusCoeffs rightPrefix = ⟨25,11,34,15⟩ := by decide +kernel
  have lf : tailMap leftPrefix y = (245-y)/383 := by
    rw [tailMap_eq_mobius _ _ hy,L]
    norm_num
    apply (div_eq_div_iff (by positivity) (by norm_num)).2
    nlinarith only [hy2]
  have rf : tailMap rightPrefix y = (65+y)/89 := by
    rw [tailMap_eq_mobius _ _ hy,R]
    norm_num
    apply (div_eq_div_iff (by positivity) (by norm_num)).2
    nlinarith only [hy2]
  unfold point
  rw [constantLabel,constantLabel]
  change (3 : ℝ) + tailMap leftPrefix y + tailMap rightPrefix y = _
  rw [lf,rf]
  ring

#print axioms exact_radical
end Berstein.R7Point
