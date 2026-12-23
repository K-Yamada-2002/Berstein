import FixedFloorRelease
import AnnulusAtlasParser

open Berstein.TernaryAnnulusAtlasIO Berstein.SemanticAtlas Berstein.SparseReplayInput
open Berstein.GraphCertificate Berstein.FixedFloorGuard Berstein.TernaryAnnulus.WideRoot
open Berstein.GuardTree

def main (args : List String) : IO UInt32 := do
  if args.length != 4 then throw (IO.userError "usage: atomic|nine graph.dat atlas.dat adopted.bin")
  let choose ← match args[0]! with
    | "atomic" => pure true
    | "nine" => pure false
    | _ => throw (IO.userError "bad fixture name")
  let guards := if choose then Berstein.FloorAtomic.guards else Berstein.FloorNine.guards
  let rows := if choose then Berstein.FloorAtomic.rows else Berstein.FloorNine.rows
  let span := if choose then Berstein.FloorAtomic.span else Berstein.FloorNine.span
  let I ← load args[1]! parseInput
  let D ← load args[2]! parseAtlas
  let A ← IO.FS.readBinFile args[3]!
  unless I.states == (if choose then 34 else 30) && I.bins == 281 &&
      I.types == 32 && A.size == I.states*I.states*I.bins*I.types do throw (IO.userError "bad dimensions")
  unless (List.range I.states).all (fun i =>
    Berstein.SparseGraph.checkRatios (Berstein.TernaryGraphLift.side I i)) do
    throw (IO.userError "invalid graph ratio caches")
  unless guards.all (fun c => checkAtlas I D (profile choose c.left c.right)) do
    throw (IO.userError "invalid semantic atlas")
  unless cover choose guards rows span I D A do
    for z in rows do
      unless itemOK choose guards I D A z do
        throw (IO.userError s!"graft failed at geometry {z.graft.root.chart.geometry}")
    throw (IO.userError "fixed-floor finite cover failed")
  let some r := rows.head? | throw (IO.userError "empty floor fixture")
  let j := r.graft.types.head!
  let g := r.graft.root.chart.geometry
  let k := (r.graft.root.chart.bin-I.firstExponent).toNat
  let addr := ((g*I.bins+k)*I.types+j)
  if cover choose guards rows span I D (A.set! addr 0) then
    throw (IO.userError "erased mandatory root bit survived")
  IO.println s!"all {I.states} ratio caches, {guards.length} ordered guard profiles/atlas checks and {rows.length} grafts passed"
  IO.println "erasing one mandatory root bit rejected"
  return 0
