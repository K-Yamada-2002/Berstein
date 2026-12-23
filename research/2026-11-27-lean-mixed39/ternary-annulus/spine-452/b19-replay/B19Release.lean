import B19Exact
import B19GuardInputs

namespace Berstein.B19Sharp
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.TernaryMarkovReceipt Berstein.TernaryAnnulus.WideRoot

/-- The exact B19 extension in the existing connected component. The
certificate is arbitrary; completeness of the checked rows and near
cases, not the generator, is what licenses the conclusion. -/
theorem linked_exact_of_checks {r : ℝ}
    (leftSpine : Set.Icc SecondGuard.peakCap r ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum)
    (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (near : List (ℤ × String)) (hn : checkInputs near = true)
    (atlas : checkAtlas I D profile = true)
    (entry : checkWideRoot I D A profile exactEntry.root exactEntry.types = true)
    (closure : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (ratios : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc B19Guard.reportedSharp r ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  exact_left_link leftSpine I D A cells (checkInputs_sound near hn) atlas entry closure ratios

#print axioms linked_exact_of_checks
end Berstein.B19Sharp
