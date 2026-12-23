import SecondBoth
import OutwardExactValue

namespace Berstein.SecondGuard
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt

theorem lower_than_f52 : peakCap < Berstein.OutwardGuard.largerException := by
  apply lt_of_le_of_lt exact_bracket.2
  apply lt_of_lt_of_le _ Berstein.OutwardGuard.rational_test_le_exact
  norm_num [Berstein.OutwardGuard.testFloor]

theorem four_releases_sound (I₀ I₁ I₂ I₃ : Input) (D₀ D₁ D₂ D₃ : Atlas)
    (A₀ A₁ A₂ A₃ : ByteArray) (C₀ C₁ C₂ C₃ : ℕ → List Cell)
    (ok₀ : acceptSharp I₀ D₀ A₀ C₀ = true)
    (ok₁ : OutwardGuard.acceptSharp I₁ D₁ A₁ C₁ = true)
    (ok₂ : R7Receipt.accept I₂ D₂ A₂ C₂ = true)
    (ok₃ : W13Receipt.accept I₃ D₃ A₃ C₃ = true) :
    Set.Icc peakCap (W13RootData.span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro t ht
  have overlap : OutwardGuard.largerException ≤ (sharpSpan.hi : ℝ) := by
    obtain ⟨z,w,hz,zz,hw,ww,exact⟩ := OutwardGuard.larger_exact
    have zlo : (3.16 : ℝ) ≤ z := by
      by_contra! H
      nlinarith [mul_pos (sub_pos.mpr H) (show 0 < (3.16 : ℝ) + z by linarith)]
    have whi : w ≤ 502.58333 := by
      by_contra! H
      nlinarith [mul_pos (sub_pos.mpr H) (show 0 < w + (502.58333 : ℝ) by linarith)]
    rw [exact]
    norm_num [sharpSpan,OutwardSecondRootData.span]
    linarith
  by_cases h : t ≤ (sharpSpan.hi : ℝ)
  · exact both_sound I₀ D₀ A₀ C₀ ok₀ ⟨ht.1,h⟩
  · exact OutwardGuard.three_releases_sound I₁ I₂ I₃ D₁ D₂ D₃ A₁ A₂ A₃ C₁ C₂ C₃ ok₁ ok₂ ok₃
        ⟨overlap.trans (lt_of_not_ge h).le,ht.2⟩

#print axioms lower_than_f52
#print axioms four_releases_sound
end Berstein.SecondGuard
