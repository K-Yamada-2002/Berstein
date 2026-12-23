import RightFixedEntries
import RightFixedAccept
import AnnulusAtlasParser
import RightFixedJoined

open Berstein.TernaryAnnulusAtlasIO Berstein.SemanticAtlas
open Berstein.GraphCertificate Berstein.RootBridge Berstein.DirectChart
open Berstein.TernaryGraphLift Berstein.SparseReplayInput Berstein.FixedExceptionSuffix
open Berstein.RightFixedEntries Berstein.TernaryAnnulus.WideRoot
open Berstein.RightFixedAccept

def main (args : List String) : IO UInt32 := do
  let [graph, labels, bitmap] := args | throw (IO.userError "usage: graph atlas bitmap")
  let I ← load graph parseInput
  let D ← load labels parseAtlas
  let A ← IO.FS.readBinFile bitmap
  let p := Berstein.RightGraftCollars.profile
  unless I.states == 30 && I.bins == 281 && I.types == 32 && A.size == 8092800 do
    throw (IO.userError "wrong length-four graph dimensions")
  unless checkAtlas I D p do throw (IO.userError "wrong semantic atlas")
  let arms := Berstein.RightGraftCollars.archived.toArray
  unless allRoots.length == 93 && arms.size == 186 do throw (IO.userError "missing archived roots")
  let mut checked := 0
  let mut combined : Array CertRoot := #[]
  for i in [:allRoots.length] do
    let some z := allRoots[i]? | throw (IO.userError "missing root")
    let l := leftIndex I z.root
    let r := rightIndex I z.root
    let some cL := arms[2*i]? | throw (IO.userError "missing left collar")
    let some cR := arms[2*i+1]? | throw (IO.userError "missing right collar")
    unless armOK (z.root.chart.arms.left.map Subtype.val) l cL D &&
           armOK (z.root.chart.arms.right.map Subtype.val) r cR D do
      throw (IO.userError s!"bad archived collar {i}")
    unless checkWideRoot I D A (numericalProfile p) z.root z.types do
      throw (IO.userError s!"bad numeric entry {i}, geometry {z.root.chart.geometry}")
    combined := combined.push ⟨z,cL,cR⟩
    checked := checked + z.types.length
  unless checkSpan I D A exactSpan combined.toList do
    throw (IO.userError "archived finite entry intervals do not cover the proclaimed span")
  unless Berstein.RightFixedJoined.links combined.toList do
    throw (IO.userError "fixed words, collar lengths, or cap-to-entry-floor link rejected")
  IO.println "all 93 checked entry roots linked to kernel-checked noncentral guards"
  let z := root0
  let off := (z.root.chart.geometry*I.bins+binIndex I z.root)*I.types+z.types.head!
  unless A[off]! == 1 && !checkWideRoot I D (A.set! off 0) (numericalProfile p) z.root z.types do
    throw (IO.userError "erasing required selected entry row must reject")
  let some first := arms[0]? | throw (IO.userError "missing first collar")
  let bad : Berstein.RightGraftCollars.RootCollar := {first with context := [2,2,2,2,2]}
  if armOK (z.root.chart.arms.left.map Subtype.val) (leftIndex I z.root) bad D then
    throw (IO.userError "wrong cut context accepted")
  IO.println s!"93 physical roots, 186 collars, {checked} selected type instances, and finite entry cover accepted"
  IO.println s!"entry row {off} erasure and wrong collar rejected"
  return 0
