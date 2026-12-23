import B19Entry

namespace Berstein.B19Guard
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.TernaryMarkovReceipt Berstein.TernaryAnnulus.WideRoot

/-- The concrete B19 root, with acceptance proved separately from the data. -/
theorem entry_sound (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (atlas : checkAtlas I D profile = true)
    (entry : checkWideRoot I D A profile releaseEntry.root releaseEntry.types = true)
    (successors : ∀ g < I.states*I.states,
      SparseGrouped.checkGeometry I A g (cells g) = true)
    (ratios : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (lower : ℝ) (upper : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  rational_band_sound I D A cells releaseEntry atlas entry
    (by decide +kernel) (by decide +kernel) successors ratios

/-- Connect the release's rational B19 lower bound to any already certified
span starting at the exact #53 cap. This does not replace the additional
radical guard needed to reach the exact numerical #58 lower bound. -/
theorem linked_left {r : ℝ}
    (older : Set.Icc SecondGuard.peakCap r ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum)
    (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (atlas : checkAtlas I D profile = true)
    (entry : checkWideRoot I D A profile releaseEntry.root releaseEntry.types = true)
    (successors : ∀ g < I.states*I.states,
      SparseGrouped.checkGeometry I A g (cells g) = true)
    (ratios : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (lower : ℝ) r ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  by_cases h : x ≤ (upper : ℝ)
  · exact entry_sound I D A cells atlas entry successors ratios ⟨hx.1,h⟩
  · exact older ⟨overlaps53.trans (le_of_lt (lt_of_not_ge h)),hx.2⟩

#print axioms entry_sound
#print axioms linked_left
end Berstein.B19Guard
