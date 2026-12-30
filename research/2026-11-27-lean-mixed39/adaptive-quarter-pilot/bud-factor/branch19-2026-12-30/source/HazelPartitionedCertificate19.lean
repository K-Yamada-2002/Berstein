import HazelGroupedCertificate19
import HazelReceiptTransport19
import HazelBranchCached19
import HazelOrdinaryRank19

/-! Exact selected-tree partitions for the complete finite certificate.
The batches are explicit row-ID lists. Checking a batch on one
certificate and the other checks on another certificate is not
sufficient. The optimized conjunction never constructs the eager
reference list containing the expensive direct residual census. -/
namespace Berstein.HazelPartitionedCertificate19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19
open Berstein.HazelBranchCertified19 Berstein.HazelFiniteChecks19 Berstein.HazelCertificateBinding19
open Berstein.HazelResidualCensusSound19
open Berstein.HazelBranchCertificate19 Berstein.HazelGroupedCensus19
open Berstein.HazelReceiptTransport19 Berstein.HazelOrdinaryRank19
open Berstein.HazelFlagOnly19 Berstein.HazelHybridFlagOnly19
open Berstein.HazelRankPilot (RankMasks)
open Berstein.HazelChosenWidth19
open Berstein.HazelRankPilot (geometryCheck)
open Berstein.HazelActualHeightTest19 (flagGeometryCheck)

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

abbrev RankBatches := Nat → List (List Nat)

/-- The older base geometry and the newer flag-only check on the
same ordinary tree suffice at rank nineteen. Flag checking remains
necessary even if the parent states themselves are unmonitored. -/
theorem ordinary_clear_tree_long {row : RowData} {box : Box}
    {tree : CoverTree TraceDonor} {need : List Band} {masks : RankMasks}
    {flags : Flags} {bank : Bank}
    (hm : monitoredRow row=false)
    (hg : check (checkDonor row) box need tree=true)
    (hf : flagOnly flags row tree=true) :
    check (longHybridDonor flags bank row masks 19) box need tree=true :=
  flag_only_receipt_long (ordinary_tree_capped hm (by decide) (by decide) hg) hf

theorem ordinary_bank_tree_long {row : RowData} {box : Box}
    {tree : CoverTree TraceDonor} {need : List Band} {masks : RankMasks}
    {flags : Flags} {bank : Bank}
    (hm : monitoredRow row=false)
    (hg : check (checkDonor row) box need tree=true)
    (hf : hybridOnly flags bank row tree=true) :
    check (longHybridDonor flags bank row masks 19) box need tree=true :=
  hybrid_only_receipt_long (ordinary_tree_capped hm (by decide) (by decide) hg) hf

def firstRowCheck (c : Certificate) (r id : Nat) : Bool :=
  let row := canonicalRow c.rows id
  let need := (packFirst c.p r)[id]?.getD []
  if monitoredRow row && !need.isEmpty then
    match c.normalTrees r id with
    | none => false
    | some tree => check (longHybridDonor c.flags c.bank row (packMasks c.p) r)
        (canonicalBox row id) (toBands need) tree
  else true

def ordinaryRowCheck (c : Certificate) (id : Nat) : Bool :=
  let row := canonicalRow c.rows id
  if !monitoredRow row && !(c.rows[id]?.getD []).isEmpty then
    match c.normalTrees 19 id with
    | none => false
    | some tree => check (longHybridDonor c.flags c.bank row (packMasks c.p) 19)
        (canonicalBox row id) (canonicalNeed c.rows id) tree
  else true

def firstBatchCheck (c : Certificate) (r : Nat) (ids : List Nat) : Bool :=
  ids.all (firstRowCheck c r)

def ordinaryBatchCheck (c : Certificate) (ids : List Nat) : Bool :=
  ids.all (ordinaryRowCheck c)

def firstBatchesCheck (c : Certificate) (batches : RankBatches) : Bool :=
  (List.range 20).all fun r =>
    if r=0 then true else
      rankIdPartitionCheck c.p r (batches r) &&
        (batches r).all (firstBatchCheck c r)

def ordinaryIds (rows : Rows) : List Nat :=
  (List.range rowCount).filter fun id =>
    !monitoredRow (canonicalRow rows id) && !(rows[id]?.getD []).isEmpty

def ordinaryIdPartitionCheck (rows : Rows) (batches : List (List Nat)) : Bool :=
  batches.flatten.mergeSort == ordinaryIds rows

def ordinaryBatchesCheck (c : Certificate) (batches : List (List Nat)) : Bool :=
  ordinaryIdPartitionCheck c.rows batches && batches.all (ordinaryBatchCheck c)

/-- A verified partition excludes missing and duplicate IDs by sorted
equality, and yields a witness batch for every required row. -/
theorem member_of_checked_first_partition {p : RankPack} {r id : Nat}
    {batches : List (List Nat)} (hp : rankIdPartitionCheck p r batches=true)
    (hid : id<rowCount) (hne : (canonicalNeed (packFirst p r) id).isEmpty=false) :
    ∃ ids ∈ batches, id∈ids := by
  have H : batches.flatten.mergeSort = firstIds p r := by
    simpa [rankIdPartitionCheck] using hp
  have hm : id∈firstIds p r := by
    exact List.mem_filter.mpr ⟨List.mem_range.mpr hid,by simp [hne]⟩
  rw [← H] at hm
  exact List.mem_flatten.mp (List.mem_mergeSort.mp hm)

theorem first_batched_sound {c : Certificate} {batches : RankBatches}
    (hc : firstBatchesCheck c batches=true) :
    NormalFirstCertificates c.rows c.p c.flags c.bank := by
  intro id r z hid hr h19 hz hmon hatom
  have H := List.all_eq_true.mp hc r (List.mem_range.mpr (by omega : r<20))
  simp only [show r≠0 by omega,if_false,Bool.and_eq_true] at H
  have hne : ((packFirst c.p r)[id]?.getD []).isEmpty=false := by
    cases he : (packFirst c.p r)[id]?.getD [] with
    | nil => simp [he,atomIn] at hatom
    | cons a as => rfl
  have hneed : (canonicalNeed (packFirst c.p r) id).isEmpty=false := by
    simp [canonicalNeed,hne]
  obtain ⟨ids,hids,hi⟩ := member_of_checked_first_partition H.1 hid hneed
  have H' : firstRowCheck c r id=true :=
    List.all_eq_true.mp (List.all_eq_true.mp H.2 ids hids) id hi
  simp only [firstRowCheck,hmon,hne,Bool.not_false,Bool.and_self,if_true] at H'
  cases ht : c.normalTrees r id with
  | none => simp [ht] at H'
  | some tree => exact ⟨tree,by simpa [ht] using H'⟩

theorem member_of_checked_ordinary_partition {rows : Rows} {id : Nat}
    {batches : List (List Nat)} (hp : ordinaryIdPartitionCheck rows batches=true)
    (hid : id<rowCount) (hm : monitoredRow (canonicalRow rows id)=false)
    (hne : (rows[id]?.getD []).isEmpty=false) :
    ∃ ids∈batches, id∈ids := by
  have H : batches.flatten.mergeSort = ordinaryIds rows := by
    simpa [ordinaryIdPartitionCheck] using hp
  have h : id∈ordinaryIds rows := by
    exact List.mem_filter.mpr ⟨List.mem_range.mpr hid,by simp [hm,hne]⟩
  rw [← H] at h
  exact List.mem_flatten.mp (List.mem_mergeSort.mp h)

theorem ordinary_batched_sound {c : Certificate} {batches : List (List Nat)}
    (hc : ordinaryBatchesCheck c batches=true) :
    NormalOrdinaryCertificates c.rows c.p c.flags c.bank := by
  intro id z hid hz hmon hatom
  obtain ⟨hp,ha⟩ := Bool.and_eq_true_iff.mp hc
  have hne : (c.rows[id]?.getD []).isEmpty=false := by
    cases he : c.rows[id]?.getD [] with
    | nil => simp [he,atomIn] at hatom
    | cons a as => rfl
  obtain ⟨ids,hids,hi⟩ := member_of_checked_ordinary_partition hp hid hmon hne
  have H : ordinaryRowCheck c id=true :=
    List.all_eq_true.mp (List.all_eq_true.mp ha ids hids) id hi
  simp only [ordinaryRowCheck,hmon,hne,Bool.not_false,Bool.and_self,if_true] at H
  cases ht : c.normalTrees 19 id with
  | none => simp [ht] at H
  | some tree => exact ⟨tree,by simpa [ht] using H⟩

/-- The explicit list contains no call to the reference direct census.
It does not compute the old list only to take or drop a prefix. -/
def partitionedChecks (c : Certificate) (groups : Groups)
    (first : RankBatches) (ordinary : List (List Nat)) : List Bool :=
  [validRows c.rows,
   packCheck c.p c.rows,
   firstGridCheck c.p c.grid,
   bankCheck c.bank c.grid c.jobs,
   recursiveJobsCheck c.rows c.flags c.grid c.jobs c.recursiveTrees,
   firstBatchesCheck c first,
   ordinaryBatchesCheck c ordinary,
   residualRowsCheck c.p c.rows c.missing,
   groupCoverageCheck groups &&
      groupedCachedResidualCheck (supportedBounds c.width) c.flags c.missing groups,
   flagGeometryCheck,
   geometryCheck,
   widthCheck (supportedBounds c.width),
   longWidthCheck (supportedBounds c.width),
   rootRowCheck c.rows,
   (c.flags[62405]?.getD []).isEmpty,
   checkAll c.rows c.baseTrees,
   Berstein.HazelGuard35.allGuards c.guard]

def partitionedCheck (c : Certificate) (groups : Groups)
    (first : RankBatches) (ordinary : List (List Nat)) : Bool :=
  (partitionedChecks c groups first ordinary).all id

private theorem all17_parts (b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 b12 b13 b14 b15 b16 b17 : Bool)
    (h : [b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17].all id=true) :
    b1=true ∧ b2=true ∧ b3=true ∧ b4=true ∧ b5=true ∧ b6=true ∧ b7=true ∧ b8=true ∧ b9=true ∧ b10=true ∧ b11=true ∧ b12=true ∧ b13=true ∧ b14=true ∧ b15=true ∧ b16=true ∧ b17=true := by
  simpa only [List.all_cons,List.all_nil,id,Bool.and_eq_true,and_true] using h

theorem partitioned_certificate_sound {c : Certificate} {groups : Groups}
    {first : RankBatches} {ordinary : List (List Nat)}
    (h : partitionedCheck c groups first ordinary=true)
    {t : ℝ} (hl : (lower:ℝ)≤t) (hu : t≤(upper:ℝ)) :
    t∈Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  obtain ⟨hvalid,hpack,hgridCheck,hbankCheck,hjobCheck,hfirstCheck,hordinaryCheck,
    hresCheck,hgrouped,hheight,hwgeom,hwshort,hwlong,hrootRow,hrootEmpty,hbase,hguard⟩ :=
    all17_parts (validRows c.rows) (packCheck c.p c.rows) (firstGridCheck c.p c.grid)
      (bankCheck c.bank c.grid c.jobs) (recursiveJobsCheck c.rows c.flags c.grid c.jobs c.recursiveTrees)
      (firstBatchesCheck c first) (ordinaryBatchesCheck c ordinary)
      (residualRowsCheck c.p c.rows c.missing)
      (groupCoverageCheck groups && groupedCachedResidualCheck
        (supportedBounds c.width) c.flags c.missing groups)
      flagGeometryCheck geometryCheck (widthCheck (supportedBounds c.width))
      (longWidthCheck (supportedBounds c.width)) (rootRowCheck c.rows)
      ((c.flags[62405]?.getD []).isEmpty) (checkAll c.rows c.baseTrees)
      (Berstein.HazelGuard35.allGuards c.guard) h
  have hgrid := first_grid_check_sound hgridCheck
  obtain ⟨hbankUnique,hbankReady⟩ := bank_check_sound hbankCheck
  obtain ⟨hjobNonempty,hrecCert⟩ := recursive_jobs_check_sound hjobCheck
  have hnormal := normal_coverage_from_trees
    (first_batched_sound hfirstCheck) (ordinary_batched_sound hordinaryCheck)
  have hrec := recursive_coverage_from_trees (p:=c.p) hrecCert
  have hres := residual_rows_check_sound hresCheck
  obtain ⟨hgroups,hcached⟩ := Bool.and_eq_true_iff.mp hgrouped
  rw [grouped_cached_check_exact] at hcached
  have hcensus := grouped_residual_sound hgroups hcached
  have hrootFlags : (c.flags[62405]?.getD [])=[] := by simpa using hrootEmpty
  exact branch_both_interval_of_certificates hvalid hpack hgrid
    hbankUnique hbankReady hjobNonempty hnormal hrec hcensus hres
    hheight hwgeom hwshort hwlong (supported_bounds_sound c.width)
    hrootRow hrootFlags hbase hguard hl hu

theorem partitioned_interval_subset {c : Certificate} {groups : Groups}
    {first : RankBatches} {ordinary : List (List Nat)}
    (h : partitionedCheck c groups first ordinary=true) :
    Set.Icc (lower:ℝ) (upper:ℝ) ⊆
      Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro t ht
  exact partitioned_certificate_sound h ht.1 ht.2

#print axioms ordinary_clear_tree_long
#print axioms ordinary_bank_tree_long
#print axioms first_batched_sound
#print axioms ordinary_batched_sound
#print axioms partitioned_certificate_sound
#print axioms partitioned_interval_subset

end Berstein.HazelPartitionedCertificate19
