import SevenRoots
import R39Receipt
import SymmetricRoot

namespace Berstein.SevenGuard
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt

theorem chart_sound (I : Input) (D : Atlas) (A : ByteArray) (C : ℕ → List Cell)
    (ok : Berstein.SymmetricRoot.accept I D A p0 span roots C = true) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  Berstein.SymmetricRoot.family_sound I D A p0 span roots C proofs ok

theorem mixed_and_seven_sound (I₀ I₁ : Input) (D₀ D₁ : Atlas) (A₀ A₁ : ByteArray)
    (C₀ C₁ : ℕ → List Cell)
    (ok₀ : R39Guard.acceptMixed I₀ D₀ A₀ C₀ = true)
    (ok₁ : Berstein.SymmetricRoot.accept I₁ D₁ A₁ p0 span roots C₁ = true) :
    Set.Icc (R39Guard.span42.lo : ℝ) (span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  have join : (span.lo : ℝ) = (R39Guard.span39.hi : ℝ) := by
    norm_num [span,R39Guard.span39]
  by_cases h : x ≤ (R39Guard.span39.hi : ℝ)
  · exact R39Guard.common_sound I₀ D₀ A₀ C₀ ok₀ ⟨hx.1,h⟩
  · exact chart_sound I₁ D₁ A₁ C₁ ok₁ ⟨join.trans_le (lt_of_not_ge h).le,hx.2⟩

#print axioms chart_sound
#print axioms mixed_and_seven_sound
end Berstein.SevenGuard
