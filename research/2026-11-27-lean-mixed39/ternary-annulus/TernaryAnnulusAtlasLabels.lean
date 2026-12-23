import TernaryAnnulusLabels
import TernaryAnnulusBits
import SemanticAtlas

namespace Berstein.TernaryAnnulus.Bands
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open HallRay.ContinuedFraction Berstein.PeriodicLabels

/-- The array order agrees with the arithmetic: each seed contributes
left lower, left upper, right lower, right upper. -/
def seedAtlasLabel (I : Input) (D : Atlas) (i : ℕ) : Label :=
  let row := seedRows[i/4]?.getD default
  let side := if i%4 < 2 then row.geometry / I.states else row.geometry % I.states
  let e := move I side 0
  label D (idx D side (if i%2 = 0 then e.lowerId else e.upperId))

def atlasLabelsOK (I : Input) (D : Atlas) : Bool :=
  (List.range 76).all (fun i => greedyLabelOK (seedAtlasLabel I D i) (initial i).1 (initial i).2)

theorem atlasLabel_value {I : Input} {D : Atlas} (ok : atlasLabelsOK I D = true)
    (i : ℕ) (h : i < 76) :
    val (seedAtlasLabel I D i) = value 0 (chosenTail i) := by
  have C := List.all_eq_true.mp ok i (List.mem_range.mpr h)
  unfold val chosenTail
  rw [greedyLabel_sound C]

#print axioms atlasLabel_value
end Berstein.TernaryAnnulus.Bands
