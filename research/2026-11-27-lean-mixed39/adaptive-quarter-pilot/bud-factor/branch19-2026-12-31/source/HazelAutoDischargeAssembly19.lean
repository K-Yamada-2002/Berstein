import HazelRecursiveMerge19

/-! The native recursive checker discharges an already rank-impossible
duty on demand, rather than enumerating every such job in a gigantic list.
This assembly makes that exact decision part of the mathematical accepted
predicate. It is not an unchecked success oracle: all nontrivial jobs
still require a whole-atom tree in one of the independently checked batches.
-/
namespace Berstein.HazelAutoDischargeAssembly19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19
open Berstein.HazelBranchCertified19 Berstein.HazelFiniteChecks19 Berstein.HazelCertificateBinding19
open Berstein.HazelLocalSelector19 Berstein.HazelReceiptTransport19
open Berstein.HazelResidualCensusSound19 Berstein.HazelBranchCertificate19
open Berstein.HazelPartitionedCertificate19 Berstein.HazelSparseCensus19
open Berstein.HazelGroupedCensus19 Berstein.HazelChosenWidth19
open Berstein.HazelResidualArrayBridge19
open Berstein.HazelActualHeightTest19 (flagGeometryCheck)
open Berstein.HazelRankPilot (geometryCheck)
open Berstein.HazelBankMonotone19 Berstein.HazelStreamingWitness19
open Berstein.HazelPreparedCensus19 Berstein.HazelPreparedAssembly19
open Berstein.HazelVersionedWitness19 Berstein.HazelRecursiveMerge19
set_option maxRecDepth 50000
set_option maxHeartbeats 4000000

def directJob (rows : Rows) (grid : RankGrid) (key : JobKey) : Bool :=
  let (id,z,r,ps) := key
  decide (id<rowCount ∧ z<208 ∧ r=grid id z ∧ 0<r) &&
    (prune (canonicalRow rows id) r (decodeDuties ps)).isEmpty

def autoAccepted (rows : Rows) (grid : RankGrid) (jobs : List JobKey) (key : JobKey) : Bool :=
  acceptedJobs jobs key || directJob rows grid key

theorem direct_job_nonempty {rows : Rows} {grid : RankGrid} {id z r : Nat}
    {ps : List Duty} (h : directJob rows grid (jobKey id z r ps)=true) :
    ∀ d∈ps, d.word≠[] := by
  simp only [directJob,jobKey,decode_job_duties,Bool.and_eq_true,
    decide_eq_true_eq,List.isEmpty_iff] at h
  intro d hd he
  have hm : d∈prune (canonicalRow rows id) r ps := by
    apply List.mem_filter.mpr
    refine ⟨hd,?_⟩
    simp [he, Nat.not_le_of_lt h.1.2.2.2]
  rw [h.2] at hm
  simp at hm

theorem direct_job_pruned {rows : Rows} {grid : RankGrid} {id z r : Nat}
    {ps : List Duty} (h : directJob rows grid (jobKey id z r ps)=true) :
    prune (canonicalRow rows id) r ps=[] := by
  simpa only [directJob,jobKey,decode_job_duties,Bool.and_eq_true,
    decide_eq_true_eq,List.isEmpty_iff] using (Bool.and_eq_true_iff.mp h).2

def recursiveAutoEntryCheck (rows : Rows) (flags : Flags) (grid : RankGrid)
    (jobs : List JobKey) (trees : JobTreeLookup) (key : JobKey) : Bool :=
  let id := key.1
  let z := key.2.1
  let rank := key.2.2.1
  let ps := decodeDuties key.2.2.2
  let row := canonicalRow rows id
  let remaining := prune row rank ps
  decide (id<rowCount ∧ z<208 ∧ 0<rank ∧ rank≤19) &&
  ps.all (fun d => !d.word.isEmpty) &&
  (if remaining.isEmpty then true else
    match trees key with
    | none => false
    | some tree => check
        (checkLongRecursive 16 grid (autoAccepted rows grid jobs) flags row rank remaining)
        (canonicalBox row id) [((z:Rat)/208,((z+1:Nat):Rat)/208)] tree)

def recursiveAutoBatchCheck (rows : Rows) (flags : Flags) (grid : RankGrid)
    (b : RecursiveBatch) : Bool :=
  b.1.all (recursiveAutoEntryCheck rows flags grid b.1 b.2)

def recursiveAutoBatchesCheck (rows : Rows) (flags : Flags) (grid : RankGrid)
    (bs : List RecursiveBatch) : Bool :=
  bs.all (recursiveAutoBatchCheck rows flags grid)

theorem auto_accept_mono {rows : Rows} {grid : RankGrid} {a b : List JobKey}
    (hsub : ∀ k∈a, k∈b) : AcceptExtends (autoAccepted rows grid a) (autoAccepted rows grid b) := by
  intro k hk
  simp only [autoAccepted,Bool.or_eq_true,acceptedJobs,List.contains_iff_mem] at hk ⊢
  exact hk.imp (hsub k) id

theorem auto_bank_ready {rows : Rows} {grid : RankGrid} {bank : Bank} {jobs : List JobKey}
    (h : BankReady bank grid (acceptedJobs jobs)) : BankReady bank grid (autoAccepted rows grid jobs) := by
  intro id z ps hp
  obtain ⟨hword,hmem⟩ := h id z ps hp
  exact ⟨hword,by simp [autoAccepted,hmem]⟩

theorem auto_batch_local_nonempty {rows : Rows} {flags : Flags} {grid : RankGrid}
    {b : RecursiveBatch} (hc : recursiveAutoBatchCheck rows flags grid b=true)
    {id z rank : Nat} {ps : List Duty} (hm : jobKey id z rank ps∈b.1) :
    ∀ d∈ps, d.word≠[] := by
  have H := List.all_eq_true.mp hc _ hm
  simp only [recursiveAutoEntryCheck,jobKey,decode_job_duties,Bool.and_eq_true] at H
  intro d hd he
  have hword := List.all_eq_true.mp H.1.2 d hd
  simp [he] at hword

theorem auto_batch_local_tree {rows : Rows} {flags : Flags} {grid : RankGrid}
    {b : RecursiveBatch} (hc : recursiveAutoBatchCheck rows flags grid b=true)
    {id z rank : Nat} {ps : List Duty} (hm : jobKey id z rank ps∈b.1)
    (hpr : prune (canonicalRow rows id) rank ps≠[]) :
    ∃ tree : CoverTree TraceDonor,
      check (checkLongRecursive 16 grid (autoAccepted rows grid b.1) flags
         (canonicalRow rows id) rank (prune (canonicalRow rows id) rank ps))
        (canonicalBox (canonicalRow rows id) id)
        [((z:Rat)/208,((z+1:Nat):Rat)/208)] tree=true := by
  have H := List.all_eq_true.mp hc _ hm
  simp only [recursiveAutoEntryCheck,jobKey,decode_job_duties,Bool.and_eq_true] at H
  have hne : (prune (canonicalRow rows id) rank ps).isEmpty=false := by
    cases he : prune (canonicalRow rows id) rank ps
    · exact False.elim (hpr he)
    · rfl
  have H' := H.2
  simp only [hne,Bool.false_eq_true,if_false] at H'
  cases ht : b.2 (id,z,rank,ps.map fun p => (p.side,p.word)) with
  | none => simp [ht] at H'
  | some tree => exact ⟨tree,by simpa [ht] using H'⟩

theorem recursive_auto_batches_sound {rows : Rows} {flags : Flags} {grid : RankGrid}
    {bs : List RecursiveBatch} (hc : recursiveAutoBatchesCheck rows flags grid bs=true) :
    JobNonempty (autoAccepted rows grid (bs.flatMap Prod.fst)) ∧
    RecursiveCertificates rows flags grid (autoAccepted rows grid (bs.flatMap Prod.fst)) := by
  constructor
  · intro id z rank ps h
    simp only [autoAccepted,Bool.or_eq_true,acceptedJobs,List.contains_iff_mem] at h
    rcases h with hm | hd
    · obtain ⟨b,hb,hmem⟩ := List.mem_flatMap.mp hm
      exact auto_batch_local_nonempty (List.all_eq_true.mp hc b hb) hmem
    · exact direct_job_nonempty hd
  · intro id z rank ps _ _ _ _ h hpr
    simp only [autoAccepted,Bool.or_eq_true,acceptedJobs,List.contains_iff_mem] at h
    rcases h with hm | hd
    · obtain ⟨b,hb,hmem⟩ := List.mem_flatMap.mp hm
      obtain ⟨tree,ht⟩ := auto_batch_local_tree (List.all_eq_true.mp hc b hb) hmem hpr
      refine ⟨tree,check_mono (fun _ _ h => recursive_donor_mono ?_ h) ht⟩
      exact auto_accept_mono (fun k hk => List.mem_flatMap.mpr ⟨b,hb,hk⟩)
    · exact False.elim (hpr (direct_job_pruned hd))

/-- Full interval implication with actual on-demand rank-discharge semantics
and versioned normal receipts. The bank still requires every joint duty
list to be a member of a checked finite job batch. -/
theorem streamed_auto_versioned_interval_subset {c : Certificate}
    {groups : PreparedGroups} {banks : BankVersions} {recursive : List RecursiveBatch}
    {records : List ResidualRecord} {first : VersionedRankedWitnesses}
    {ordinary : VersionedWitnessBatches}
    (hvalid : validRows c.rows=true)
    (hpack : packCheck c.p c.rows=true)
    (hgrid : firstGridCheck c.p c.grid=true)
    (hbank : bankCheck c.bank c.grid (recursive.flatMap Prod.fst)=true)
    (hjobs : recursiveAutoBatchesCheck c.rows c.flags c.grid recursive=true)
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
  have hg := first_grid_check_sound hgrid
  obtain ⟨hu,hb⟩ := bank_check_sound hbank
  obtain ⟨hne,hrec⟩ := recursive_auto_batches_sound hjobs
  have hn := normal_coverage_from_trees
    (first_witnesses_sound (versioned_first_transport hversions hfirst))
    (ordinary_witnesses_sound (versioned_ordinary_transport hversions hordinary))
  have hr := recursive_coverage_from_trees (p:=c.p) hrec
  have hrs := residual_rows_of_rank_arrays hrecord hres
  have hcs := prepared_census_sound hcensus
  have hrootFlags : (c.flags[62405]?.getD [])=[] := by simpa using hrootEmpty
  intro t ht
  exact branch_both_interval_of_certificates hvalid hpack hg hu (auto_bank_ready hb)
    hne hn hr hcs hrs hheight hwgeom hwshort hwlong
    (supported_bounds_sound c.width) hroot hrootFlags hbase hguard ht.1 ht.2

#print axioms direct_job_nonempty
#print axioms recursive_auto_batches_sound
#print axioms streamed_auto_versioned_interval_subset
end Berstein.HazelAutoDischargeAssembly19
