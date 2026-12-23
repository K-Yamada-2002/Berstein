import SecondPad
import SecondReceipt
import OutwardSharpBoth

namespace Berstein.SecondGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt
open Berstein.PeriodicLabels Berstein.TagPolynomial
set_option maxRecDepth 9000

theorem peak_exact : peakCap =
    64728629392541447267/29600418085663838287 -
      2*Real.sqrt 10/21465132766978853 + 6*Real.sqrt 252590/1379 := by
  let p : Word := [three,one,three,two]
  let q : Word := [one,two,one,three,one,one,one,three,one,two,one,two,one,two]
  let u : Word := inwardLabel.pre
  let v : Word := commonLabel.pre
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
  have hy : 3478*y^2 + 6944*y = 6992 := by
    have H := period_root q (by decide +kernel)
    change eval (periodPoly q) y = 0 at H
    unfold eval periodPoly at H
    rw [show mobiusCoeffs q = ⟨6992,2559,9503,3478⟩ by decide +kernel] at H
    norm_num at H
    linarith
  let z := (5*x+5)/2
  let w := (3478*y+3472)/12
  have hz : 0 ≤ z := by dsimp [z]; linarith
  have hw : 0 ≤ w := by dsimp [w]; linarith
  have zz : z^2 = 10 := by dsimp only [z]; nlinarith only [hx]
  have ww : w^2 = 252590 := by dsimp only [w]; nlinarith only [hy]
  have ez : z = Real.sqrt 10 := by rw [← zz,Real.sqrt_sq hz]
  have ew : w = Real.sqrt 252590 := by rw [← ww,Real.sqrt_sq hw]
  have L : mobiusCoeffs u = ⟨694864116,305485919,949177369,417290682⟩ := by decide +kernel
  have R : mobiusCoeffs v = ⟨4185525,1531859,6525539,2388280⟩ := by decide +kernel
  have lf : tailMap u x = (15713976114562631 - 2*z)/21465132766978853 := by
    rw [tailMap_eq_mobius _ _ hx0,L]
    norm_num
    apply (div_eq_div_iff (by positivity) (by norm_num)).2
    dsimp only [z]
    nlinarith only [hx]
  have rf : tailMap v y = (6*w-2131)/1379 := by
    rw [tailMap_eq_mobius _ _ hy0,R]
    norm_num
    apply (div_eq_div_iff (by positivity) (by norm_num)).2
    dsimp only [w]
    nlinarith only [hy]
  unfold peakCap inwardLabel commonLabel
  rw [val_prepend,val_prepend]
  change 3 + tailMap u x + tailMap v y = _
  rw [lf,rf,ez,ew]
  ring

theorem exact_bracket :
    (testFloor : ℝ) ≤ peakCap ∧
    peakCap ≤ ((437347661735499991261/100000000000000000000 : ℚ) : ℝ) := by
  refine ⟨rational_test_le_exact, ?_⟩
  have h₀ : ((3 + (bounds60 inwardLabel).hi + (bounds60 commonLabel).hi : ℚ) : ℝ) ≤
      ((437347661735499991261/100000000000000000000 : ℚ) : ℝ) :=
    Rat.cast_le.mpr (by decide +kernel)
  have h₁ := bounds60_sound inwardLabel (by decide +kernel) (by decide +kernel)
  have h₂ := bounds60_sound commonLabel (by decide +kernel) (by decide +kernel)
  push_cast at h₀
  unfold peakCap
  linarith [h₁.2,h₂.2]

/-- Exact #53 interval, conditional on a sound acceptance, not a claim
    that the newest component endpoint or full table has been kernel-reduced. -/
theorem both_sound (I : Input) (D : Atlas) (alive : ByteArray) (cells : ℕ → List Cell)
    (ok : acceptSharp I D alive cells = true) :
    Set.Icc peakCap (sharpSpan.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro t ht
  obtain ⟨s,hs,fixed,bans,ul,vr,center⟩ := sharp_realize I D alive cells ok t ht
  refine ⟨sharp_markov_of_rooted s hs fixed bans ht.1 center, ?_⟩
  have hc : (s 0).val = 3 := fixed 0 3 (by simp [rootAt])
  have E : leftDigits s 0 = outwardLeft s 0 := by
    funext k; unfold leftDigits outwardLeft; congr 1; omega
  have F : rightDigits s 0 = outwardRight s 0 := by
    funext k; unfold rightDigits outwardRight; congr 1
  have c : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t := by
    simpa only [localValue,E,F,hc,Nat.cast_ofNat] using center
  exact Berstein.Perron.perron_gt_two_subset_classical (ready.gtTwo.trans_le ht.1)
    (Berstein.FlexibleFamily.perron_of_arms ready
      (outwardLeft s 0) (outwardRight s 0) (fun _ => hs _) (fun _ => hs _)
      (Berstein.OutwardGuard.fixed_left_exact s fixed)
      (Berstein.OutwardGuard.fixed_right_exact s fixed) ul vr t ht.1 c)

#print axioms peak_exact
#print axioms exact_bracket
#print axioms both_sound
end Berstein.SecondGuard
