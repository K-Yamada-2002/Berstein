import R43Roots
import R46Combined

namespace Berstein.R43Guard
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt
open Berstein.GuardedFamily Berstein.RootBridge

theorem actual_chart_sound (I : Input) (D : Atlas) (A : ByteArray) (C : ℕ → List Cell)
    (ok : accept I D A p0 span roots C = true) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  family_sound I D A p0 span roots C proofs ok

theorem five_releases_sound (I₀ I₁ I₂ I₃ I₄ : Input) (D₀ D₁ D₂ D₃ D₄ : Atlas)
    (A₀ A₁ A₂ A₃ A₄ : ByteArray) (C₀ C₁ C₂ C₃ C₄ : ℕ → List Cell)
    (ok₀ : OutwardGuard.acceptSharp I₀ D₀ A₀ C₀ = true)
    (ok₁ : R7Receipt.accept I₁ D₁ A₁ C₁ = true)
    (ok₂ : W13Receipt.accept I₂ D₂ A₂ C₂ = true)
    (ok₃ : R46Guard.acceptSharp I₃ D₃ A₃ C₃ = true)
    (ok₄ : accept I₄ D₄ A₄ p0 span roots C₄ = true) :
    Set.Icc OutwardGuard.largerException (span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  have overlap : (span.lo : ℝ) ≤ (R46Guard.sharpSpan.hi : ℝ) := by
    norm_num [span,R46Guard.sharpSpan,R46RootData.span]
  by_cases h : x ≤ (R46Guard.sharpSpan.hi : ℝ)
  · exact R46Guard.four_releases_sound I₀ I₁ I₂ I₃ D₀ D₁ D₂ D₃ A₀ A₁ A₂ A₃ C₀ C₁ C₂ C₃
      ok₀ ok₁ ok₂ ok₃ ⟨hx.1,h⟩
  · exact actual_chart_sound I₄ D₄ A₄ C₄ ok₄ ⟨overlap.trans (lt_of_not_ge h).le,hx.2⟩

#print axioms actual_chart_sound
#print axioms five_releases_sound
end Berstein.R43Guard
