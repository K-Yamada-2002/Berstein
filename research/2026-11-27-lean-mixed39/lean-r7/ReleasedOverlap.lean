import R7Receipt
import W13Receipt

namespace Berstein.ReleasedOverlap
open Berstein.GraphCertificate Berstein.SemanticAtlas

/-- The two released pieces glue, on acceptance of both independent
certificate files. This does not assert acceptance of the W13 table. -/
theorem overlap_sound (I₁ I₂ : Input) (D₁ D₂ : Atlas) (A₁ A₂ : ByteArray)
    (C₁ C₂ : Nat → List Cell)
    (h₁ : Berstein.R7Receipt.accept I₁ D₁ A₁ C₁ = true)
    (h₂ : Berstein.W13Receipt.accept I₂ D₂ A₂ C₂ = true) :
    Set.Icc (Berstein.R7Entry.releaseLo : ℝ) (Berstein.W13RootData.span.hi : ℝ) ⊆
      markovSpectrum ∩ Splice20.ternaryPerronSpectrum := by
  intro x hx
  have overlap : (Berstein.W13RootData.span.lo : ℝ) ≤ Berstein.R7Entry.releaseHi := by
    norm_num [Berstein.W13RootData.span, Berstein.R7Entry.releaseHi]
  by_cases h : x ≤ (Berstein.R7Entry.releaseHi : ℝ)
  · exact Berstein.R7Receipt.sound I₁ D₁ A₁ C₁ h₁ ⟨hx.1,h⟩
  · exact Berstein.W13Receipt.sound I₂ D₂ A₂ C₂ h₂
      ⟨overlap.trans (lt_of_not_ge h).le,hx.2⟩

#print axioms overlap_sound
end Berstein.ReleasedOverlap
