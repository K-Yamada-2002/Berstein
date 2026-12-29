import HazelFiniteChecks19

/-! Single pure certificate checker for the nineteen-rank local policy.
The theorem is an implication, not a claim that the extant numerical
data already passes this full checker. The wrapper intentionally uses
bounded index functions and a finite accepted-job list. The direct
census is an executable specification of the grouped implementation. -/
namespace Berstein.HazelBranchCertificate19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19
open Berstein.HazelLocalSchedule19 Berstein.HazelLocalSelector19
open Berstein.HazelFlagCensus19 Berstein.HazelResidualCensusSound19
open Berstein.HazelChosenWidth19 Berstein.HazelChosenCutJoin19
open Berstein.HazelBranchCertified19 Berstein.HazelCertificateBinding19
open Berstein.HazelFiniteChecks19
open Berstein.HazelActualHeightTest19 (flagGeometryCheck)
open Berstein.HazelRankPilot (geometryCheck)

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

structure Certificate where
  rows : Rows
  p : RankPack
  flags : Flags
  bank : Bank
  grid : RankGrid
  normalTrees : TreeLookup
  jobs : List JobKey
  recursiveTrees : JobTreeLookup
  width : WidthBounds
  missing : Nat → Nat → Runs
  baseTrees : Array (CoverTree TraceDonor)
  guard : Berstein.HazelGuard35.Manifest

/-- All premises are derived from the same pure input object. In
particular acceptedJobs is defined by its finite list, and width
lookup is zero outside the supported suffix length by construction. -/
def Certificate.checks (c : Certificate) : List Bool :=
  [validRows c.rows,
   packCheck c.p c.rows,
   firstGridCheck c.p c.grid,
   bankCheck c.bank c.grid c.jobs,
   recursiveJobsCheck c.rows c.flags c.grid c.jobs c.recursiveTrees,
   normalFirstCheck c.rows c.p c.flags c.bank c.normalTrees,
   normalOrdinaryCheck c.rows c.p c.flags c.bank c.normalTrees,
   residualRowsCheck c.p c.rows c.missing,
   residualCensusCheck (supportedBounds c.width) c.flags c.missing,
   flagGeometryCheck,
   geometryCheck,
   widthCheck (supportedBounds c.width),
   longWidthCheck (supportedBounds c.width),
   rootRowCheck c.rows,
   (c.flags[62405]?.getD []).isEmpty,
   checkAll c.rows c.baseTrees,
   Berstein.HazelGuard35.allGuards c.guard]

def Certificate.check (c : Certificate) : Bool := c.checks.all id

private theorem all17_sound (b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 b12 b13 b14 b15 b16 b17 : Bool)
    (h : [b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17].all id=true) :
    b1=true ∧ b2=true ∧ b3=true ∧ b4=true ∧ b5=true ∧ b6=true ∧ b7=true ∧ b8=true ∧ b9=true ∧ b10=true ∧ b11=true ∧ b12=true ∧ b13=true ∧ b14=true ∧ b15=true ∧ b16=true ∧ b17=true := by
  simpa only [List.all_cons,List.all_nil,id,Bool.and_eq_true,and_true] using h

/-- Actual checker acceptance implies the new interval membership.
No external EveryCut, coverage predicate, accepted-job soundness,
residual complement, root choice, or infinite path is assumed. -/
theorem certificate_sound {c : Certificate} (hc : c.check=true)
    {t : ℝ} (hl : (lower:ℝ)≤t) (hu : t≤(upper:ℝ)) :
    t∈Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  obtain ⟨hvalid,hpack,hgridCheck,hbankCheck,hjobCheck,hfirstCheck,hordinaryCheck,hresCheck,hcensusCheck,hhgeom,hwgeom,hwshort,hwlong,hrootRow,hrootEmpty,hbase,hguard⟩ := all17_sound
    (validRows c.rows)
    (packCheck c.p c.rows)
    (firstGridCheck c.p c.grid)
    (bankCheck c.bank c.grid c.jobs)
    (recursiveJobsCheck c.rows c.flags c.grid c.jobs c.recursiveTrees)
    (normalFirstCheck c.rows c.p c.flags c.bank c.normalTrees)
    (normalOrdinaryCheck c.rows c.p c.flags c.bank c.normalTrees)
    (residualRowsCheck c.p c.rows c.missing)
    (residualCensusCheck (supportedBounds c.width) c.flags c.missing)
    (flagGeometryCheck)
    (geometryCheck)
    (widthCheck (supportedBounds c.width))
    (longWidthCheck (supportedBounds c.width))
    (rootRowCheck c.rows)
    ((c.flags[62405]?.getD []).isEmpty)
    (checkAll c.rows c.baseTrees)
    (Berstein.HazelGuard35.allGuards c.guard)
    hc
  have hgrid := first_grid_check_sound hgridCheck
  obtain ⟨hbankUnique,hbankReady⟩ := bank_check_sound hbankCheck
  obtain ⟨hjobNonempty,hrecCert⟩ := recursive_jobs_check_sound hjobCheck
  have hnormal := normal_coverage_from_trees
    (normal_first_check_sound hfirstCheck) (normal_ordinary_check_sound hordinaryCheck)
  have hrec := recursive_coverage_from_trees (p:=c.p) hrecCert
  have hres := residual_rows_check_sound hresCheck
  have hcensus := residual_census_check_sound hcensusCheck
  have hrootFlags : (c.flags[62405]?.getD [])=[] := by simpa using hrootEmpty
  exact branch_both_interval_of_certificates hvalid hpack hgrid
    hbankUnique hbankReady hjobNonempty hnormal hrec hcensus hres
    hhgeom hwgeom hwshort hwlong (supported_bounds_sound c.width)
    hrootRow hrootFlags hbase hguard hl hu

theorem checked_interval_subset {c : Certificate} (hc : c.check=true) :
    Set.Icc (lower:ℝ) (upper:ℝ) ⊆
      Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro t ht
  exact certificate_sound hc ht.1 ht.2

#print axioms certificate_sound
#print axioms checked_interval_subset
end Berstein.HazelBranchCertificate19
