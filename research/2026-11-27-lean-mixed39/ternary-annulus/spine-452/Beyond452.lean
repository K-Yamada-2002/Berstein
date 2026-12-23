import Berstein452
import RightAttachRelease
import RightBridgeRelease

namespace Berstein.Release452
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryMarkovReceipt

structure AttachOK (t : Table) : Prop extends CoreOK t where
  atlas : ∀ i : Fin 5, checkAtlas t.I t.D
    (RightAttachGuard.profile i (RightAttach.caseAt i).left (RightAttach.caseAt i).right) = true
  entry : RightAttach.cover t.I t.D t.A = true

structure BridgeOK (t : Table) : Prop extends CoreOK t where
  atlas : ∀ i : Fin 2, checkAtlas t.I t.D
    (RightBridgeGuard.profile i (RightBridge.caseAt i).left (RightBridge.caseAt i).right) = true
  entry : RightBridge.cover t.I t.D t.A = true

/-- The first two positive right attachments reuse the two fully replayed
tables. The fixed-exception and periodic-alpha certificates are separate. -/
theorem beyond452 {a : ℝ} (upper annulus : Table)
    (h : Set.Icc a (113/25 : ℝ) ⊆ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum)
    (ha : AttachOK upper) (hb : BridgeOK annulus) :
    Set.Icc a (1808298717569/400000000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  RightBridge.join_bridge
    (RightAttach.join_attachment h
      (RightAttach.attachment_sound upper.I upper.D upper.A upper.cells ha.atlas ha.entry ha.succ ha.ratios))
    (RightBridge.bridge_sound annulus.I annulus.D annulus.A annulus.cells hb.atlas hb.entry hb.succ hb.ratios)

#print axioms beyond452
end Berstein.Release452
