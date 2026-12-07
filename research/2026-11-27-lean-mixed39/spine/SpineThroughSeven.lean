import SecondCombined
import SevenReceipt

namespace Berstein.GuardedSpine
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt
open Berstein.GuardedFamily

/-- One conclusion for the whole checked left spine once the pending
immutable bridge and seven-palindrome tables have also accepted. -/
theorem connected_left_spine_sound
    (I₅₃ I₅₂ I₇ I₁₃ I₄₆ I₄₃ I₃₉ Iₚ : Input)
    (D₅₃ D₅₂ D₇ D₁₃ D₄₆ D₄₃ D₃₉ Dₚ : Atlas)
    (A₅₃ A₅₂ A₇ A₁₃ A₄₆ A₄₃ A₃₉ Aₚ : ByteArray)
    (C₅₃ C₅₂ C₇ C₁₃ C₄₆ C₄₃ C₃₉ Cₚ : ℕ → List Cell)
    (h₅₃ : SecondGuard.acceptSharp I₅₃ D₅₃ A₅₃ C₅₃ = true)
    (h₅₂ : OutwardGuard.acceptSharp I₅₂ D₅₂ A₅₂ C₅₂ = true)
    (h₇ : R7Receipt.accept I₇ D₇ A₇ C₇ = true)
    (h₁₃ : W13Receipt.accept I₁₃ D₁₃ A₁₃ C₁₃ = true)
    (h₄₆ : R46Guard.acceptSharp I₄₆ D₄₆ A₄₆ C₄₆ = true)
    (h₄₃ : accept I₄₃ D₄₃ A₄₃ R43Guard.p0 R43Guard.span R43Guard.roots C₄₃ = true)
    (h₃₉ : R39Guard.acceptMixed I₃₉ D₃₉ A₃₉ C₃₉ = true)
    (hₚ : SymmetricRoot.accept Iₚ Dₚ Aₚ SevenGuard.p0 SevenGuard.span SevenGuard.roots Cₚ = true) :
    Set.Icc SecondGuard.peakCap (SevenGuard.span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  have after : OutwardGuard.largerException ≤ (W13RootData.span.hi : ℝ) := by
    have h := OutwardGuard.rational_test_le_exact
    have box := OutwardGuard.larger_exact
    obtain ⟨z,w,hz,zz,hw,ww,exact⟩ := box
    have zup : z ≤ (3.17 : ℝ) := by
      by_contra! H
      nlinarith [mul_pos (sub_pos.mpr H) (show 0 < z+(3.17 : ℝ) by linarith)]
    have wlow : (502.58 : ℝ) ≤ w := by
      by_contra! H
      nlinarith [mul_pos (sub_pos.mpr H) (show 0 < w+(502.58 : ℝ) by linarith)]
    have wup : w ≤ (502.59 : ℝ) := by
      by_contra! H
      nlinarith [mul_pos (sub_pos.mpr H) (show 0 < w+(502.59 : ℝ) by linarith)]
    rw [exact]
    norm_num [W13RootData.span]
    linarith
  have touch : (SevenGuard.span.lo : ℝ) = (R39Guard.span39.hi : ℝ) := by
    norm_num [SevenGuard.span,R39Guard.span39]
  by_cases hp : x ≤ (SevenGuard.span.lo : ℝ)
  · by_cases h : x ≤ W13RootData.span.hi
    · exact SecondGuard.four_releases_sound I₅₃ I₅₂ I₇ I₁₃
        D₅₃ D₅₂ D₇ D₁₃ A₅₃ A₅₂ A₇ A₁₃ C₅₃ C₅₂ C₇ C₁₃ h₅₃ h₅₂ h₇ h₁₃ ⟨hx.1,h⟩
    · exact R39Guard.six_releases_sound I₅₂ I₇ I₁₃ I₄₆ I₄₃ I₃₉ D₅₂ D₇ D₁₃ D₄₆ D₄₃ D₃₉
        A₅₂ A₇ A₁₃ A₄₆ A₄₃ A₃₉ C₅₂ C₇ C₁₃ C₄₆ C₄₃ C₃₉ h₅₂ h₇ h₁₃ h₄₆ h₄₃ h₃₉
        ⟨after.trans (lt_of_not_ge h).le,touch ▸ hp⟩
  · exact SevenGuard.chart_sound Iₚ Dₚ Aₚ Cₚ hₚ ⟨(lt_of_not_ge hp).le,hx.2⟩

#print axioms connected_left_spine_sound
end Berstein.GuardedSpine
