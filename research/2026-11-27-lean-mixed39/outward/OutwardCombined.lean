import OutwardSharpBoth
import PerronReceipts

namespace Berstein.OutwardGuard
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt

/-- Glue the three released pieces using exact overlap inequalities. This
does not include the other pieces of the component containing 4.52. -/
theorem three_releases_sound (I₀ I₁ I₂ : Input) (D₀ D₁ D₂ : Atlas)
    (A₀ A₁ A₂ : ByteArray) (C₀ C₁ C₂ : ℕ → List Cell)
    (ok₀ : acceptSharp I₀ D₀ A₀ C₀ = true)
    (ok₁ : R7Receipt.accept I₁ D₁ A₁ C₁ = true)
    (ok₂ : W13Receipt.accept I₂ D₂ A₂ C₂ = true) :
    Set.Icc largerException (W13RootData.span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  have overlap : (R7Entry.releaseLo : ℝ) ≤ (sharpSpan.hi : ℝ) := by
    norm_num [R7Entry.releaseLo,sharpSpan,OutwardRootData.span]
  by_cases h : x ≤ (sharpSpan.hi : ℝ)
  · exact sharp_both_sound I₀ D₀ A₀ C₀ ok₀ ⟨hx.1,h⟩
  · exact Berstein.Perron.two_releases_classical_sound I₁ I₂ D₁ D₂ A₁ A₂ C₁ C₂ ok₁ ok₂
      ⟨overlap.trans (lt_of_not_ge h).le,hx.2⟩

#print axioms three_releases_sound
end Berstein.OutwardGuard
