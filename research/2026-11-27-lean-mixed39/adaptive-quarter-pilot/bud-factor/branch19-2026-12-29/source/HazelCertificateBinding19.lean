import HazelBranchCertified19
import HazelFullWitness19

/-! Explicit binding of successful finite covering-tree checks to the
analytic local-coverage predicates. A partition receipt is not a
successful tree check. Unmonitored rows may reuse one checked normal
tree at any positive rank, since both active follow and cost are zero. -/
namespace Berstein.HazelCertificateBinding19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19
open Berstein.HazelBankJoint19 Berstein.HazelLocalSchedule19
open Berstein.HazelLocalSelector19 Berstein.HazelFullWitness19
open Berstein.HazelGridSpec19 Berstein.HazelBranchCertified19
open Berstein.HazelChosenCutJoin19 Berstein.HazelResidualCensusSound19
open Berstein.HazelCutSafety19
open Berstein.HazelActualHeightTest19 (flagGeometryCheck)
open Berstein.HazelRankPilot (geometryCheck RankMasks)

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

/-- Whole canonical boxes, exact first-rank needs, and actual checked
normal trees. Empty first-rank rows need no tree. -/
def NormalFirstCertificates (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ id r z, id<rowCount → 0<r → r≤19 → z<208 →
    monitoredRow (canonicalRow rows id)=true →
    atomIn ((packFirst p r)[id]?.getD []) z=true →
    ∃ tree : CoverTree TraceDonor,
      check (longHybridDonor flags bank (canonicalRow rows id) (packMasks p) r)
        (canonicalBox (canonicalRow rows id) id)
        (toBands ((packFirst p r)[id]?.getD [])) tree=true

/-- A checked normal tree on the full base needs of each unmonitored
row. Rank 19 is enough: there is no active rank constraint here. -/
def NormalOrdinaryCertificates (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ id z, id<rowCount → z<208 →
    monitoredRow (canonicalRow rows id)=false →
    atomIn (rows[id]?.getD []) z=true →
    ∃ tree : CoverTree TraceDonor,
      check (longHybridDonor flags bank (canonicalRow rows id) (packMasks p) 19)
        (canonicalBox (canonicalRow rows id) id)
        (canonicalNeed rows id) tree=true

theorem rankBand_unmonitored {row : RowData} {masks : RankMasks}
    {level : Nat} {d : TraceDonor}
    (hm : monitoredRow row=false) (hr : 0<level) :
    rankBandCheck row masks level d=true := by
  have H : monitored row.i=false ∧ monitored row.j=false := by simpa [monitoredRow] using hm
  simp [rankBandCheck,follow,cost,progress,H.1,H.2,hr]

theorem normal_unmonitored_relevel {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {r l : Nat} {a b ratio x : ℝ}
    (hm : monitoredRow row=false) (hr : 0<r)
    (h : FullHybridGood flags bank row masks l a b ratio x) :
    FullHybridGood flags bank row masks r a b ratio x := by
  obtain ⟨d,q,k,hg,hl,hh,hbl,hbh,hands,_,ht,hf⟩ := h
  exact ⟨d,q,k,hg,hl,hh,hbl,hbh,hands,rankBand_unmonitored hm hr,ht,hf⟩

theorem normal_coverage_from_trees {rows : Rows} {p : RankPack}
    {flags : Flags} {bank : Bank}
    (hfirst : NormalFirstCertificates rows p flags bank)
    (hordinary : NormalOrdinaryCertificates rows p flags bank) :
    NormalCoverage rows p flags bank := by
  intro s hs _
  obtain ⟨ha,hr,h19,hz,hbase,hlo,hhi,hfirstAtom,_⟩ := hs
  have hbox := ha.2.1
  have hA := hbox.1
  have hB := hbox.2.1
  cases hm : monitoredRow (s.row rows)
  · obtain ⟨tree,hcheck⟩ := hordinary s.node.id s.atom ha.1 hz hm hbase
    have H := full_hybrid_tree hcheck hbox ha.2.2 hA hB
    exact normal_unmonitored_relevel hm hr H
  · have hAtom := hfirstAtom hm
    obtain ⟨tree,hcheck⟩ := hfirst s.node.id s.rank s.atom ha.1 hr h19 hz hm hAtom
    have hneed := atomIn_covers hAtom ⟨hlo,hhi⟩
    exact full_hybrid_tree hcheck hbox hneed hA hB

/-- Accepted recursive jobs must carry actual whole-box or already
composed covering trees, on the exact selected atom and pruned duty
list. A subbox proof alone does not imply this predicate. -/
def RecursiveCertificates (rows : Rows) (flags : Flags)
    (grid : RankGrid) (accepted : JobKey → Bool) : Prop :=
  ∀ id z rank ps, id<rowCount → z<208 → 0<rank → rank≤19 →
    accepted (jobKey id z rank ps)=true →
    prune (canonicalRow rows id) rank ps≠[] →
    ∃ tree : CoverTree TraceDonor,
      check (checkLongRecursive 16 grid accepted flags (canonicalRow rows id) rank
          (prune (canonicalRow rows id) rank ps))
        (canonicalBox (canonicalRow rows id) id)
        [((z:Rat)/208,((z+1:Nat):Rat)/208)] tree=true

theorem recursive_coverage_from_trees {rows : Rows} {p : RankPack}
    {flags : Flags} {grid : RankGrid} {accepted : JobKey → Bool}
    (hrec : RecursiveCertificates rows flags grid accepted) :
    RecursiveCoverage rows p flags grid accepted := by
  intro s hv hready hpr
  obtain ⟨ha,hr,h19,hz,hbase,hlo,hhi,_,_⟩ := hv
  have hjob : accepted (jobKey s.node.id s.atom s.rank s.duties)=true := by
    rcases hready with he|he
    · simp [he,prune] at hpr
    · exact he
  obtain ⟨tree,hcheck⟩ := hrec s.node.id s.atom s.rank s.duties ha.1 hz hr h19 hjob hpr
  have hbox := ha.2.1
  have hneed : Covers [((s.atom:Rat)/208,((s.atom+1:Nat):Rat)/208)] s.node.x := by
    refine ⟨((s.atom:Rat)/208,((s.atom+1:Nat):Rat)/208),by simp,?_⟩
    constructor
    · push_cast
      exact hlo
    · push_cast
      exact hhi
  exact full_recursive_tree hcheck hbox hneed hbox.1 hbox.2.1

#print axioms rankBand_unmonitored
#print axioms normal_unmonitored_relevel
#print axioms normal_coverage_from_trees
#print axioms recursive_coverage_from_trees
end Berstein.HazelCertificateBinding19
