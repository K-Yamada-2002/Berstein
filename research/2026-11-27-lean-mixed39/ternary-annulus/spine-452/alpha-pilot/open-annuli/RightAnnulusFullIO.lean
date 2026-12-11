import AnnulusPeriodSeeds
import AnnulusAtlasParser
import RightAnnulusRelease
import RightAnnulusReference1
import RightAnnulusReference2
import RightAnnulusReference3
import RightAnnulusReference4
import RightAnnulusReference5

open Berstein.RightAnnulus Berstein.RightAnnulusReference
open Berstein.TernaryAnnulusAtlasIO Berstein.SparseReplayInput Berstein.SemanticAtlas
open Berstein.GraphCertificate Berstein.GuardCases

def attachReferences : List CertifiedSeed :=
  (periodSeeds.zip (pack1.zip (pack2.zip (pack3.zip (pack4.zip pack5))))).map
    fun (s,a,b,c,d,e) => ⟨s,[a.2,b.2,c.2,d.2,e.2]⟩

def main (args : List String) : IO UInt32 := do
  let [graph, labels, bitmap] := args | throw (IO.userError "usage: graph atlas bitmap")
  let I ← load graph parseInput
  let D ← load labels parseAtlas
  let A ← IO.FS.readBinFile bitmap
  unless I.states == 30 && I.bins == 281 && I.types == 32 && A.size == 8092800 do
    throw (IO.userError "wrong graph dimensions")
  unless checkAtlas I D annulusProfile && periodSeeds.length == 45 && attachReferences.length == 45 do
    throw (IO.userError "wrong exact atlas or seed list")
  let a::rest := attachReferences | throw (IO.userError "missing seeds")
  unless checkClosedData I D A a rest do throw (IO.userError "a joint annulus gate rejected")
  IO.println "joint all-scale data accepted: 45 exact physical seed families, 225 reference roots and 44 joins"
  let bad := {a with guards := a.guards.drop 1}
  unless !checkClosedData I D A bad rest do throw (IO.userError "omitting required reference did not reject")
  let b := lastOf a rest
  unless !checkNeighbors I D a.data b.data do
    throw (IO.userError "distant join accepted")
  IO.println "missing reference and distant join rejected"
  return 0
