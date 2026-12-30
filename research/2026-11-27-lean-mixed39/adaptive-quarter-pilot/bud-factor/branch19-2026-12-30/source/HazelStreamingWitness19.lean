import HazelResidualArrayBridge19

/-! Receipt assembly without retaining every geometrical trace in memory.
Each local batch checks its own trees against the same exact chart, rank
pack, flags and bank. Only the row identifiers are used for the partition
check; neither arbitrary summaries nor unverified identifiers suffice. -/
namespace Berstein.HazelStreamingWitness19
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

abbrev Witness := Nat × CoverTree TraceDonor
abbrev WitnessBatches := List (List Witness)
abbrev RankedWitnesses := Nat → WitnessBatches

def ids (b : WitnessBatches) : List (List Nat) := b.map (List.map Prod.fst)

def firstWitnessCheck (c : Certificate) (r : Nat) (v : Witness) : Bool :=
  let row := canonicalRow c.rows v.1
  let need := (packFirst c.p r)[v.1]?.getD []
  check (longHybridDonor c.flags c.bank row (packMasks c.p) r)
    (canonicalBox row v.1) (toBands need) v.2

def ordinaryWitnessCheck (c : Certificate) (v : Witness) : Bool :=
  let row := canonicalRow c.rows v.1
  check (longHybridDonor c.flags c.bank row (packMasks c.p) 19)
    (canonicalBox row v.1) (canonicalNeed c.rows v.1) v.2

def firstWitnessesCheck (c : Certificate) (bs : RankedWitnesses) : Bool :=
  (List.range 20).all fun r =>
    if r=0 then true else rankIdPartitionCheck c.p r (ids (bs r)) &&
      (bs r).all (fun b => b.all (firstWitnessCheck c r))

def ordinaryWitnessesCheck (c : Certificate) (bs : WitnessBatches) : Bool :=
  ordinaryIdPartitionCheck c.rows (ids bs) &&
    bs.all (fun b => b.all (ordinaryWitnessCheck c))

theorem ids_witness {bs : WitnessBatches} {id : Nat}
    (h : ∃ rowIds ∈ ids bs, id∈rowIds) :
    ∃ b∈bs, ∃ v∈b, v.1=id := by
  obtain ⟨rowIds,hIds,hi⟩ := h
  obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hIds
  obtain ⟨v,hv,he⟩ := List.mem_map.mp hi
  exact ⟨b,hb,v,hv,he⟩

theorem first_witnesses_sound {c : Certificate} {bs : RankedWitnesses}
    (hc : firstWitnessesCheck c bs=true) :
    NormalFirstCertificates c.rows c.p c.flags c.bank := by
  intro id r z hid hr h19 hz hm ha
  have H := List.all_eq_true.mp hc r (List.mem_range.mpr (by omega : r<20))
  simp only [show r≠0 by omega,if_false,Bool.and_eq_true] at H
  have hne : ((packFirst c.p r)[id]?.getD []).isEmpty=false := by
    cases he : (packFirst c.p r)[id]?.getD [] with
    | nil => simp [he,atomIn] at ha
    | cons a as => rfl
  have hneed : (canonicalNeed (packFirst c.p r) id).isEmpty=false := by
    simp [canonicalNeed,hne]
  obtain ⟨b,hb,v,hv,he⟩ := ids_witness (member_of_checked_first_partition H.1 hid hneed)
  have hcheck := List.all_eq_true.mp (List.all_eq_true.mp H.2 b hb) v hv
  exact ⟨v.2,by simpa [firstWitnessCheck,he] using hcheck⟩

theorem ordinary_witnesses_sound {c : Certificate} {bs : WitnessBatches}
    (hc : ordinaryWitnessesCheck c bs=true) :
    NormalOrdinaryCertificates c.rows c.p c.flags c.bank := by
  intro id z hid hz hm hatom
  obtain ⟨hp,ha⟩ := Bool.and_eq_true_iff.mp hc
  have hne : (c.rows[id]?.getD []).isEmpty=false := by
    cases he : (c.rows[id]?.getD []) with
    | nil => simp [he,atomIn] at hatom
    | cons a as => rfl
  obtain ⟨b,hb,v,hv,he⟩ := ids_witness (member_of_checked_ordinary_partition hp hid hm hne)
  have hcheck := List.all_eq_true.mp (List.all_eq_true.mp ha b hb) v hv
  exact ⟨v.2,by simpa [ordinaryWitnessCheck,he] using hcheck⟩

/-- A residual stream can be split at arbitrary exact record boundaries.
Each half must use the same group table, width bounds and flags, and
the exact complement is still checked for the concatenated list. -/
theorem sparse_census_append {bounds : WidthBounds} {flags : Flags} {groups : Groups}
    {a b : List ResidualRecord}
    (ha : sparseCensusCheck bounds flags groups a=true)
    (hb : sparseCensusCheck bounds flags groups b=true) :
    sparseCensusCheck bounds flags groups (a++b)=true := by
  unfold sparseCensusCheck at *
  obtain ⟨hg,ha⟩ := Bool.and_eq_true_iff.mp ha
  obtain ⟨_,hb⟩ := Bool.and_eq_true_iff.mp hb
  simp [List.all_append,hg,ha,hb]

/-- The finite normal trees, residual arrays, and sparse census can be
checked in independent streams, while the theorem fixes the same
immutable inputs. We do not need to materialize a giant TreeLookup.
The recursive jobs and all global guard checks remain mandatory. -/
theorem streamed_interval_subset {c : Certificate} {groups : Groups}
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
    (hcensus : sparseCensusCheck (supportedBounds c.width) c.flags groups records=true)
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
  have hcs := sparse_census_sound hcensus
  have hrootFlags : (c.flags[62405]?.getD [])=[] := by simpa using hrootEmpty
  intro t ht
  exact branch_both_interval_of_certificates hvalid hpack hg
    hbankUnique hbankReady hjobNonempty hn hrec hcs hrs hheight hwgeom hwshort hwlong
    (supported_bounds_sound c.width) hroot hrootFlags hbase hguard ht.1 ht.2

#print axioms first_witnesses_sound
#print axioms ordinary_witnesses_sound
#print axioms sparse_census_append
#print axioms streamed_interval_subset
end Berstein.HazelStreamingWitness19
