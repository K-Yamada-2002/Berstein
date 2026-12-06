import OutwardClassicalReceipt
import TagPolynomial

/-! The algebraic sublemma for the two exceptional pairs in PR #52.
This does not assert that the finite sharp guard exhausts all windows,
or that the inward tail obeys its language through the marked digit. -/
namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree
open Berstein.PeriodicLabels Berstein.TagPolynomial
set_option maxRecDepth 8000

def smallerPre : Word :=
  [one,two,one,two,one,two,one,three,one,one,one,three,two,three,one,three,two,two,one,three,one,one,one,three,one,two,one,two,one,two,one,three,one,one,one,three,two]
def smallerPeriod : Word := [three,one,three,two]
def largerPre : Word :=
  [one,two,one,two,one,two,one,three,one,one,one,three,two,three,one,three,two,three]
def largerPeriod : Word := [one,three,two,three]
def commonPre : Word :=
  [one,one,one,three,one,two,one,two,one,two,one,two,one,three,one,one,one,three]
def commonPeriod : Word := [one,two,one,two,one,two,one,two,one,three,one,one,one,three]

def smallerLabel : Label := prepend smallerPre ⟨[],smallerPeriod⟩
def largerLabel : Label := prepend largerPre ⟨[],largerPeriod⟩
def commonLabel : Label := prepend commonPre ⟨[],commonPeriod⟩

noncomputable def smallerException : ℝ := 3 + val smallerLabel + val commonLabel
noncomputable def largerException : ℝ := 3 + val largerLabel + val commonLabel

theorem larger_exact : ∃ z w : ℝ, 0 < z ∧ z^2 = 10 ∧ 0 < w ∧ w^2 = 252590 ∧
    largerException = 1345911311/615483554 - z/446326 + 6*w/1379 := by
  let x := val ⟨[],largerPeriod⟩
  let y := val ⟨[],commonPeriod⟩
  have hx0 : 0 ≤ x := (val_unit _).1
  have hy0 : 0 ≤ y := (val_unit _).1
  have hx : 9*x^2 + 24*x = 24 := by
    have H := period_root largerPeriod (by decide +kernel)
    change eval (periodPoly largerPeriod) x = 0 at H
    have cf : mobiusCoeffs largerPeriod = ⟨24,7,31,9⟩ := by decide +kernel
    unfold eval periodPoly at H
    rw [cf] at H
    norm_num at H
    linarith
  have hy : 2758*y^2 + 8024*y = 7352 := by
    have H := period_root commonPeriod (by decide +kernel)
    change eval (periodPoly commonPeriod) y = 0 at H
    have cf : mobiusCoeffs commonPeriod = ⟨7352,2019,10043,2758⟩ := by decide +kernel
    unfold eval periodPoly at H
    rw [cf] at H
    norm_num at H
    linarith
  let z := (3*x+4)/2
  let w := (1379*y+2006)/6
  have hz : 0 < z := by dsimp [z]; linarith
  have hw : 0 < w := by dsimp [w]; linarith
  refine ⟨z,w,hz,?_,hw,?_,?_⟩
  · dsimp only [z]
    nlinarith only [hx]
  · dsimp only [w]
    nlinarith only [hy]
  have L : mobiusCoeffs largerPre = ⟨585347,170084,799578,232333⟩ := by decide +kernel
  have R : mobiusCoeffs commonPre = ⟨85005,23344,132529,36395⟩ := by decide +kernel
  have lf : tailMap largerPre x = (326745-z)/446326 := by
    rw [tailMap_eq_mobius _ _ hx0,L]
    norm_num
    apply (div_eq_div_iff (by positivity) (by norm_num)).2
    dsimp only [z]
    nlinarith only [hx]
  have rf : tailMap commonPre y = (6*w-2131)/1379 := by
    rw [tailMap_eq_mobius _ _ hy0,R]
    norm_num
    apply (div_eq_div_iff (by positivity) (by norm_num)).2
    dsimp only [w]
    nlinarith only [hy]
  unfold largerException largerLabel commonLabel
  rw [val_prepend,val_prepend]
  change 3 + tailMap largerPre x + tailMap commonPre y = _
  rw [lf,rf]
  ring

def bounds60 (a : Label) := encloseLabel a 60

theorem bounds60_sound (a : Label)
    (ha : ∀ d ∈ a.pre, d.val ≤ 3) (hb : ∀ d ∈ a.per, d.val ≤ 3) :
    (bounds60 a).mem (val a) := encloseLabel_sound a 60 ha hb

theorem exact_bounds :
    3 + (bounds60 smallerLabel).hi + (bounds60 commonLabel).hi <
      3 + (bounds60 largerLabel).lo + (bounds60 commonLabel).lo ∧
    (43734767033560412904/10^19 : ℚ) ≤
      3 + (bounds60 largerLabel).lo + (bounds60 commonLabel).lo ∧
    3 + (bounds60 largerLabel).hi + (bounds60 commonLabel).hi ≤
      (43734767033560412905/10^19 : ℚ) := by decide +kernel

theorem exception_order : smallerException < largerException := by
  have s := bounds60_sound smallerLabel (by decide +kernel) (by decide +kernel)
  have l := bounds60_sound largerLabel (by decide +kernel) (by decide +kernel)
  have r := bounds60_sound commonLabel (by decide +kernel) (by decide +kernel)
  have T : (((3 + (bounds60 smallerLabel).hi + (bounds60 commonLabel).hi : ℚ)) : ℝ) <
      (((3 + (bounds60 largerLabel).lo + (bounds60 commonLabel).lo : ℚ)) : ℝ) :=
    Rat.cast_lt.mpr exact_bounds.1
  push_cast at T
  unfold smallerException largerException
  linarith [s.2,l.1,r.1,r.2]

#print axioms larger_exact
#print axioms exact_bounds
#print axioms exception_order
end Berstein.OutwardGuard
