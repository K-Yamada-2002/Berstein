import HazelLiveAtoms19
import HazelBankBoundAssembly19

/-! Retain all already-accepted full normal tree receipts. Newly repaired
rows may instead certify exactly the reachable atom bands. All IDs and
bank versions are still bound to the same immutable certificate. -/
namespace Berstein.HazelLiveAssembly19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19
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
open Berstein.HazelAutoDischargeAssembly19 Berstein.HazelBankBindingFast19
open Berstein.HazelLiveAtoms19 Berstein.HazelLiveNeed19
set_option maxRecDepth 50000
set_option maxHeartbeats 4000000

def liveFirstWitnessCheck (c : Certificate) (r : Nat) (v : Witness) : Bool :=
  let row := canonicalRow c.rows v.1
  let runs := (packFirst c.p r)[v.1]?.getD []
  firstWitnessCheck c r v ||
    check (longHybridDonor c.flags c.bank row (packMasks c.p) r)
      (canonicalBox row v.1) (liveNeed c.flags v.1 runs) v.2

def liveOrdinaryWitnessCheck (c : Certificate) (v : Witness) : Bool :=
  let row := canonicalRow c.rows v.1
  ordinaryWitnessCheck c v ||
    check (longHybridDonor c.flags c.bank row (packMasks c.p) 19)
      (canonicalBox row v.1) (liveNeed c.flags v.1 (c.rows[v.1]?.getD [])) v.2

theorem empty_live_first_witness {c : Certificate} {r id : Nat}
    (h : liveNeed c.flags id ((packFirst c.p r)[id]?.getD [])=[]) :
    liveFirstWitnessCheck c r (id,CoverTree.leaf [])=true := by
  simp only [liveFirstWitnessCheck,h,Bool.or_eq_true]
  exact Or.inr rfl

theorem full_first_live {c : Certificate} {r : Nat} {v : Witness}
    (h : firstWitnessCheck c r v=true) : liveFirstWitnessCheck c r v=true := by
  simp [liveFirstWitnessCheck,h]

theorem full_ordinary_live {c : Certificate} {v : Witness}
    (h : ordinaryWitnessCheck c v=true) : liveOrdinaryWitnessCheck c v=true := by
  simp [liveOrdinaryWitnessCheck,h]

theorem live_first_bank_mono {c : Certificate} {old : Bank} {r : Nat} {v : Witness}
    (he : BankExtends old c.bank)
    (h : liveFirstWitnessCheck {c with bank := old} r v=true) :
    liveFirstWitnessCheck c r v=true := by
  simp only [liveFirstWitnessCheck,firstWitnessCheck,Bool.or_eq_true] at h ⊢
  exact h.imp (long_hybrid_tree_bank_mono he) (long_hybrid_tree_bank_mono he)

theorem live_ordinary_bank_mono {c : Certificate} {old : Bank} {v : Witness}
    (he : BankExtends old c.bank)
    (h : liveOrdinaryWitnessCheck {c with bank := old} v=true) :
    liveOrdinaryWitnessCheck c v=true := by
  simp only [liveOrdinaryWitnessCheck,ordinaryWitnessCheck,Bool.or_eq_true] at h ⊢
  exact h.imp (long_hybrid_tree_bank_mono he) (long_hybrid_tree_bank_mono he)

def liveFirstBatchCheck (c : Certificate) (banks : BankVersions) (r : Nat)
    (b : VersionedBatch) : Bool :=
  match banks[b.1]? with
  | none => false
  | some old => b.2.all (liveFirstWitnessCheck {c with bank := old} r)

def liveOrdinaryBatchCheck (c : Certificate) (banks : BankVersions)
    (b : VersionedBatch) : Bool :=
  match banks[b.1]? with
  | none => false
  | some old => b.2.all (liveOrdinaryWitnessCheck {c with bank := old})

def versionedLiveFirstCheck (c : Certificate) (banks : BankVersions)
    (bs : VersionedRankedWitnesses) : Bool :=
  (List.range 20).all fun r =>
    if r=0 then true else rankIdPartitionCheck c.p r (ids (forget (bs r))) &&
      (bs r).all (liveFirstBatchCheck c banks r)

def versionedLiveOrdinaryCheck (c : Certificate) (banks : BankVersions)
    (bs : VersionedWitnessBatches) : Bool :=
  ordinaryIdPartitionCheck c.rows (ids (forget bs)) &&
    bs.all (liveOrdinaryBatchCheck c banks)

theorem live_first_batch_transport {c : Certificate} {banks : BankVersions}
    {r : Nat} {b : VersionedBatch} (hb : banksCheck banks c.bank=true)
    (hc : liveFirstBatchCheck c banks r b=true) :
    b.2.all (liveFirstWitnessCheck c r)=true := by
  generalize he : banks[b.1]?=chosen at hc
  cases chosen with
  | none => simp [liveFirstBatchCheck,he] at hc
  | some old =>
    have hsub := selected_bank_extends hb he
    simp only [liveFirstBatchCheck,he] at hc
    exact List.all_eq_true.mpr (fun v hv => live_first_bank_mono hsub (List.all_eq_true.mp hc v hv))

theorem live_ordinary_batch_transport {c : Certificate} {banks : BankVersions}
    {b : VersionedBatch} (hb : banksCheck banks c.bank=true)
    (hc : liveOrdinaryBatchCheck c banks b=true) :
    b.2.all (liveOrdinaryWitnessCheck c)=true := by
  generalize he : banks[b.1]?=chosen at hc
  cases chosen with
  | none => simp [liveOrdinaryBatchCheck,he] at hc
  | some old =>
    have hsub := selected_bank_extends hb he
    simp only [liveOrdinaryBatchCheck,he] at hc
    exact List.all_eq_true.mpr (fun v hv => live_ordinary_bank_mono hsub (List.all_eq_true.mp hc v hv))

theorem versioned_live_first_sound {c : Certificate} {banks : BankVersions}
    {bs : VersionedRankedWitnesses} (hb : banksCheck banks c.bank=true)
    (hc : versionedLiveFirstCheck c banks bs=true) :
    LiveFirstCertificates c.rows c.p c.flags c.bank := by
  intro id r z hid hr h19 hz hm ha hLive
  have H := List.all_eq_true.mp hc r (List.mem_range.mpr (by omega : r<20))
  simp only [show r≠0 by omega,if_false,Bool.and_eq_true] at H
  have hne : ((packFirst c.p r)[id]?.getD []).isEmpty=false := by
    cases he : (packFirst c.p r)[id]?.getD [] with
    | nil => simp [he,atomIn] at ha
    | cons a as => rfl
  have hneed : (canonicalNeed (packFirst c.p r) id).isEmpty=false := by
    simp [canonicalNeed,hne]
  obtain ⟨b,hb',v,hv,he⟩ := ids_witness (member_of_checked_first_partition H.1 hid hneed)
  obtain ⟨batch,hbatch,rfl⟩ := List.mem_map.mp hb'
  have hcheck := List.all_eq_true.mp
    (live_first_batch_transport hb (List.all_eq_true.mp H.2 batch hbatch)) v hv
  exact ⟨v.2,by simpa only [liveFirstWitnessCheck,firstWitnessCheck,he,Bool.or_eq_true] using hcheck⟩

theorem versioned_live_ordinary_sound {c : Certificate} {banks : BankVersions}
    {bs : VersionedWitnessBatches} (hb : banksCheck banks c.bank=true)
    (hc : versionedLiveOrdinaryCheck c banks bs=true) :
    LiveOrdinaryCertificates c.rows c.p c.flags c.bank := by
  intro id z hid hz hm hatom hLive
  obtain ⟨hp,ha⟩ := Bool.and_eq_true_iff.mp hc
  have hne : (c.rows[id]?.getD []).isEmpty=false := by
    cases he : (c.rows[id]?.getD []) with
    | nil => simp [he,atomIn] at hatom
    | cons a as => rfl
  obtain ⟨b,hb',v,hv,he⟩ := ids_witness (member_of_checked_ordinary_partition hp hid hm hne)
  obtain ⟨batch,hbatch,rfl⟩ := List.mem_map.mp hb'
  have hcheck := List.all_eq_true.mp
    (live_ordinary_batch_transport hb (List.all_eq_true.mp ha batch hbatch)) v hv
  exact ⟨v.2,by simpa only [liveOrdinaryWitnessCheck,ordinaryWitnessCheck,he,Bool.or_eq_true] using hcheck⟩

/-- Final live-atom variant of the interval implication. All old full
normal receipts satisfy the new disjunction; the new live-target
receipts cannot omit any nondeleted atom. -/
theorem streamed_live_interval_subset {c : Certificate}
    {groups : PreparedGroups} {banks : BankVersions} {recursive : List RecursiveBatch}
    {records : List ResidualRecord} {first : VersionedRankedWitnesses}
    {ordinary : VersionedWitnessBatches}
    (hvalid : validRows c.rows=true)
    (hpack : packCheck c.p c.rows=true)
    (hgrid : firstGridCheck c.p c.grid=true)
    (hbank : bankRootCheck c.bank (recursive.flatMap Prod.fst)=true)
    (hkeyrank : ∀ key∈recursive.flatMap Prod.fst,
       key.2.2.1=effective c.grid key.1 key.2.1)
    (hjobs : recursiveAutoBatchesCheck c.rows c.flags c.grid recursive=true)
    (hversions : banksCheck banks c.bank=true)
    (hfirst : versionedLiveFirstCheck c banks first=true)
    (hordinary : versionedLiveOrdinaryCheck c banks ordinary=true)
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
  obtain ⟨hu,hb⟩ := bank_check_sound (bank_root_check_sound hkeyrank hbank)
  obtain ⟨hne,hrec⟩ := recursive_auto_batches_sound hjobs
  have hn := live_normal_coverage_from_trees
    (versioned_live_first_sound hversions hfirst)
    (versioned_live_ordinary_sound hversions hordinary)
  have hr := recursive_coverage_from_trees (p:=c.p) hrec
  have hrs := residual_rows_of_rank_arrays hrecord hres
  have hcs := prepared_census_sound hcensus
  have hrootFlags : (c.flags[62405]?.getD [])=[] := by simpa using hrootEmpty
  intro t ht
  exact branch_both_interval_of_live_certificates hvalid hpack hg hu (auto_bank_ready hb)
    hne hn hr hcs hrs hheight hwgeom hwshort hwlong
    (supported_bounds_sound c.width) hroot hrootFlags hbase hguard ht.1 ht.2

#print axioms empty_live_first_witness
#print axioms full_first_live
#print axioms full_ordinary_live
#print axioms streamed_live_interval_subset
end Berstein.HazelLiveAssembly19
