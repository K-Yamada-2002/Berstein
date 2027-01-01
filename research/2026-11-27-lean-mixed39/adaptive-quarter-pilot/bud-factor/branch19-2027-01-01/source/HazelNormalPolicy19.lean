import HazelStateInterval19
import HazelTrimmedStateCover19

/-! Stable seam between the local proof-certificate formats and the
global physical path. A future local checker only needs to establish
RowPolicy. No new version of the global interval proof is needed. -/
namespace Berstein.HazelNormalPolicy19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19 Berstein.HazelFullWitness19
open Berstein.HazelMixedCover19 Berstein.HazelRootedCover19 Berstein.HazelStateCover19
open Berstein.HazelTrimmedStateCover19
open Berstein.HazelLiveAtoms19 Berstein.HazelLiveNeed19 Berstein.HazelRootedShape19
open Berstein.HazelStateShape19 Berstein.HazelLocalSchedule19 Berstein.HazelCertificateBinding19
open Berstein.HazelRankPilot (RankMasks)
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19
open Berstein.HazelBankJoint19 Berstein.HazelLocalSchedule19 Berstein.HazelLocalSelector19
open Berstein.HazelGridSpec19 Berstein.HazelChosenPath19
open Berstein.HazelLandingSafety19 Berstein.HazelCutSafety19
open Berstein.HazelFullWitness19 Berstein.HazelCertificateBinding19
open Berstein.HazelBranchCertified19 Berstein.HazelBranchEndToEnd19
open Berstein.HazelChosenCutJoin19 Berstein.HazelResidualCensusSound19
open Berstein.HazelActualHeightTest19 (flagGeometryCheck)
open Berstein.HazelRankPilot (geometryCheck)
open Berstein.HazelEntryGeometry Berstein.HazelComplete Berstein.HazelAdoptedAtom19
open Berstein.HazelRootSafety19 Berstein.HazelPath35
open Berstein.HazelScheduledDuties19 Berstein.HazelScheduledPhysical19
open Berstein.HazelScheduleAvoid19 Berstein.HazelPhysicalCut19
open Berstein.HazelLiveAtoms19 Berstein.HazelLiveNeed19 Berstein.HazelRootedShape19 Berstein.HazelRootedCover19 Berstein.HazelStateShape19 Berstein.HazelStateCover19
open Berstein.HazelGuardSpan (Entry)

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def RowPolicy (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank)
    (id level : Nat) (runs : Runs) : Prop :=
  let row := canonicalRow rows id
  ∀ a b r x : ℝ,
    InBox (canonicalBox row id) a b r →
    Covers (toBands runs) x → Covers (liveNeed flags id runs) x →
    Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    RootedShape a → RootedShape b → StateShape row.i a → StateShape row.j b →
    FullHybridGood flags bank row (packMasks p) level a b r x

theorem old_row_policy {rows : Rows} {p : RankPack} {flags : Flags} {bank : Bank}
    {id level : Nat} {runs : Runs} {tree : CoverTree TraceDonor}
    (h : check (longHybridDonor flags bank (canonicalRow rows id) (packMasks p) level)
        (canonicalBox (canonicalRow rows id) id) (toBands runs) tree=true ∨
      check (longHybridDonor flags bank (canonicalRow rows id) (packMasks p) level)
        (canonicalBox (canonicalRow rows id) id) (liveNeed flags id runs) tree=true) :
    RowPolicy rows p flags bank id level runs := by
  intro a b r x hbox hfull hlive hA hB _ _ _ _
  rcases h with h|h
  · exact full_hybrid_tree h hbox hfull hA hB
  · exact full_hybrid_tree h hbox hlive hA hB

theorem mixed_row_policy {rows : Rows} {p : RankPack} {flags : Flags} {bank : Bank}
    {id level : Nat} {runs : Runs} {tree : CoverTree MoveCert}
    (h : check (mixedDonor flags bank (canonicalRow rows id) (packMasks p) level)
        (canonicalBox (canonicalRow rows id) id) (toBands runs) tree=true ∨
      check (mixedDonor flags bank (canonicalRow rows id) (packMasks p) level)
        (canonicalBox (canonicalRow rows id) id) (liveNeed flags id runs) tree=true) :
    RowPolicy rows p flags bank id level runs := by
  intro a b r x hbox hfull hlive hA hB _ _ _ _
  rcases h with h|h
  · exact mixed_tree_sound h hbox hfull hA hB
  · exact mixed_tree_sound h hbox hlive hA hB

theorem rooted_row_policy {rows : Rows} {p : RankPack} {flags : Flags} {bank : Bank}
    {id level depth : Nat} {runs : Runs} {tree : CoverTree RootedMoveCert}
    (h : check (rootedDonor flags bank (canonicalRow rows id) (packMasks p) level depth)
        (canonicalBox (canonicalRow rows id) id) (toBands runs) tree=true ∨
      check (rootedDonor flags bank (canonicalRow rows id) (packMasks p) level depth)
        (canonicalBox (canonicalRow rows id) id) (liveNeed flags id runs) tree=true) :
    RowPolicy rows p flags bank id level runs := by
  intro a b r x hbox hfull hlive hA hB ra rb _ _
  rcases h with h|h
  · exact rooted_tree_sound h hbox hfull hA hB ra rb
  · exact rooted_tree_sound h hbox hlive hA hB ra rb

theorem state_row_policy {rows : Rows} {p : RankPack} {flags : Flags} {bank : Bank}
    {id level depth : Nat} {runs : Runs} {tree : CoverTree StateMoveCert}
    (h : check (stateDonor flags bank (canonicalRow rows id) (packMasks p) level depth)
        (canonicalBox (canonicalRow rows id) id) (toBands runs) tree=true ∨
      check (stateDonor flags bank (canonicalRow rows id) (packMasks p) level depth)
        (canonicalBox (canonicalRow rows id) id) (liveNeed flags id runs) tree=true) :
    RowPolicy rows p flags bank id level runs := by
  intro a b r x hbox hfull hlive hA hB ra rb sa sb
  rcases h with h|h
  · exact state_tree_sound h hbox hfull hA hB ra rb sa sb
  · exact state_tree_sound h hbox hlive hA hB ra rb sa sb

theorem trim_row_policy {rows : Rows} {p : RankPack} {flags : Flags} {bank : Bank}
    {id level depth : Nat} {runs : Runs} {tree : CoverTree TrimCert}
    (h : check (trimDonor flags bank (canonicalRow rows id) (packMasks p) level depth)
        (canonicalBox (canonicalRow rows id) id) (toBands runs) tree=true ∨
      check (trimDonor flags bank (canonicalRow rows id) (packMasks p) level depth)
        (canonicalBox (canonicalRow rows id) id) (liveNeed flags id runs) tree=true) :
    RowPolicy rows p flags bank id level runs := by
  intro a b r x hbox hfull hlive hA hB ra rb sa sb
  rcases h with h|h
  · exact trim_tree_sound h hbox hfull hA hB ra rb sa sb
  · exact trim_tree_sound h hbox hlive hA hB ra rb sa sb

def RankedPolicies (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ id r z, id<rowCount → 0<r → r≤19 → z<208 →
    monitoredRow (canonicalRow rows id)=true →
    atomIn ((packFirst p r)[id]?.getD []) z=true → deletedAtom flags id z=false →
    RowPolicy rows p flags bank id r ((packFirst p r)[id]?.getD [])

def OrdinaryPolicies (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ id z, id<rowCount → z<208 → monitoredRow (canonicalRow rows id)=false →
    atomIn (rows[id]?.getD []) z=true → deletedAtom flags id z=false →
    RowPolicy rows p flags bank id 19 (rows[id]?.getD [])

theorem normal_from_policies {rows : Rows} {p : RankPack} {flags : Flags} {bank : Bank}
    (hfirst : RankedPolicies rows p flags bank) (hordinary : OrdinaryPolicies rows p flags bank) :
    StatefulNormalCoverage rows p flags bank := by
  intro s hs hlive hstate _
  obtain ⟨ha,hr,h19,hz,hbase,hlo,hhi,hfirstAtom,_⟩ := hs
  have hbox := ha.2.1
  have hA := hbox.1
  have hB := hbox.2.1
  obtain ⟨ra,rb⟩ := rooted_pair_shapes (stateful_rooted hstate)
  obtain ⟨sa,sb⟩ := stateful_shapes hstate
  cases hm : monitoredRow (s.row rows)
  · have hpol := hordinary s.node.id s.atom ha.1 hz hm hbase hlive
    exact normal_unmonitored_relevel hm hr (hpol _ _ _ _ hbox
      (atomIn_covers hbase ⟨hlo,hhi⟩) (live_need_covers hbase hlive ⟨hlo,hhi⟩) hA hB ra rb sa sb)
  · have hAtom := hfirstAtom hm
    have hpol := hfirst s.node.id s.rank s.atom ha.1 hr h19 hz hm hAtom hlive
    exact hpol _ _ _ _ hbox (atomIn_covers hAtom ⟨hlo,hhi⟩)
      (live_need_covers hAtom hlive ⟨hlo,hhi⟩) hA hB ra rb sa sb

open Berstein.HazelStateInterval19

theorem branch_both_interval_of_policy_certificates
    {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {grid : RankGrid} {accepted : JobKey → Bool}
    (hv : validRows rows=true) (hp : packCheck p rows=true)
    (hgrid : FirstGridExact p grid)
    (hu : UniqueBank bank) (hb : BankReady bank grid accepted) (hne : JobNonempty accepted)
    (hfirst : RankedPolicies rows p flags bank)
    (hordinary : OrdinaryPolicies rows p flags bank)
    (hr : RecursiveCoverage rows p flags grid accepted)
    {bounds : WidthBounds} {missing : Nat → Nat → Runs}
    (hcomplete : ResidualComplete bounds flags missing)
    (hres : ResidualRows p rows missing)
    (hgeom : flagGeometryCheck=true)
    (hwgeom : Berstein.HazelRankPilot.geometryCheck=true)
    (hwshort : widthCheck bounds=true) (hwlong : longWidthCheck bounds=true)
    (hws : WidthSupport bounds)
    (hrootRow : rootRowCheck rows=true)
    (hrootFlags : (flags[62405]?.getD [])=[])
    {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs=true)
    {m : Berstein.HazelGuard35.Manifest} (hg : Berstein.HazelGuard35.allGuards m=true)
    {t : ℝ} (hl : (lower:ℝ)≤t) (ht : t≤(upper:ℝ)) :
    t∈Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  exact branch_both_interval_of_stateful_certificates hv hp hgrid hu hb hne
    (normal_from_policies hfirst hordinary) hr hcomplete hres hgeom hwgeom
    hwshort hwlong hws hrootRow hrootFlags hc hg hl ht

#print axioms branch_both_interval_of_policy_certificates

#print axioms normal_from_policies
#print axioms trim_row_policy
end Berstein.HazelNormalPolicy19
