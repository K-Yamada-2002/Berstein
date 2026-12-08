import FiveRoots
import SymmetricRoot

namespace Berstein.FiveGuard
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt

theorem chart_sound (I : Input) (D : Atlas) (A : ByteArray) (C : ℕ → List Cell)
    (ok : Berstein.SymmetricRoot.accept I D A p0 span roots C = true) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  Berstein.SymmetricRoot.family_sound I D A p0 span roots C proofs ok

#print axioms chart_sound
end Berstein.FiveGuard
