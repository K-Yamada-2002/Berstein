import TernaryAnnulusFiniteData

namespace Berstein.TernaryAnnulus.FiniteGraft
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas
open Berstein.TernaryMarkovReceipt Berstein.TernaryAnnulus.WideRoot
open Berstein.TernaryAnnulus.Guard

theorem finite_release_sound (I : Input) (D : Atlas) (A : ByteArray) (C : ℕ → List Cell)
    (hA : checkAtlas I D profile = true)
    (hR : coveredWide I D A profile span roots = true)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (C g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  wide_family_sound I D A profile ready span roots C hA hR hC hP (by decide +kernel)

#print axioms finite_release_sound
end Berstein.TernaryAnnulus.FiniteGraft
