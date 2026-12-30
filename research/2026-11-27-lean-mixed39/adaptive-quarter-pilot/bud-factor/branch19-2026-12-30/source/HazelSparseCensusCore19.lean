import HazelFlagCensus19
import HazelProtectOne19
import Std.Data.HashMap.Lemmas

/-! Computational core shared by the grouped reference proof and
the sparse streaming replay. Separating these definitions from
the mathematical implication avoids linking all the proof-only
modules into the native executable. Definitions are identical to
the corresponding checked 29/30 December wrappers. -/
namespace Berstein.HazelGroupedCensus19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelFlagCensus19
open Berstein.HazelProtectOne19 Berstein.HazelFlagHeight19

structure GroupCase where
  c : CutCandidate
  other : Nat
  side : Bool
  flip : Bool
  deriving DecidableEq, Repr

def GroupCase.index (v : GroupCase) : Nat :=
  ((if v.side then v.other else v.c.landing)*42 +
    (if v.side then v.c.landing else v.other))*2 + (if v.flip then 1 else 0)

abbrev Groups := Nat → Nat → List GroupCase

/-- All exact cases appear at their rank and row-prefix group.
This check is small relative to the atom census. -/
def groupCoverageCheck (groups : Groups) : Bool :=
  cutCandidates.all fun c =>
    (List.range 42).all fun other =>
      [false,true].all fun side =>
        [false,true].all fun flip =>
          let v : GroupCase := ⟨c,other,side,flip⟩
          (groups c.rankTest v.index).contains v

def cachedProjections (bounds : WidthBounds) (v : GroupCase) (k : Int) : List Bnd :=
  if ratioPossible bounds v.c v.other v.side k then
    (otherBounds v.other).map fun o =>
      orientedProjection v.side v.flip (coordinateBox v.c.landing v.c.remain v.c.last)
        o (cut k) (cut (k+1))
  else []

def coreCensusId (c : CutCandidate) (other : Nat) (side flip : Bool) (k : Int) : Nat :=
  ((if side then other else c.landing)*42 +
    (if side then c.landing else other))*2*419 + (if flip then 419 else 0) +
    (k+419).toNat

def cachedFlagCheck (flags : Flags) (v : GroupCase) (k : Int)
    (projections : List Bnd) (z : Nat) : Bool :=
  !(projections.any (fun q => atomIntersects q z)) ||
    ((flags[coreCensusId v.c v.other v.side v.flip k]?.getD []).contains
      (⟨z,v.side,v.c.s,v.c.origin,v.c.word⟩ : Flag))


end Berstein.HazelGroupedCensus19

namespace Berstein.HazelSparseCensus19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelFlagCensus19
open Berstein.HazelProtectOne19 Berstein.HazelGroupedCensus19

structure ResidualRecord where
  rank : Nat
  row : Nat
  runs : Runs

def ResidualRecord.key (v : ResidualRecord) : Nat × Nat := (v.rank,v.row)

abbrev ResidualMap := Std.HashMap (Nat × Nat) Runs

def residualMap (records : List ResidualRecord) : ResidualMap :=
  records.foldl (fun m v => m.insert v.key v.runs) {}

def sparseMissing (records : List ResidualRecord) : Nat → Nat → Runs :=
  let m := residualMap records
  fun r id => (m[(r,id)]?).getD []

def sparseRowCheck (bounds : WidthBounds) (flags : Flags) (groups : Groups)
    (v : ResidualRecord) : Bool :=
  decide (5≤v.rank ∧ v.rank≤19 ∧ v.row<rowCount) &&
  v.runs.all (fun (a,b) => decide (a<b ∧ b≤208)) &&
  ((groups v.rank (v.row/419)).all fun w =>
    let k : Int := (v.row%419:Int)-419
    let projections := cachedProjections bounds w k
    v.runs.all fun (a,b) => (List.range' a (b-a)).all fun z =>
      cachedFlagCheck flags w k projections z)

def sparseCensusCheck (bounds : WidthBounds) (flags : Flags) (groups : Groups)
    (records : List ResidualRecord) : Bool :=
  groupCoverageCheck groups && records.all (sparseRowCheck bounds flags groups)


end Berstein.HazelSparseCensus19
