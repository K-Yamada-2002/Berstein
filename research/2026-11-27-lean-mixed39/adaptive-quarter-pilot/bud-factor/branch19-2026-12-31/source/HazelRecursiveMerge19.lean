import HazelVersionedWitness19
import HazelLongTerminal19

/-! Independently checked recursive protection DAGs can be combined without
replaying their geometry. The underlying rows, flags and rank grid must
be identical. On a shared key the old tree is retained, not silently replaced.
All merged bank entries still need the final joint-duty bank check. -/
namespace Berstein.HazelRecursiveMerge19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelProtectOne19 Berstein.HazelDuties35
open Berstein.HazelProtectRecursive19 Berstein.HazelFiniteChecks19
open Berstein.HazelReceiptTransport19
open Berstein.HazelBranchCertified19 Berstein.HazelCertificateBinding19
set_option maxRecDepth 50000
set_option maxHeartbeats 4000000

def AcceptExtends (old new : JobKey → Bool) : Prop :=
  ∀ key, old key=true → new key=true

theorem check_child_mono {old new : JobKey → Bool} (he : AcceptExtends old new)
    {grid : RankGrid} {flags : Flags} {row : RowData} {rank : Nat}
    {ps : List Duty} {d : TraceDonor} {k : Int}
    (hc : checkChild grid old flags row rank ps d k=true) :
    checkChild grid new flags row rank ps d k=true := by
  unfold checkChild at *
  cases ha : advanceSafe d k ps with
  | none => simp [ha] at hc
  | some next =>
    simp only [ha, Bool.and_eq_true] at hc ⊢
    refine ⟨hc.1, List.all_eq_true.mpr ?_⟩
    intro z hz
    have H := List.all_eq_true.mp hc.2 z hz
    obtain ⟨hr, hn⟩ := Bool.and_eq_true_iff.mp H
    refine Bool.and_eq_true_iff.mpr ⟨hr,?_⟩
    simp only [Bool.or_eq_true] at hn ⊢
    rcases hn with h | h
    · exact Or.inl h
    · obtain ⟨hlt,hacc⟩ := Bool.and_eq_true_iff.mp h
      exact Or.inr (Bool.and_eq_true_iff.mpr ⟨hlt,he _ hacc⟩)

theorem recursive_donor_mono {old new : JobKey → Bool} (he : AcceptExtends old new)
    {limit : Nat} {grid : RankGrid} {flags : Flags} {row : RowData} {rank : Nat}
    {ps : List Duty} {box : Box} {don : Donated TraceDonor}
    (hc : checkLongRecursive limit grid old flags row rank ps box don=true) :
    checkLongRecursive limit grid new flags row rank ps box don=true := by
  unfold checkLongRecursive checkRecursive at *
  simp only [Bool.and_eq_true] at hc ⊢
  exact ⟨⟨hc.1.1, List.all_eq_true.mpr (fun _ hj =>
    check_child_mono he (List.all_eq_true.mp hc.1.2 _ hj))⟩,hc.2⟩

theorem recursive_job_extend {rows : Rows} {flags : Flags} {grid : RankGrid}
    {old new : List JobKey} {ts us : JobTreeLookup} {key : JobKey}
    (he : AcceptExtends (acceptedJobs old) (acceptedJobs new))
    (ht : us key=ts key)
    (hc : recursiveJobCheck rows flags grid old ts key=true) :
    recursiveJobCheck rows flags grid new us key=true := by
  unfold recursiveJobCheck at *
  dsimp only at *
  rw [ht]
  simp only [Bool.and_eq_true] at hc ⊢
  refine ⟨hc.1,?_⟩
  by_cases hn : (prune (canonicalRow rows key.1) key.2.2.1 (decodeDuties key.2.2.2)).isEmpty=true
  · simp [hn]
  · simp only [hn] at hc ⊢
    cases htree : ts key with
    | none => simp [htree] at hc
    | some tree =>
      simp only [htree] at hc ⊢
      exact check_mono (fun _ _ h => recursive_donor_mono he h) hc.2

def mergeTrees (oldJobs : List JobKey) (oldTrees newTrees : JobTreeLookup) :
    JobTreeLookup := fun key => if acceptedJobs oldJobs key then oldTrees key else newTrees key

theorem old_accept_append (a b : List JobKey) :
    AcceptExtends (acceptedJobs a) (acceptedJobs (a++b)) := by
  intro k hk
  simp only [acceptedJobs,List.contains_iff_mem] at hk ⊢
  exact List.mem_append_left _ hk

theorem new_accept_append (a b : List JobKey) :
    AcceptExtends (acceptedJobs b) (acceptedJobs (a++b)) := by
  intro k hk
  simp only [acceptedJobs,List.contains_iff_mem] at hk ⊢
  exact List.mem_append_right _ hk

theorem recursive_jobs_merge {rows : Rows} {flags : Flags} {grid : RankGrid}
    {a b : List JobKey} {ta tb : JobTreeLookup}
    (ha : recursiveJobsCheck rows flags grid a ta=true)
    (hb : recursiveJobsCheck rows flags grid b tb=true) :
    recursiveJobsCheck rows flags grid (a++b) (mergeTrees a ta tb)=true := by
  apply List.all_eq_true.mpr
  intro k hk
  by_cases hm : k∈a
  · have hc := List.all_eq_true.mp ha k hm
    apply recursive_job_extend (old_accept_append a b) _ hc
    simp [mergeTrees,acceptedJobs,hm]
  · have hmb := (List.mem_append.mp hk).resolve_left hm
    have hc := List.all_eq_true.mp hb k hmb
    apply recursive_job_extend (new_accept_append a b) _ hc
    simp [mergeTrees,acceptedJobs,hm]

abbrev RecursiveBatch := List JobKey × JobTreeLookup

def mergeBatches : List RecursiveBatch → RecursiveBatch
  | [] => ([], fun _ => none)
  | b::bs =>
    let rest := mergeBatches bs
    (b.1++rest.1, mergeTrees b.1 b.2 rest.2)

def recursiveBatchesCheck (rows : Rows) (flags : Flags) (grid : RankGrid)
    (bs : List RecursiveBatch) : Bool :=
  bs.all (fun b => recursiveJobsCheck rows flags grid b.1 b.2)

theorem recursive_batches_merge {rows : Rows} {flags : Flags} {grid : RankGrid}
    {bs : List RecursiveBatch} (hc : recursiveBatchesCheck rows flags grid bs=true) :
    recursiveJobsCheck rows flags grid (mergeBatches bs).1 (mergeBatches bs).2=true := by
  induction bs with
  | nil => rfl
  | cons b bs ih =>
    have H : recursiveJobsCheck rows flags grid b.1 b.2=true ∧
        recursiveBatchesCheck rows flags grid bs=true := by
      simpa [recursiveBatchesCheck] using hc
    exact recursive_jobs_merge H.1 (ih H.2)

theorem merged_job_list_eq (bs : List RecursiveBatch) :
    (mergeBatches bs).1=bs.flatMap Prod.fst := by
  induction bs with
  | nil => rfl
  | cons b bs ih => simp [mergeBatches,ih]

open Berstein.HazelResidualCensusSound19 Berstein.HazelBranchCertificate19
open Berstein.HazelPartitionedCertificate19 Berstein.HazelSparseCensus19
open Berstein.HazelGroupedCensus19 Berstein.HazelChosenWidth19
open Berstein.HazelResidualArrayBridge19
open Berstein.HazelActualHeightTest19 (flagGeometryCheck)
open Berstein.HazelRankPilot (geometryCheck)
open Berstein.HazelBankMonotone19 Berstein.HazelStreamingWitness19
open Berstein.HazelPreparedCensus19 Berstein.HazelPreparedAssembly19
open Berstein.HazelVersionedWitness19

/-- Every batch of recursive jobs is independently closed; all share the
same flags/grid/rows. The merged bank still requires jointly accepted
roots of the merged job list. Normal witnesses may use an earlier bank. -/
theorem streamed_versioned_batched_interval_subset {c : Certificate}
    {groups : PreparedGroups} {banks : BankVersions} {recursive : List RecursiveBatch}
    {records : List ResidualRecord} {first : VersionedRankedWitnesses}
    {ordinary : VersionedWitnessBatches}
    (hvalid : validRows c.rows=true)
    (hpack : packCheck c.p c.rows=true)
    (hgrid : firstGridCheck c.p c.grid=true)
    (hbank : bankCheck c.bank c.grid (mergeBatches recursive).1=true)
    (hjobs : recursiveBatchesCheck c.rows c.flags c.grid recursive=true)
    (hversions : banksCheck banks c.bank=true)
    (hfirst : versionedFirstCheck c banks first=true)
    (hordinary : versionedOrdinaryCheck c banks ordinary=true)
    (hrecord : ∀ v∈records, v.row<rowCount)
    (hres : ∀ r, 5≤r → r≤19 →
       residualRankArrayCheck c.rows (packMasks c.p r) (residualArray r records)=true)
    (hcensus : preparedCensusCheck (supportedBounds c.width) c.flags groups records=true)
    (hheight : flagGeometryCheck=true)
    (hwgeom : geometryCheck=true)
    (hwshort : widthCheck (supportedBounds c.width)=true)
    (hwlong : longWidthCheck (supportedBounds c.width)=true)
    (hroot : rootRowCheck c.rows=true)
    (hrootEmpty : (c.flags[62405]?.getD []).isEmpty=true)
    (hbase : checkAll c.rows c.baseTrees=true)
    (hguard : Berstein.HazelGuard35.allGuards c.guard=true) :
    Set.Icc (lower:ℝ) (upper:ℝ) ⊆
      Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  let merged := {c with jobs := (mergeBatches recursive).1,
                        recursiveTrees := (mergeBatches recursive).2}
  exact streamed_versioned_prepared_interval_subset (c:=merged)
    hvalid hpack hgrid hbank (recursive_batches_merge hjobs) hversions
    hfirst hordinary hrecord hres hcensus hheight hwgeom hwshort hwlong
    hroot hrootEmpty hbase hguard

#print axioms recursive_jobs_merge
#print axioms recursive_batches_merge
#print axioms streamed_versioned_batched_interval_subset
end Berstein.HazelRecursiveMerge19
