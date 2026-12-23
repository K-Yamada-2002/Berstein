import Short313Release
import AnnulusAtlasParser

open Berstein.TernaryAnnulusAtlasIO Berstein.SemanticAtlas Berstein.SparseReplayInput
open Berstein.GraphCertificate Berstein.Short313Release Berstein.Short313Guard
open Berstein.TernaryAnnulus.WideRoot

def main (args : List String) : IO UInt32 := do
  if args.length != 3 then throw (IO.userError "usage: graph.dat atlas.dat adopted.bin")
  let I ← load args[0]! parseInput
  let D ← load args[1]! parseAtlas
  let A ← IO.FS.readBinFile args[2]!
  unless I.states == 18 && I.bins == 281 && I.types == 32 &&
      A.size == I.states*I.states*I.bins*I.types do
    throw (IO.userError "wrong dimensions")
  unless (List.range I.states).all (fun i =>
    Berstein.SparseGraph.checkRatios (Berstein.TernaryGraphLift.side I i)) do
    throw (IO.userError "invalid graph ratio caches")
  unless guardCases.all (fun c => checkAtlas I D (profile c.left c.right)) do
    throw (IO.userError "invalid semantic atlas")
  unless cover I D A do
    for z in items do
      unless itemOK I D A z do
        throw (IO.userError s!"graft failed at geometry {z.graft.root.chart.geometry}")
    throw (IO.userError "short-313 finite cover failed")
  let erased := 1727614
  if cover I D (A.set! erased 0) then
    throw (IO.userError "lost floor row was not rejected")
  IO.println s!"all 18 ratio caches, {guardCases.length} ordered guard profiles, and {items.length} actual short-313 grafts accepted"
  IO.println "erasing actual floor row rejected"
  return 0
