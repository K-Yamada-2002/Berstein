import AnnulusReuse
import AnnulusAtlasParser

open Berstein.TernaryAnnulusAtlasIO Berstein.SemanticAtlas Berstein.SparseReplayInput
open Berstein.GraphCertificate Berstein.TernaryAnnulus Berstein.AnnulusReuse
open Berstein.AnnulusAddresses Berstein.TernaryAnnulus.WideRoot

def main (args : List String) : IO UInt32 := do
  if args.length != 3 then throw (IO.userError "usage: graph.dat atlas.dat adopted.bin")
  let I ← load args[0]! parseInput
  let D ← load args[1]! parseAtlas
  let A ← IO.FS.readBinFile args[2]!
  unless I.states == 30 && I.bins == 281 && I.types == 32 &&
      A.size == I.states*I.states*I.bins*I.types do
    throw (IO.userError "wrong dimensions")
  unless (List.range I.states).all (fun i => Berstein.SparseGraph.checkRatios (Berstein.TernaryGraphLift.side I i)) &&
      checkAtlas I D Guard.profile && checkAtlas I D (profileOf true) &&
      checkAtlas I D (profileOf false) do throw (IO.userError "invalid ratio caches or semantic atlas")
  unless Bands.atlasLabelsOK I D && Bands.seedArmsCheck I D && allAddresses I A do
    throw (IO.userError "invalid annulus seed labels, arms, addresses or knots")
  unless covered I D A do
    for z in roots do
      unless checkWideRoot I D A (profileOf z.1) z.2.root z.2.types do
        throw (IO.userError s!"archived reuse graft failed at geometry {z.2.root.chart.geometry}")
    throw (IO.userError "archived reuse chain cover failed")
  unless coveredWide I D A Guard.profile FiniteGraft.span FiniteGraft.roots do
    throw (IO.userError "old finite graft cover failed")
  for a in addresses do
    if allAddresses I (A.set! a.flat 0) then
      throw (IO.userError s!"erased seed bit {a.flat} survived")
  let some r := roots.head? | throw (IO.userError "empty finite reuse")
  let j := r.2.types.head!
  let g := r.2.root.chart.geometry
  let k := (r.2.root.chart.bin - I.firstExponent).toNat
  let erased := ((g*I.bins+k)*I.types+j)
  if covered I D (A.set! erased 0) then
    throw (IO.userError "erased finite reuse bit survived")
  IO.println "30 ratio caches; 3 profile atlas checks; 76 labels; 38 arms; 19 annulus rows and knots"
  IO.println s!"{roots.length} new finite graft groups plus {FiniteGraft.roots.length} old groups; all covers accepted"
  IO.println "19 seed bit erasures and 1 finite-reuse bit erasure rejected"
  return 0
