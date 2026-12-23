import R46Both
import OutwardCombined

namespace Berstein.R46Guard
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt

/-- Four released bands overlap, including #46 at a conservative rational
value just above its exact bound. None of these implications claims the
whole connected component containing 4.52. -/
theorem four_releases_sound (I₀ I₁ I₂ I₃ : Input) (D₀ D₁ D₂ D₃ : Atlas)
    (A₀ A₁ A₂ A₃ : ByteArray) (C₀ C₁ C₂ C₃ : ℕ → List Cell)
    (ok₀ : OutwardGuard.acceptSharp I₀ D₀ A₀ C₀ = true)
    (ok₁ : R7Receipt.accept I₁ D₁ A₁ C₁ = true)
    (ok₂ : W13Receipt.accept I₂ D₂ A₂ C₂ = true)
    (ok₃ : acceptSharp I₃ D₃ A₃ C₃ = true) :
    Set.Icc OutwardGuard.largerException (sharpSpan.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  have overlap : (profile.cap : ℝ) ≤ (W13RootData.span.hi : ℝ) := by
    norm_num [profile,W13RootData.span]
  by_cases h : x ≤ (W13RootData.span.hi : ℝ)
  · exact OutwardGuard.three_releases_sound I₀ I₁ I₂ D₀ D₁ D₂ A₀ A₁ A₂ C₀ C₁ C₂
      ok₀ ok₁ ok₂ ⟨hx.1,h⟩
  · exact sharp_both_sound I₃ D₃ A₃ C₃ ok₃ ⟨overlap.trans (lt_of_not_ge h).le,hx.2⟩

#print axioms four_releases_sound
end Berstein.R46Guard
