import HazelSparseCensus19
import HazelPreparedCensusCore19

/-! The expensive finite continued-fraction coordinate boxes are
independent of the ratio row. Prepare them once per geometric
case, then check exactly the same projections on each residual row.
No floating-point proxy or approximate cache is admitted. -/
namespace Berstein.HazelPreparedCensus19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelFlagCensus19 Berstein.HazelFlagHeight19
open Berstein.HazelProtectOne19 Berstein.HazelGroupedCensus19 Berstein.HazelSparseCensus19
open Berstein.HazelResidualCensusSound19

set_option maxHeartbeats 4000000
set_option maxRecDepth 50000

theorem prepared_projections_exact (bounds : WidthBounds) (v : GroupCase) (k : Int) :
    preparedProjections (prepareCase bounds v) k=cachedProjections bounds v k := by
  rfl

theorem exact_other_cache {i : Nat} (hi : i<42) :
    (exactOtherCache[i]?).getD []=otherBounds i := by
  simp [exactOtherCache,hi]

theorem prepared_coverage_fast_exact (bounds : WidthBounds) (groups : PreparedGroups) :
    preparedCoverageFast bounds groups=preparedCoverageCheck bounds groups := by
  unfold preparedCoverageFast preparedCoverageCheck
  apply List.all_congr rfl
  intro c
  apply Bool.eq_iff_iff.mpr
  simp only [List.all_eq_true]
  constructor <;> intro h other ho
  · have H : other<42 := List.mem_range.mp ho
    simpa [exact_other_cache H,prepareCase] using h other ho
  · have H : other<42 := List.mem_range.mp ho
    simpa [exact_other_cache H,prepareCase] using h other ho

theorem prepared_case_present {bounds : WidthBounds} {groups : PreparedGroups}
    (h : preparedCoverageCheck bounds groups=true) {c : CutCandidate} (hc : c∈cutCandidates)
    {other : Nat} (ho : other<42) (side flip : Bool) :
    prepareCase bounds ⟨c,other,side,flip⟩ ∈ groups c.rankTest (GroupCase.index ⟨c,other,side,flip⟩) := by
  have H := List.all_eq_true.mp h c hc
  have H := List.all_eq_true.mp H other (List.mem_range.mpr ho)
  have H := List.all_eq_true.mp H side (by cases side <;> simp)
  have H := List.all_eq_true.mp H flip (by cases flip <;> simp)
  simpa using H

/-- The cached data are certified against the actual exact continued
fraction boxes. Additional prepared cases only strengthen the check. -/
theorem prepared_census_sound {bounds : WidthBounds} {flags : Flags}
    {groups : PreparedGroups} {records : List ResidualRecord}
    (hc : preparedCensusCheck bounds flags groups records=true) :
    ResidualComplete bounds flags (sparseMissing records) := by
  intro c hm other side flip k z ho hk hk' hz ha
  let w : GroupCase := ⟨c,other,side,flip⟩
  let id := censusId c other side flip k
  obtain ⟨hgroups,hrecords⟩ := Bool.and_eq_true_iff.mp hc
  have hbounds := candidate_group_bounds hm
  have hid := census_id_group (v:=w) hbounds.2.2 ho ⟨hk,hk'⟩
  have hgroup := prepared_case_present hgroups hm ho side flip
  cases he : (residualMap records)[(c.rankTest,id)]? with
  | none => simp [sparseMissing,id,he,atomIn] at ha
  | some runs =>
    obtain ⟨v,hv,hkey,hruns⟩ := residual_lookup_source he
    have hvr : v.rank=c.rankTest := congrArg Prod.fst hkey
    have hvi : v.row=id := congrArg Prod.snd hkey
    have H := List.all_eq_true.mp hrecords v hv
    simp only [preparedRowCheck,Bool.and_eq_true] at H
    have hG : prepareCase bounds w∈groups v.rank (v.row/419) := by
      rw [hvr,hvi,hid.2.1]; exact hgroup
    have H := List.all_eq_true.mp H.2 (prepareCase bounds w) hG
    have ha' : atomIn v.runs z=true := by
      simpa [sparseMissing,id,he,hruns] using ha
    obtain ⟨ab,hab,hzab⟩ := List.any_eq_true.mp ha'
    have H := List.all_eq_true.mp H ab hab
    have hzab := of_decide_eq_true hzab
    have hzmem : z∈List.range' ab.1 (ab.2-ab.1) := by
      apply List.mem_range'.2
      exact ⟨z-ab.1,by omega,by omega⟩
    have H := List.all_eq_true.mp H z hzmem
    change cachedFlagCheck flags w ((v.row%419:Int)-419)
      (preparedProjections (prepareCase bounds w) ((v.row%419:Int)-419)) z=true at H
    rw [hvi,hid.2.2,prepared_projections_exact,cached_flag_exact] at H
    exact H

/-- The actual streamed fast replay tests these two conjuncts.
This is the exact premise of prepared_census_sound and the full
streamed prepared interval theorem, not an approximation. -/
theorem prepared_fast_census_exact (bounds : WidthBounds) (flags : Flags)
    (groups : PreparedGroups) (records : List ResidualRecord) :
    (preparedCoverageFast bounds groups && records.all (preparedRowCheck flags groups)) =
      preparedCensusCheck bounds flags groups records := by
  simp [preparedCensusCheck,prepared_coverage_fast_exact]

#print axioms prepared_projections_exact
#print axioms prepared_coverage_fast_exact
#print axioms prepared_fast_census_exact
#print axioms prepared_census_sound
end Berstein.HazelPreparedCensus19
