import HazelAutoDischargeAssembly19
import HazelBankBindingFast19

namespace Berstein.HazelBankBoundAssembly19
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

open Berstein.HazelAutoDischargeAssembly19 Berstein.HazelBankBindingFast19

theorem streamed_auto_bound_interval_subset {c : Certificate}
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
  exact streamed_auto_versioned_interval_subset hvalid hpack hgrid
    (bank_root_check_sound hkeyrank hbank) hjobs hversions hfirst hordinary
    hrecord hres hcensus hheight hwgeom hwshort hwlong hroot hrootEmpty hbase hguard

#print axioms streamed_auto_bound_interval_subset
end Berstein.HazelBankBoundAssembly19
