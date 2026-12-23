import SevenReceipt
import FiveReceipt

namespace Berstein.GuardedSpine
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt
open Berstein.GuardedFamily

private theorem join {a b c d : ℝ} {s : Set ℝ}
    (h₀ : Set.Icc a b ⊆ s) (h₁ : Set.Icc c d ⊆ s) (h : c ≤ b) :
    Set.Icc a d ⊆ s := by
  intro x hx
  by_cases H : x ≤ b
  · exact h₀ ⟨hx.1,H⟩
  · exact h₁ ⟨h.trans (le_of_lt (lt_of_not_ge H)),hx.2⟩

/-- One theorem consuming only the five certificates replayed on the patched
checker. No legacy compiled acceptance is a premise of this statement. -/
theorem patched_spine_sound
    (I₄₆ I₄₃ I₃₉ I₇ I₅ : Input) (D₄₆ D₄₃ D₃₉ D₇ D₅ : Atlas)
    (A₄₆ A₄₃ A₃₉ A₇ A₅ : ByteArray) (C₄₆ C₄₃ C₃₉ C₇ C₅ : ℕ → List Cell)
    (h₄₆ : R46Guard.acceptSharp I₄₆ D₄₆ A₄₆ C₄₆ = true)
    (h₄₃ : accept I₄₃ D₄₃ A₄₃ R43Guard.p0 R43Guard.span R43Guard.roots C₄₃ = true)
    (h₃₉ : R39Guard.acceptMixed I₃₉ D₃₉ A₃₉ C₃₉ = true)
    (h₇ : SymmetricRoot.accept I₇ D₇ A₇ SevenGuard.p0 SevenGuard.span SevenGuard.roots C₇ = true)
    (h₅ : SymmetricRoot.accept I₅ D₅ A₅ FiveGuard.p0 FiveGuard.span FiveGuard.roots C₅ = true) :
    Set.Icc (R46Guard.profile.cap : ℝ) (FiveGuard.span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  exact join
    (join
      (join
        (R46Guard.sharp_both_sound I₄₆ D₄₆ A₄₆ C₄₆ h₄₆)
        (R43Guard.actual_chart_sound I₄₃ D₄₃ A₄₃ C₄₃ h₄₃)
        (by norm_num [R43Guard.span,R46Guard.sharpSpan,R46RootData.span]))
      (SevenGuard.mixed_and_seven_sound I₃₉ I₇ D₃₉ D₇ A₃₉ A₇ C₃₉ C₇ h₃₉ h₇)
      (by norm_num [R39Guard.span42,R43Guard.span]))
    (FiveGuard.chart_sound I₅ D₅ A₅ C₅ h₅)
    (by norm_num [FiveGuard.span,SevenGuard.span])

#print axioms patched_spine_sound
end Berstein.GuardedSpine
