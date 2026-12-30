import HazelPartitionedCertificate19
import HazelSparseCensusCore19
import Std.Data.HashMap.Lemmas

/-! A sparse, indexed residual representation. The lookup is built
from the very records whose candidate/atom checks are run; omission
of a nonempty residual remains impossible because the complement
checker is applied to the *same* lookup. -/
namespace Berstein.HazelSparseCensus19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelBranch19
open Berstein.HazelProtectOne19 Berstein.HazelFlagCensus19
open Berstein.HazelResidualCensusSound19 Berstein.HazelGroupedCensus19
open Berstein.HazelChosenWidth19 Berstein.HazelFiniteChecks19
open Berstein.HazelBranchCertified19 Berstein.HazelCertificateBinding19
open Berstein.HazelBranchCertificate19 Berstein.HazelPartitionedCertificate19
open Berstein.HazelActualHeightTest19 (flagGeometryCheck)
open Berstein.HazelRankPilot (geometryCheck)

set_option maxRecDepth 50000
set_option maxHeartbeats 2000000

/-- All stored values came from a checked record, even if the external
parser supplied duplicates. The native parser additionally rejects
duplicate/out-of-order records so its input is unambiguous. -/
theorem lookup_foldl_source (records : List ResidualRecord) (m : ResidualMap)
    (key : Nat × Nat) (runs : Runs)
    (h : (records.foldl (fun m v => m.insert v.key v.runs) m)[key]? = some runs) :
    m[key]?=some runs ∨ ∃ v∈records, v.key=key ∧ v.runs=runs := by
  induction records generalizing m with
  | nil => exact Or.inl h
  | cons v vs ih =>
    rw [List.foldl_cons] at h
    rcases ih (m.insert v.key v.runs) h with hnew|⟨w,hw,hkey,hr⟩
    · rw [Std.HashMap.getElem?_insert] at hnew
      by_cases H : v.key=key
      · exact Or.inr ⟨v,by simp,H,by simpa [H] using hnew⟩
      · exact Or.inl (by simpa [H] using hnew)
    · exact Or.inr ⟨w,List.mem_cons_of_mem _ hw,hkey,hr⟩

theorem residual_lookup_source {records : List ResidualRecord}
    {key : Nat × Nat} {runs : Runs}
    (h : (residualMap records)[key]?=some runs) :
    ∃ v∈records, v.key=key ∧ v.runs=runs := by
  rcases lookup_foldl_source records ({} : ResidualMap) key runs h with H|H
  · simp at H
  · exact H

theorem sparse_census_sound {bounds : WidthBounds} {flags : Flags}
    {groups : Groups} {records : List ResidualRecord}
    (hc : sparseCensusCheck bounds flags groups records=true) :
    ResidualComplete bounds flags (sparseMissing records) := by
  intro c hm other side flip k z ho hk hk' hz ha
  let w : GroupCase := ⟨c,other,side,flip⟩
  let id := censusId c other side flip k
  obtain ⟨hgroups,hrecords⟩ := Bool.and_eq_true_iff.mp hc
  have hbounds := candidate_group_bounds hm
  have hid := census_id_group (v:=w) hbounds.2.2 ho ⟨hk,hk'⟩
  have hgroup := group_case_present hgroups hm ho side flip
  cases he : (residualMap records)[(c.rankTest,id)]? with
  | none => simp [sparseMissing,id,he,atomIn] at ha
  | some runs =>
    obtain ⟨v,hv,hkey,hruns⟩ := residual_lookup_source he
    have hvr : v.rank=c.rankTest := congrArg Prod.fst hkey
    have hvi : v.row=id := congrArg Prod.snd hkey
    have H := List.all_eq_true.mp hrecords v hv
    simp only [sparseRowCheck,Bool.and_eq_true] at H
    have hG : w∈groups v.rank (v.row/419) := by
      rw [hvr,hvi,hid.2.1]; exact hgroup
    have H := List.all_eq_true.mp H.2 w hG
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
      (cachedProjections bounds w ((v.row%419:Int)-419)) z=true at H
    rw [hvi,hid.2.2,cached_flag_exact] at H
    exact H

/-- Same certificate except the residual lookup is built from the
checked sparse records. The exact complement check on this lookup
is still mandatory: validating only the records present cannot
establish that all required residual atoms have been supplied. -/
def sparseCertificateChecks (c : Certificate) (groups : Groups)
    (records : List ResidualRecord) (first : RankBatches)
    (ordinary : List (List Nat)) : List Bool :=
  [validRows c.rows,
   packCheck c.p c.rows,
   firstGridCheck c.p c.grid,
   bankCheck c.bank c.grid c.jobs,
   recursiveJobsCheck c.rows c.flags c.grid c.jobs c.recursiveTrees,
   firstBatchesCheck c first,
   ordinaryBatchesCheck c ordinary,
   residualRowsCheck c.p c.rows (sparseMissing records),
   sparseCensusCheck (supportedBounds c.width) c.flags groups records,
   flagGeometryCheck,
   geometryCheck,
   widthCheck (supportedBounds c.width),
   longWidthCheck (supportedBounds c.width),
   rootRowCheck c.rows,
   (c.flags[62405]?.getD []).isEmpty,
   checkAll c.rows c.baseTrees,
   Berstein.HazelGuard35.allGuards c.guard]

def sparseCertificateCheck (c : Certificate) (groups : Groups)
    (records : List ResidualRecord) (first : RankBatches)
    (ordinary : List (List Nat)) : Bool :=
  (sparseCertificateChecks c groups records first ordinary).all id

private theorem all17_sparse (b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 b12 b13 b14 b15 b16 b17 : Bool)
    (h : [b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17].all id=true) :
    b1=true ∧ b2=true ∧ b3=true ∧ b4=true ∧ b5=true ∧ b6=true ∧ b7=true ∧ b8=true ∧ b9=true ∧ b10=true ∧ b11=true ∧ b12=true ∧ b13=true ∧ b14=true ∧ b15=true ∧ b16=true ∧ b17=true := by
  simpa only [List.all_cons,List.all_nil,id,Bool.and_eq_true,and_true] using h

theorem sparse_certificate_sound {c : Certificate} {groups : Groups}
    {records : List ResidualRecord} {first : RankBatches} {ordinary : List (List Nat)}
    (hc : sparseCertificateCheck c groups records first ordinary=true)
    {t : ℝ} (hl : (lower:ℝ)≤t) (hu : t≤(upper:ℝ)) :
    t∈Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  obtain ⟨hvalid,hpack,hgridCheck,hbankCheck,hjobCheck,hfirstCheck,hordinaryCheck,
    hresCheck,hcensusCheck,hheight,hwgeom,hwshort,hwlong,hrootRow,hrootEmpty,hbase,hguard⟩ :=
    all17_sparse (validRows c.rows) (packCheck c.p c.rows) (firstGridCheck c.p c.grid)
      (bankCheck c.bank c.grid c.jobs) (recursiveJobsCheck c.rows c.flags c.grid c.jobs c.recursiveTrees)
      (firstBatchesCheck c first) (ordinaryBatchesCheck c ordinary)
      (residualRowsCheck c.p c.rows (sparseMissing records))
      (sparseCensusCheck (supportedBounds c.width) c.flags groups records)
      flagGeometryCheck geometryCheck (widthCheck (supportedBounds c.width))
      (longWidthCheck (supportedBounds c.width)) (rootRowCheck c.rows)
      ((c.flags[62405]?.getD []).isEmpty) (checkAll c.rows c.baseTrees)
      (Berstein.HazelGuard35.allGuards c.guard) hc
  have hgrid := first_grid_check_sound hgridCheck
  obtain ⟨hbankUnique,hbankReady⟩ := bank_check_sound hbankCheck
  obtain ⟨hjobNonempty,hrecCert⟩ := recursive_jobs_check_sound hjobCheck
  have hnormal := normal_coverage_from_trees
    (first_batched_sound hfirstCheck) (ordinary_batched_sound hordinaryCheck)
  have hrec := recursive_coverage_from_trees (p:=c.p) hrecCert
  have hres := residual_rows_check_sound hresCheck
  have hcensus := sparse_census_sound hcensusCheck
  have hrootFlags : (c.flags[62405]?.getD [])=[] := by simpa using hrootEmpty
  exact branch_both_interval_of_certificates hvalid hpack hgrid
    hbankUnique hbankReady hjobNonempty hnormal hrec hcensus hres
    hheight hwgeom hwshort hwlong (supported_bounds_sound c.width)
    hrootRow hrootFlags hbase hguard hl hu

theorem sparse_checked_interval_subset {c : Certificate} {groups : Groups}
    {records : List ResidualRecord} {first : RankBatches} {ordinary : List (List Nat)}
    (hc : sparseCertificateCheck c groups records first ordinary=true) :
    Set.Icc (lower:ℝ) (upper:ℝ) ⊆
      Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro t ht
  exact sparse_certificate_sound hc ht.1 ht.2

#print axioms residual_lookup_source
#print axioms sparse_census_sound
#print axioms sparse_checked_interval_subset
end Berstein.HazelSparseCensus19
