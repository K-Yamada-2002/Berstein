import HazelPreparedCensus19
import HazelStreamingWitness19

/-! Receipt assembly without retaining every geometrical trace in memory.
Each local batch checks its own trees against the same exact chart, rank
pack, flags and bank. Only the row identifiers are used for the partition
check; neither arbitrary summaries nor unverified identifiers suffice. -/
namespace Berstein.HazelPreparedAssembly19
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

set_option maxRecDepth 50000
set_option maxHeartbeats 4000000

open Berstein.HazelStreamingWitness19 Berstein.HazelPreparedCensus19

/-- All finite normal witnesses and exact residual complements use
the same certificate, with the prepared (rather than reference)
flag test. No equality of external summaries is assumed. -/
theorem streamed_prepared_interval_subset {c : Certificate} {groups : PreparedGroups}
    {records : List ResidualRecord} {first : RankedWitnesses} {ordinary : WitnessBatches}
    (hvalid : validRows c.rows=true)
    (hpack : packCheck c.p c.rows=true)
    (hgrid : firstGridCheck c.p c.grid=true)
    (hbank : bankCheck c.bank c.grid c.jobs=true)
    (hjobs : recursiveJobsCheck c.rows c.flags c.grid c.jobs c.recursiveTrees=true)
    (hfirst : firstWitnessesCheck c first=true)
    (hordinary : ordinaryWitnessesCheck c ordinary=true)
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
  obtain ⟨hbankUnique,hbankReady⟩ := bank_check_sound hbank
  obtain ⟨hjobNonempty,hrecCert⟩ := recursive_jobs_check_sound hjobs
  have hn := normal_coverage_from_trees
    (first_witnesses_sound hfirst) (ordinary_witnesses_sound hordinary)
  have hrec := recursive_coverage_from_trees (p:=c.p) hrecCert
  have hrs := residual_rows_of_rank_arrays hrecord hres
  have hcs := prepared_census_sound hcensus
  have hrootFlags : (c.flags[62405]?.getD [])=[] := by simpa using hrootEmpty
  intro t ht
  exact branch_both_interval_of_certificates hvalid hpack hg
    hbankUnique hbankReady hjobNonempty hn hrec hcs hrs hheight hwgeom hwshort hwlong
    (supported_bounds_sound c.width) hroot hrootFlags hbase hguard ht.1 ht.2

#print axioms streamed_prepared_interval_subset
end Berstein.HazelPreparedAssembly19
