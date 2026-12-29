import HazelFiniteChecks19

/-! Sound grouping by rank and state/parity row prefix, as in the
large native flag replay. A group lookup may be implemented by a
hash map; the finite group-coverage check validates the exact cases
rather than trusting its construction. Conservative extra cases
are harmless, but omitted candidate cases are rejected. -/
namespace Berstein.HazelGroupedCensus19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelFlagCensus19
open Berstein.HazelProtectOne19 Berstein.HazelResidualCensusSound19
open Berstein.HazelFiniteChecks19 Berstein.HazelFlagHeight19

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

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

theorem group_case_present {groups : Groups} (hc : groupCoverageCheck groups=true)
    {c : CutCandidate} (hm : c∈cutCandidates) {other : Nat} (ho : other<42)
    (side flip : Bool) :
    let v : GroupCase := ⟨c,other,side,flip⟩
    v∈groups c.rankTest v.index := by
  have H := List.all_eq_true.mp hc c hm
  have H := List.all_eq_true.mp H other (List.mem_range.mpr ho)
  have H := List.all_eq_true.mp H side (by cases side <;> simp)
  have H := List.all_eq_true.mp H flip (by cases flip <;> simp)
  simpa using H

theorem candidate_group_bounds_checked :
    cutCandidates.all (fun c => decide (5≤c.rankTest ∧ c.rankTest≤19 ∧ c.landing<42))=true := by
  decide +kernel

theorem candidate_group_bounds {c : CutCandidate} (hm : c∈cutCandidates) :
    5≤c.rankTest ∧ c.rankTest≤19 ∧ c.landing<42 :=
  of_decide_eq_true (List.all_eq_true.mp candidate_group_bounds_checked c hm)

theorem census_id_group {v : GroupCase} {k : Int}
    (hl : v.c.landing<42) (ho : v.other<42) (hk : -419≤k ∧ k<0) :
    let id := censusId v.c v.other v.side v.flip k
    id<rowCount ∧ id/419=v.index ∧ (id%419:Int)-419=k := by
  have hi : (k+419).toNat<419 := by omega
  have hindex : v.index<3528 := by
    unfold GroupCase.index
    cases v.side <;> cases v.flip <;> simp <;> omega
  have E : censusId v.c v.other v.side v.flip k =
      v.index*419+(k+419).toNat := by
    unfold censusId GroupCase.index
    cases v.flip <;> simp <;> omega
  rw [E]
  unfold rowCount
  omega

/-- Enumerate rows that actually have a residual band, then the small
group of candidates with that row prefix. This avoids scanning all
possible ratio bins separately for every marker. -/
def groupedResidualCheck (bounds : WidthBounds) (flags : Flags)
    (missing : Nat → Nat → Runs) (groups : Groups) : Bool :=
  (List.range 15).all fun j =>
    let r := j+5
    (List.range rowCount).all fun id =>
      let runs := missing r id
      if runs.isEmpty then true else
        let k : Int := (id%419:Int)-419
        (groups r (id/419)).all fun v =>
          runs.all fun (a,b) => (List.range' a (b-a)).all fun z =>
            checkCandidate bounds flags v.c v.other v.side v.flip k z

theorem grouped_residual_sound {bounds : WidthBounds} {flags : Flags}
    {missing : Nat → Nat → Runs} {groups : Groups}
    (hg : groupCoverageCheck groups=true)
    (hc : groupedResidualCheck bounds flags missing groups=true) :
    ResidualComplete bounds flags missing := by
  intro c hm other side flip k z ho hk hk' hz ha
  let v : GroupCase := ⟨c,other,side,flip⟩
  let id := censusId c other side flip k
  have hbounds := candidate_group_bounds hm
  have hid := census_id_group (v:=v) hbounds.2.2 ho ⟨hk,hk'⟩
  have hgroup := group_case_present hg hm ho side flip
  have H := List.all_eq_true.mp hc (c.rankTest-5) (List.mem_range.mpr (by omega : c.rankTest-5<15))
  have H := List.all_eq_true.mp H id (List.mem_range.mpr hid.1)
  have hr : c.rankTest-5+5=c.rankTest := by omega
  simp only [hr] at H
  have hne : (missing c.rankTest id).isEmpty=false := by
    cases he : missing c.rankTest id with
    | nil => simp [id,he,atomIn] at ha
    | cons a as => rfl
  simp only [hne,Bool.false_eq_true,if_false] at H
  have hG : v∈groups c.rankTest (id/419) := by rw [hid.2.1]; exact hgroup
  have H := List.all_eq_true.mp H v hG
  obtain ⟨ab,hab,hzab⟩ := List.any_eq_true.mp ha
  have H := List.all_eq_true.mp H ab hab
  have hzab := of_decide_eq_true hzab
  have hzmem : z∈List.range' ab.1 (ab.2-ab.1) := by
    apply List.mem_range'.2
    exact ⟨z-ab.1,by omega,by omega⟩
  have H := List.all_eq_true.mp H z hzmem
  change checkCandidate bounds flags c other side flip ((id%419:Int)-419) z=true at H
  have hkEq : (id%419:Int)-419=k := hid.2.2
  rwa [hkEq] at H

/-- The grouped check implies even the unoptimized direct Boolean
check, without any extra hypothesis on the validity of residual bands.
This permits substituting the grouped implementation into the final
single-certificate checker. -/
theorem direct_census_of_grouped {bounds : WidthBounds} {flags : Flags}
    {missing : Nat → Nat → Runs} {groups : Groups}
    (hg : groupCoverageCheck groups=true)
    (hc : groupedResidualCheck bounds flags missing groups=true) :
    residualCensusCheck bounds flags missing=true := by
  unfold residualCensusCheck
  apply List.all_eq_true.mpr
  intro c hm
  apply List.all_eq_true.mpr
  intro other ho
  apply List.all_eq_true.mpr
  intro side _
  apply List.all_eq_true.mpr
  intro flip _
  apply List.all_eq_true.mpr
  intro b hb
  apply List.all_eq_true.mpr
  intro ab hab
  apply List.all_eq_true.mpr
  intro z hz
  let k : Int := (b:Int)-419
  let v : GroupCase := ⟨c,other,side,flip⟩
  let id := censusId c other side flip k
  have hother : other<42 := List.mem_range.mp ho
  have hbin : b<419 := List.mem_range.mp hb
  have hk : -419≤k ∧ k<0 := by dsimp [k]; omega
  have hbounds := candidate_group_bounds hm
  have hid := census_id_group (v:=v) hbounds.2.2 hother hk
  have hgroup := group_case_present hg hm hother side flip
  have H := List.all_eq_true.mp hc (c.rankTest-5) (List.mem_range.mpr (by omega : c.rankTest-5<15))
  have H := List.all_eq_true.mp H id (List.mem_range.mpr hid.1)
  have hr : c.rankTest-5+5=c.rankTest := by omega
  simp only [hr] at H
  change ab∈missing c.rankTest id at hab
  have hne : (missing c.rankTest id).isEmpty=false := by
    cases he : missing c.rankTest id with
    | nil => simp [he] at hab
    | cons a as => rfl
  simp only [hne,Bool.false_eq_true,if_false] at H
  have hG : v∈groups c.rankTest (id/419) := by rw [hid.2.1]; exact hgroup
  have H := List.all_eq_true.mp H v hG
  have H := List.all_eq_true.mp H ab hab
  have H := List.all_eq_true.mp H z hz
  change checkCandidate bounds flags c other side flip ((id%419:Int)-419) z=true at H
  have hkEq : (id%419:Int)-419=k := hid.2.2
  rw [hkEq] at H
  exact H

/-- As in the native replay, compute each row/candidate's other-arm
projections once, then intersect those cached intervals with all
residual atoms. A failed width necessity gives an empty list. -/
def cachedProjections (bounds : WidthBounds) (v : GroupCase) (k : Int) : List Bnd :=
  if ratioPossible bounds v.c v.other v.side k then
    (otherBounds v.other).map fun o =>
      orientedProjection v.side v.flip (coordinateBox v.c.landing v.c.remain v.c.last)
        o (cut k) (cut (k+1))
  else []

theorem cached_projections_exact (bounds : WidthBounds) (v : GroupCase)
    (k : Int) (z : Nat) :
    (cachedProjections bounds v k).any (fun q => atomIntersects q z)=
      (ratioPossible bounds v.c v.other v.side k && candidateHeight v.c v.other v.side v.flip k z) := by
  cases h : ratioPossible bounds v.c v.other v.side k <;>
    simp [cachedProjections,h,candidateHeight,heightPossible,List.any_map,Function.comp_def]

def cachedFlagCheck (flags : Flags) (v : GroupCase) (k : Int)
    (projections : List Bnd) (z : Nat) : Bool :=
  !(projections.any (fun q => atomIntersects q z)) ||
    ((flags[censusId v.c v.other v.side v.flip k]?.getD []).contains
      (⟨z,v.side,v.c.s,v.c.origin,v.c.word⟩ : Flag))

theorem cached_flag_exact (bounds : WidthBounds) (flags : Flags)
    (v : GroupCase) (k : Int) (z : Nat) :
    cachedFlagCheck flags v k (cachedProjections bounds v k) z=
      checkCandidate bounds flags v.c v.other v.side v.flip k z := by
  unfold cachedFlagCheck checkCandidate
  rw [cached_projections_exact]

def groupedCachedResidualCheck (bounds : WidthBounds) (flags : Flags)
    (missing : Nat → Nat → Runs) (groups : Groups) : Bool :=
  (List.range 15).all fun j =>
    let r := j+5
    (List.range rowCount).all fun id =>
      let runs := missing r id
      if runs.isEmpty then true else
        let k : Int := (id%419:Int)-419
        (groups r (id/419)).all fun v =>
          let projections := cachedProjections bounds v k
          runs.all fun (a,b) => (List.range' a (b-a)).all fun z =>
            cachedFlagCheck flags v k projections z

theorem grouped_cached_check_exact (bounds : WidthBounds) (flags : Flags)
    (missing : Nat → Nat → Runs) (groups : Groups) :
    groupedCachedResidualCheck bounds flags missing groups=
      groupedResidualCheck bounds flags missing groups := by
  unfold groupedCachedResidualCheck groupedResidualCheck
  simp only [cached_flag_exact]

#print axioms cached_projections_exact
#print axioms cached_flag_exact
#print axioms grouped_cached_check_exact
#print axioms direct_census_of_grouped
#print axioms group_case_present
#print axioms candidate_group_bounds_checked
#print axioms census_id_group
#print axioms grouped_residual_sound
end Berstein.HazelGroupedCensus19
