import AnnulusPeriodSeeds
import AnnulusScaleChainGate
import AnnulusAtlasParser
import RightAnnulusTemplates
import AnnulusTemplate

open Berstein.RightAnnulus Berstein.RightAnnulusReference Berstein.RightAnnulusWindow
open Berstein.TernaryAnnulusAtlasIO Berstein.SparseReplayInput Berstein.SemanticAtlas
open Berstein.GraphCertificate Berstein.GuardCases

def main (args : List String) : IO UInt32 := do
  let [graph, labels, bitmap] := args | throw (IO.userError "usage: graph atlas bitmap")
  let I ← load graph parseInput
  let D ← load labels parseAtlas
  let A ← IO.FS.readBinFile bitmap
  let p : Profile := ⟨[],[],Berstein.ProtectedRightGuard.protectedBans,4⟩
  unless I.states == 30 && I.bins == 281 && I.types == 32 && A.size == 8092800 do
    throw (IO.userError "wrong graph dimensions")
  unless checkAtlas I D p && periodSeeds.length == 45 && templates.length == 45 do
    throw (IO.userError "wrong exact atlas or seed list")
  let mut types := 0
  for ((s,T),i) in (periodSeeds.zip templates).zipIdx do
    unless s.left.head == T.lHead && s.right.head == T.rHead &&
      s.left.post == T.lPost && s.right.post == T.rPost &&
      Berstein.RightAnnulus.period == T.period && checkScaleAddresses I D p A s do
      throw (IO.userError s!"address/collar/shape/initial band check failed at seed {i}")
    unless checkScaleRatio I D s && checkHeightSeed I D s do
      throw (IO.userError s!"ratio/height failed at seed {i}")
    types := types+s.types.length
  for ((a,b),i) in (periodSeeds.zip (periodSeeds.drop 1)).zipIdx do
    unless checkNeighbors I D a b do
      throw (IO.userError s!"neighbor link failed at index {i}")
  unless checkScaleLink I D seed0 seed44 &&
      checkFirst I D seed0 (22603971129460006888483/5000000000000000000000) do
    throw (IO.userError "scale or finite-to-periodic link failed")
  IO.println "90 exact ratio endpoint boxes, 45 height gates, 44 neighboring links, all-level link and finite-to-periodic link accepted"
  let o := (seed0.geometry*I.bins+seed0.bin)*I.types+seed0.types.head!
  unless A[o]! == 1 && !checkScaleAddresses I D p (A.set! o 0) seed0 do
    throw (IO.userError "omitting first required band did not reject")
  IO.println s!"45 actual seeded addresses, 90 side shape/parity/collar gates, {types} selected types linked to ordered templates"
  IO.println s!"required type erasure rejected at index {o}"
  return 0
