import HazelBankMonotone19
import HazelPreparedAssembly19

/-! A disjoint batch of normal witnesses may have been checked before
the final protection bank was assembled.  The exact same certificate
supplies geometry, flags and ranks in every batch; only the bank varies
by a checked finite index.  Every old bank is checked for inclusion in
the final bank.  This permits mixing verified receipts across bank
versions without relaxing recursive protection or ID completeness. -/
namespace Berstein.HazelVersionedWitness19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19
open Berstein.HazelBranchCertified19 Berstein.HazelFiniteChecks19 Berstein.HazelCertificateBinding19
open Berstein.HazelResidualCensusSound19 Berstein.HazelBranchCertificate19
open Berstein.HazelPartitionedCertificate19 Berstein.HazelSparseCensus19
open Berstein.HazelGroupedCensus19 Berstein.HazelChosenWidth19
open Berstein.HazelResidualArrayBridge19
open Berstein.HazelActualHeightTest19 (flagGeometryCheck)
open Berstein.HazelRankPilot (geometryCheck)
open Berstein.HazelBankMonotone19 Berstein.HazelStreamingWitness19
open Berstein.HazelPreparedCensus19 Berstein.HazelPreparedAssembly19
set_option maxRecDepth 50000
set_option maxHeartbeats 4000000

abbrev BankVersions := List Bank
abbrev VersionedBatch := Nat × List Witness
abbrev VersionedWitnessBatches := List VersionedBatch
abbrev VersionedRankedWitnesses := Nat → VersionedWitnessBatches

def banksCheck (banks : BankVersions) (final : Bank) : Bool :=
  banks.all (fun old => bankExtendsCheck old final)

theorem selected_bank_extends {banks : BankVersions} {final old : Bank} {i : Nat}
    (hb : banksCheck banks final=true) (hi : banks[i]?=some old) :
    BankExtends old final := by
  have hm : old ∈ banks := by
    clear hb
    induction banks generalizing i with
    | nil => simp at hi
    | cons b bs ih =>
      cases i with
      | zero =>
        simp at hi
        simp [hi]
      | succ j =>
        exact List.mem_cons.mpr (Or.inr (ih (by simpa using hi)))
  exact bank_extends_check_sound (List.all_eq_true.mp hb old hm)

def forget (bs : VersionedWitnessBatches) : WitnessBatches := bs.map Prod.snd

def firstBatchCheck (c : Certificate) (banks : BankVersions) (r : Nat)
    (b : VersionedBatch) : Bool :=
  match banks[b.1]? with
  | none => false
  | some old => b.2.all (firstWitnessCheck {c with bank := old} r)

def ordinaryBatchCheck (c : Certificate) (banks : BankVersions)
    (b : VersionedBatch) : Bool :=
  match banks[b.1]? with
  | none => false
  | some old => b.2.all (ordinaryWitnessCheck {c with bank := old})

theorem first_batch_transport {c : Certificate} {banks : BankVersions}
    {r : Nat} {b : VersionedBatch} (hb : banksCheck banks c.bank=true)
    (hc : firstBatchCheck c banks r b=true) :
    b.2.all (firstWitnessCheck c r)=true := by
  generalize he : banks[b.1]? = chosen at hc
  cases chosen with
  | none => simp [firstBatchCheck,he] at hc
  | some old =>
    have hsub := selected_bank_extends hb he
    simp only [firstBatchCheck,he] at hc
    apply List.all_eq_true.mpr
    intro v hv
    have h := List.all_eq_true.mp hc v hv
    exact long_hybrid_tree_bank_mono hsub h

theorem ordinary_batch_transport {c : Certificate} {banks : BankVersions}
    {b : VersionedBatch} (hb : banksCheck banks c.bank=true)
    (hc : ordinaryBatchCheck c banks b=true) :
    b.2.all (ordinaryWitnessCheck c)=true := by
  generalize he : banks[b.1]? = chosen at hc
  cases chosen with
  | none => simp [ordinaryBatchCheck,he] at hc
  | some old =>
    have hsub := selected_bank_extends hb he
    simp only [ordinaryBatchCheck,he] at hc
    apply List.all_eq_true.mpr
    intro v hv
    have h := List.all_eq_true.mp hc v hv
    exact long_hybrid_tree_bank_mono hsub h

def versionedFirstCheck (c : Certificate) (banks : BankVersions)
    (bs : VersionedRankedWitnesses) : Bool :=
  (List.range 20).all fun r =>
    if r=0 then true else rankIdPartitionCheck c.p r (ids (forget (bs r))) &&
      (bs r).all (firstBatchCheck c banks r)

def versionedOrdinaryCheck (c : Certificate) (banks : BankVersions)
    (bs : VersionedWitnessBatches) : Bool :=
  ordinaryIdPartitionCheck c.rows (ids (forget bs)) &&
    bs.all (ordinaryBatchCheck c banks)

theorem versioned_first_transport {c : Certificate} {banks : BankVersions}
    {bs : VersionedRankedWitnesses} (hb : banksCheck banks c.bank=true)
    (hc : versionedFirstCheck c banks bs=true) :
    firstWitnessesCheck c (fun r => forget (bs r))=true := by
  apply List.all_eq_true.mpr
  intro r hr
  have H := List.all_eq_true.mp hc r hr
  by_cases hz : r=0
  · simp [hz]
  · simp only [hz,if_false] at H ⊢
    obtain ⟨hp,ha⟩ := Bool.and_eq_true_iff.mp H
    refine Bool.and_eq_true_iff.mpr ⟨hp,?_⟩
    apply List.all_eq_true.mpr
    intro ws hw
    obtain ⟨b,hmem,rfl⟩ := List.mem_map.mp hw
    exact first_batch_transport hb (List.all_eq_true.mp ha b hmem)

theorem versioned_ordinary_transport {c : Certificate} {banks : BankVersions}
    {bs : VersionedWitnessBatches} (hb : banksCheck banks c.bank=true)
    (hc : versionedOrdinaryCheck c banks bs=true) :
    ordinaryWitnessesCheck c (forget bs)=true := by
  obtain ⟨hp,ha⟩ := Bool.and_eq_true_iff.mp hc
  refine Bool.and_eq_true_iff.mpr ⟨hp,?_⟩
  apply List.all_eq_true.mpr
  intro ws hw
  obtain ⟨b,hmem,rfl⟩ := List.mem_map.mp hw
  exact ordinary_batch_transport hb (List.all_eq_true.mp ha b hmem)

/-- No extra assumption about actual paths. All old/new versioned batches
are transported into a single final certificate, whose bank and every
recursive job still must pass the ordinary mathematical checks. -/
theorem streamed_versioned_prepared_interval_subset {c : Certificate}
    {groups : PreparedGroups} {banks : BankVersions}
    {records : List ResidualRecord} {first : VersionedRankedWitnesses}
    {ordinary : VersionedWitnessBatches}
    (hvalid : validRows c.rows=true)
    (hpack : packCheck c.p c.rows=true)
    (hgrid : firstGridCheck c.p c.grid=true)
    (hbank : bankCheck c.bank c.grid c.jobs=true)
    (hjobs : recursiveJobsCheck c.rows c.flags c.grid c.jobs c.recursiveTrees=true)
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
  exact streamed_prepared_interval_subset hvalid hpack hgrid hbank hjobs
    (versioned_first_transport hversions hfirst)
    (versioned_ordinary_transport hversions hordinary) hrecord hres hcensus
    hheight hwgeom hwshort hwlong hroot hrootEmpty hbase hguard

#print axioms selected_bank_extends
#print axioms versioned_first_transport
#print axioms versioned_ordinary_transport
#print axioms streamed_versioned_prepared_interval_subset
end Berstein.HazelVersionedWitness19
