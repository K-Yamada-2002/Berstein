import HazelGridSpec19
import HazelScheduleAvoid19

/-! End-to-end conditional theorem for the new local selected policy.
The only analytic premises not furnished by the local cover/duty
theorems are the actual cut-necessity facts and initial entry. A
complete verified certificate must discharge all of the named
coverage and input-binding premises, not just a replay count. -/
namespace Berstein.HazelBranchEndToEnd19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19
open Berstein.HazelBankJoint19 Berstein.HazelLocalSchedule19
open Berstein.HazelLocalSelector19 Berstein.HazelGridSpec19
open Berstein.HazelScheduledDuties19 Berstein.HazelScheduledPhysical19
open Berstein.HazelScheduleAvoid19 Berstein.HazelPhysicalCut19
open Berstein.HazelRootSafety19 Berstein.HazelPath35
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem schedule_hand_bound {rows : Rows} {p : RankPack} {flags : Flags}
    {ready : Cell → Prop} (select : Selector rows p flags ready)
    (s : {s : Cell // s.Valid rows p ∧ ready s}) :
    HandBound (makeSchedule select s) := by
  intro n
  exact (orbitChoice select s n).handBound

theorem both_from_local_selector {rows : Rows} {p : RankPack} {flags : Flags}
    {ready : Cell → Prop} (select : Selector rows p flags ready)
    (s : {s : Cell // s.Valid rows p ∧ ready s})
    (cuts : EveryCut (makeSchedule select s))
    {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs=true)
    {w0 : PairWords} (h0 : PairInv rows s.val.node w0)
    (hroot : ∀ side, rootPrefixCheck (sideWord w0 side)=true ∧
      (sideWord w0 side).length≤8 ∧
      ∃ i j, i<42 ∧ walk i (sideWord w0 side)=some j ∧
        StateRel j (source (s.val.row rows) side))
    (hleft : w0.left=[1,1,1,1,1,1]) (hright : w0.right=[1,2,3,1])
    {m : Berstein.HazelGuard35.Manifest} (hg : Berstein.HazelGuard35.allGuards m=true)
    {y : ℝ} (hy : physicalHeight rows s.val.node w0=y)
    (ht : (Berstein.HazelGuard35.cap:ℝ)≤y) :
    y∈Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  let P := makeSchedule select s
  let seq := fun n => (orbit select s n).val.node
  obtain ⟨w,hw0,hw,hpair,ha,_,_⟩ := selected_physical_path select s h0
  have hs : ∀ n, Admissible rows (seq n) := fun n => (orbit select s n).property.1.1
  have hroots : ∀ side, rootPrefixCheck (sideWord (w 0) side)=true ∧
      (sideWord (w 0) side).length≤8 ∧
      ∃ i j, i<42 ∧ walk i (sideWord (w 0) side)=some j ∧
        StateRel j (source (P.row 0) side) := by
    intro side
    rw [hw0]
    exact hroot side
  have havoid := actual_words_no_bans ha (schedule_hand_bound select s) cuts hroots
  exact both_of_path hc seq w hs hw hpair havoid
    (by rw [hw0,hleft]) (by rw [hw0,hright]) hg
    (by rw [hw0]; exact hy) ht

/-- The main local-policy implication, with explicit predicates for
whole normal covers, accepted protection-job covers and exact cuts.
No globally safe future or infinite path is a hypothesis. -/
theorem both_from_verified_local_coverage {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {grid : RankGrid} {accepted : JobKey → Bool}
    (hv : validRows rows=true) (hp : packCheck p rows=true)
    (hgrid : FirstGridExact p grid)
    (hu : UniqueBank bank) (hb : BankReady bank grid accepted) (hne : JobNonempty accepted)
    (hn : NormalCoverage rows p flags bank)
    (hr : RecursiveCoverage rows p flags grid accepted)
    (s : {s : Cell // s.Valid rows p ∧ Ready accepted s})
    (cuts : EveryCut (makeSchedule
      (selector_of_coverage hv (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp hp).1).1
        (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp hp).1).2
        (from_checked_partition (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp hp).1).2
          (Bool.and_eq_true_iff.mp hp).2 hgrid) hu hb hne hn hr) s))
    {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs=true)
    {w0 : PairWords} (h0 : PairInv rows s.val.node w0)
    (hroot : ∀ side, rootPrefixCheck (sideWord w0 side)=true ∧
      (sideWord w0 side).length≤8 ∧
      ∃ i j, i<42 ∧ walk i (sideWord w0 side)=some j ∧
        StateRel j (source (s.val.row rows) side))
    (hleft : w0.left=[1,1,1,1,1,1]) (hright : w0.right=[1,2,3,1])
    {m : Berstein.HazelGuard35.Manifest} (hg : Berstein.HazelGuard35.allGuards m=true)
    {y : ℝ} (hy : physicalHeight rows s.val.node w0=y)
    (ht : (Berstein.HazelGuard35.cap:ℝ)≤y) :
    y∈Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  exact both_from_local_selector _ s cuts hc h0 hroot hleft hright hg hy ht

#print axioms schedule_hand_bound
#print axioms both_from_local_selector
#print axioms both_from_verified_local_coverage
end Berstein.HazelBranchEndToEnd19
