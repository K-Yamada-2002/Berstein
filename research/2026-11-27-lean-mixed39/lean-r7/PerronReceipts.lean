import PerronClassical
import TernaryMarkovReceipt

namespace Berstein.Perron
open Berstein.GraphCertificate Berstein.SemanticAtlas
open Berstein.TernaryMarkovReceipt

theorem r7_classical_sound (I : Input) (D : Atlas) (A : ByteArray)
    (cells : Nat → List Cell) (ok : R7Receipt.accept I D A cells = true) :
    Set.Icc (R7Entry.releaseLo : ℝ) (R7Entry.releaseHi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ classicalSpectrum := by
  intro t ht
  exact ⟨(r7_sound I D A cells ok ht).1,
    perron_gt_two_subset_classical
      ((by norm_num [R7Entry.releaseLo] : (2 : ℝ) < R7Entry.releaseLo).trans_le ht.1)
      (r7_sound I D A cells ok ht).2⟩

theorem w13_classical_sound (I : Input) (D : Atlas) (A : ByteArray)
    (cells : Nat → List Cell) (ok : W13Receipt.accept I D A cells = true) :
    Set.Icc (W13RootData.span.lo : ℝ) (W13RootData.span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ classicalSpectrum := by
  intro t ht
  exact ⟨(w13_sound I D A cells ok ht).1,
    perron_gt_two_subset_classical
      ((by norm_num [W13RootData.span] : (2 : ℝ) < W13RootData.span.lo).trans_le ht.1)
      (w13_sound I D A cells ok ht).2⟩

theorem two_releases_classical_sound (I₁ I₂ : Input) (D₁ D₂ : Atlas) (A₁ A₂ : ByteArray)
    (C₁ C₂ : Nat → List Cell)
    (ok₁ : R7Receipt.accept I₁ D₁ A₁ C₁ = true)
    (ok₂ : W13Receipt.accept I₂ D₂ A₂ C₂ = true) :
    Set.Icc (R7Entry.releaseLo : ℝ) (W13RootData.span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ classicalSpectrum := by
  intro x hx
  have overlap : (W13RootData.span.lo : ℝ) ≤ (R7Entry.releaseHi : ℝ) := by
    norm_num [W13RootData.span, R7Entry.releaseHi]
  by_cases h : x ≤ (R7Entry.releaseHi : ℝ)
  · exact r7_classical_sound I₁ D₁ A₁ C₁ ok₁ ⟨hx.1,h⟩
  · exact w13_classical_sound I₂ D₂ A₂ C₂ ok₂ ⟨overlap.trans (lt_of_not_ge h).le,hx.2⟩

#print axioms r7_classical_sound
#print axioms w13_classical_sound
#print axioms two_releases_classical_sound
end Berstein.Perron
