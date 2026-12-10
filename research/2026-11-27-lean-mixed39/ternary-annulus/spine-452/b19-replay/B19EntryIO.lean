import B19Entry
import AnnulusAtlasParser

open Berstein.B19Guard Berstein.TernaryAnnulusAtlasIO Berstein.SemanticAtlas
open Berstein.SparseReplayInput Berstein.GraphCertificate Berstein.DirectChart
open Berstein.TernaryAnnulus.WideRoot
open Berstein.TernaryGraphLift (side)

def main (args : List String) : IO UInt32 := do
  let [graph, atlas, bitmap] := args | throw (IO.userError "usage: graph atlas bitmap")
  let i ← load graph parseInput
  let d ← load atlas parseAtlas
  let a ← IO.FS.readBinFile bitmap
  unless i.states == 130 && i.bins == 281 && i.types == 32 &&
      a.size == i.states*i.states*i.bins*i.types do throw (IO.userError "bad dimensions")
  unless (List.range i.states).all (fun j => Berstein.SparseGraph.checkRatios (side i j)) do
    throw (IO.userError "bad graph ratios")
  unless checkAtlas i d profile do throw (IO.userError "rejected semantic atlas")
  unless checkWideRoot i d a profile releaseEntry.root releaseEntry.types do
    throw (IO.userError "rejected released B19 entry")
  let offset := 76337486
  unless a[offset]! == 1 do throw (IO.userError "expected released selected row")
  if checkWideRoot i d (a.set! offset 0) profile releaseEntry.root releaseEntry.types then
    throw (IO.userError "erased selected row was incorrectly accepted")
  IO.println "B19 graph ratios, semantic atlas and original physical entry accepted; erasure rejected (index 76337486)"
  return 0
