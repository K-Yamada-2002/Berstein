import RightBridgeRelease
import AnnulusAtlasParser

open Berstein.TernaryAnnulusAtlasIO Berstein.SemanticAtlas Berstein.SparseReplayInput
open Berstein.GraphCertificate Berstein.RightBridge Berstein.RightBridgeGuard
open Berstein.TernaryAnnulus.WideRoot Berstein.GuardTree

def main (args : List String) : IO UInt32 := do
  if args.length != 3 then throw (IO.userError "usage: graph.dat atlas.dat adopted.bin")
  let I ← load args[0]! parseInput
  let D ← load args[1]! parseAtlas
  let A ← IO.FS.readBinFile args[2]!
  unless I.states == 30 && I.bins == 281 && I.types == 32 &&
      A.size == I.states*I.states*I.bins*I.types do throw (IO.userError "bad dimensions")
  unless (List.range I.states).all (fun i =>
    Berstein.SparseGraph.checkRatios (Berstein.TernaryGraphLift.side I i)) do
    throw (IO.userError "invalid graph ratio caches")
  unless ([0,1] : List (Fin 2)).all (fun i =>
    checkAtlas I D (profile i (caseAt i).left (caseAt i).right)) do
    throw (IO.userError "invalid semantic atlas")
  unless cover I D A do
    for z in rows do
      unless itemOK I D A z do
        throw (IO.userError s!"graft failed at geometry {z.graft.root.chart.geometry}")
    throw (IO.userError "upper finite cover failed")
  let some r := rows.head? | throw (IO.userError "empty upper fixture")
  let j := r.graft.types.head!
  let g := r.graft.root.chart.geometry
  let k := (r.graft.root.chart.bin-I.firstExponent).toNat
  let addr := ((g*I.bins+k)*I.types+j)
  if cover I D (A.set! addr 0) then
    throw (IO.userError "erased mandatory root bit survived")
  IO.println "all 30 ratio caches, 2 ancestor guard profiles/atlas checks and 9 grafts cover [4.52074150,4.52074679392250]"
  IO.println "erasing one mandatory root bit rejected"
  return 0
