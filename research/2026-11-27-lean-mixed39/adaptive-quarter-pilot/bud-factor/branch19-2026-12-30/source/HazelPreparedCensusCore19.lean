import HazelSparseCensusCore19

/-! The expensive finite continued-fraction coordinate boxes are
independent of the ratio row. Prepare them once per geometric
case, then check exactly the same projections on each residual row.
No floating-point proxy or approximate cache is admitted. -/
namespace Berstein.HazelPreparedCensus19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelFlagCensus19 Berstein.HazelFlagHeight19
open Berstein.HazelProtectOne19 Berstein.HazelGroupedCensus19 Berstein.HazelSparseCensus19

set_option maxHeartbeats 4000000
set_option maxRecDepth 50000

structure PreparedCase where
  v : GroupCase
  known : Bnd
  others : List Bnd
  width : Rat
  deriving DecidableEq

def prepareCase (bounds : WidthBounds) (v : GroupCase) : PreparedCase :=
  ⟨v,coordinateBox v.c.landing v.c.remain v.c.last,otherBounds v.other,
    bounds v.c.landing v.other v.c.origin (v.c.word.take v.c.s)⟩

abbrev PreparedGroups := Nat → Nat → List PreparedCase

def preparedCoverageCheck (bounds : WidthBounds) (groups : PreparedGroups) : Bool :=
  cutCandidates.all fun c =>
    (List.range 42).all fun other =>
      [false,true].all fun side =>
        [false,true].all fun flip =>
          let v : GroupCase := ⟨c,other,side,flip⟩
          (groups c.rankTest v.index).contains (prepareCase bounds v)

/-- Share the reference geometry across every side/flip check.
The box cache is built by exact Lean evaluation, not supplied externally. -/
def exactOtherCache : Array (List Bnd) :=
  (List.range 42).toArray.map otherBounds

def preparedCoverageFast (bounds : WidthBounds) (groups : PreparedGroups) : Bool :=
  let cache := exactOtherCache
  cutCandidates.all fun c =>
    let known := coordinateBox c.landing c.remain c.last
    (List.range 42).all fun other =>
      let others := cache[other]?.getD []
      let width := bounds c.landing other c.origin (c.word.take c.s)
      [false,true].all fun side =>
        [false,true].all fun flip =>
          let v : GroupCase := ⟨c,other,side,flip⟩
          (groups c.rankTest v.index).contains ⟨v,known,others,width⟩

def preparedProjections (v : PreparedCase) (k : Int) : List Bnd :=
  if v.v.c.s=0 || decide ((if v.v.side then cut k else 1/cut (k+1)) ≤ v.width)
  then v.others.map fun o => orientedProjection v.v.side v.v.flip v.known o (cut k) (cut (k+1))
  else []

def preparedRowCheck (flags : Flags) (groups : PreparedGroups) (v : ResidualRecord) : Bool :=
  decide (5≤v.rank ∧ v.rank≤19 ∧ v.row<rowCount) &&
  v.runs.all (fun (a,b) => decide (a<b ∧ b≤208)) &&
  ((groups v.rank (v.row/419)).all fun w =>
    let k : Int := (v.row%419:Int)-419
    let projections := preparedProjections w k
    v.runs.all fun (a,b) => (List.range' a (b-a)).all fun z =>
      cachedFlagCheck flags w.v k projections z)

def preparedCensusCheck (bounds : WidthBounds) (flags : Flags) (groups : PreparedGroups)
    (records : List ResidualRecord) : Bool :=
  preparedCoverageCheck bounds groups && records.all (preparedRowCheck flags groups)

end Berstein.HazelPreparedCensus19
