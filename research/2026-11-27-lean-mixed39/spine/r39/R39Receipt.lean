import R39Roots
import SymmetricRoot
import R43Receipt

namespace Berstein.R39Guard
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt
open Berstein.GuardedFamily Berstein.RootBridge

/-- #39 and #42 use exactly the same graph, atlas, mask and successors.
The only different acceptance tests are the two sets of guarded entrances. -/
def acceptMixed (I : Input) (D : Atlas) (A : ByteArray) (C : ℕ → List Cell) : Bool :=
  (Berstein.SymmetricRoot.accept I D A p0 span39 roots39 C && Berstein.SymmetricRoot.checkGrafts I D A p0 span42 roots42)

theorem common_sound (I : Input) (D : Atlas) (A : ByteArray) (C : ℕ → List Cell)
    (ok : acceptMixed I D A C = true) :
    Set.Icc (span42.lo : ℝ) (span39.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  rcases Bool.and_eq_true_iff.mp ok with ⟨h39,hRoots42⟩
  have h42 : Berstein.SymmetricRoot.accept I D A p0 span42 roots42 C = true := by
    simp only [Berstein.SymmetricRoot.accept,Bool.and_eq_true] at h39 ⊢
    exact ⟨⟨⟨⟨h39.1.1.1.1,h39.1.1.1.2⟩,hRoots42⟩,h39.1.2⟩,h39.2⟩
  intro x hx
  have join : (span39.lo : ℝ) = (span42.hi : ℝ) := by norm_num [span39,span42]
  by_cases h : x ≤ (span42.hi : ℝ)
  · exact Berstein.SymmetricRoot.family_sound I D A p0 span42 roots42 C proof42 h42 ⟨hx.1,h⟩
  · exact Berstein.SymmetricRoot.family_sound I D A p0 span39 roots39 C proof39 h39
      ⟨join.trans_le (lt_of_not_ge h).le,hx.2⟩

theorem six_releases_sound (I₀ I₁ I₂ I₃ I₄ I₅ : Input)
    (D₀ D₁ D₂ D₃ D₄ D₅ : Atlas) (A₀ A₁ A₂ A₃ A₄ A₅ : ByteArray)
    (C₀ C₁ C₂ C₃ C₄ C₅ : ℕ → List Cell)
    (ok₀ : OutwardGuard.acceptSharp I₀ D₀ A₀ C₀ = true)
    (ok₁ : R7Receipt.accept I₁ D₁ A₁ C₁ = true)
    (ok₂ : W13Receipt.accept I₂ D₂ A₂ C₂ = true)
    (ok₃ : R46Guard.acceptSharp I₃ D₃ A₃ C₃ = true)
    (ok₄ : accept I₄ D₄ A₄ R43Guard.p0 R43Guard.span R43Guard.roots C₄ = true)
    (ok₅ : acceptMixed I₅ D₅ A₅ C₅ = true) :
    Set.Icc OutwardGuard.largerException (span39.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  have join : (span42.lo : ℝ) ≤ (R43Guard.span.hi : ℝ) := by norm_num [span42,R43Guard.span]
  by_cases h : x ≤ (R43Guard.span.hi : ℝ)
  · exact R43Guard.five_releases_sound I₀ I₁ I₂ I₃ I₄
      D₀ D₁ D₂ D₃ D₄ A₀ A₁ A₂ A₃ A₄ C₀ C₁ C₂ C₃ C₄ ok₀ ok₁ ok₂ ok₃ ok₄ ⟨hx.1,h⟩
  · exact common_sound I₅ D₅ A₅ C₅ ok₅ ⟨join.trans (lt_of_not_ge h).le,hx.2⟩

#print axioms common_sound
#print axioms six_releases_sound
end Berstein.R39Guard
