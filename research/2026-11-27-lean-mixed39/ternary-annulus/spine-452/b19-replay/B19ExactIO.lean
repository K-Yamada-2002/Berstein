import B19Exact
import AnnulusAtlasParser
import B19GuardInputs
import B19PointedData

open Berstein.B19Sharp Berstein.TernaryAnnulusAtlasIO Berstein.SemanticAtlas
open Berstein.SparseReplayInput Berstein.GraphCertificate Berstein.DirectChart
open Berstein.TernaryAnnulus.WideRoot
open Berstein.TernaryGraphLift (side)

def main (args : List String) : IO UInt32 := do
  let [graph, atlas, bitmap, mode] := args | throw (IO.userError "usage: graph atlas bitmap full|entry")
  unless mode == "full" || mode == "entry" do throw (IO.userError "unknown check mode")
  unless checkInputs pointed do throw (IO.userError "sharp finite guard rejected")
  IO.println "B19: 64 marked-position checks and both periodic greedy checks accepted"
  unless !checkInputs (pointed.drop 1) do throw (IO.userError "missing pointed case accepted")
  unless !checkInputs ((-32, ".") :: pointed.drop 1) do throw (IO.userError "truncated pointed case accepted")
  IO.println "B19 sharp guard controls reject missing and truncated pointed trees"
  let i ← load graph parseInput
  let d ← load atlas parseAtlas
  let a ← IO.FS.readBinFile bitmap
  unless i.states == 130 && i.bins == 281 && i.types == 32 &&
      a.size == i.states*i.states*i.bins*i.types do throw (IO.userError "bad dimensions")
  unless (List.range i.states).all (fun j => Berstein.SparseGraph.checkRatios (side i j)) do
    throw (IO.userError "bad graph ratios")
  if mode == "full" then
    unless checkAtlas i d profile do throw (IO.userError "rejected semantic atlas")
  unless checkWideRoot i d a profile exactEntry.root exactEntry.types do
    throw (IO.userError "rejected released B19 entry")
  let offset := 76337486
  unless a[offset]! == 1 do throw (IO.userError "expected released selected row")
  if checkWideRoot i d (a.set! offset 0) profile exactEntry.root exactEntry.types then
    throw (IO.userError "erased selected row was incorrectly accepted")
  IO.println s!"B19 exact-proof physical entry accepted; erasure rejected (index 76337486); full atlas executed={mode == "full"}"
  return 0
