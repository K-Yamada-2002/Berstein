import HazelLiveNeed19
import HazelBankBoundAssembly19
import HazelLandingSafety19

/-! An unconditional deletion mark is never allowed as an adopted
landing atom: it fires on every arrival and would create an empty duty,
contradicting the already-proved nonempty invariant of a valid cell.
Consequently normal covers need not cover such unreachable source atoms.
This is a restriction of the reachable state space, not a weakening of
landing checks, the residual census, or any physical height bound. -/
namespace Berstein.HazelLiveAtoms19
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
open Berstein.HazelLiveNeed19
open Berstein.HazelGuardSpan (Entry)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def LiveCell (flags : Flags) (s : Cell) : Prop :=
  deletedAtom flags s.node.id s.atom=false

def LiveReady (flags : Flags) (accepted : JobKey → Bool) (s : Cell) : Prop :=
  Ready accepted s ∧ LiveCell flags s

theorem selection_dst_live {rows : Rows} {p : RankPack} {flags : Flags}
    {ready : Cell → Prop} {s : Cell} (c : Selection rows p flags ready s) :
    LiveCell flags c.dst := by
  unfold LiveCell
  cases hdel : deletedAtom flags c.dst.node.id c.dst.atom
  · rfl
  · exfalso
    obtain ⟨f,hf,hcheck⟩ := List.any_eq_true.mp hdel
    obtain ⟨hz,hs,hw⟩ := of_decide_eq_true hcheck
    have hg := c.geometry
    unfold ChosenRel at hg
    obtain ⟨_,_,_,_,_,_,_,hid,_,_,_,_,_⟩ := hg
    change c.dst.node.id=childId (s.row rows) c.d c.k at hid
    have hmem : f∈(flags[childId (s.row rows) c.d c.k]?.getD []) := by rwa [← hid]
    have hd := fired_duty_mem hmem hz (zero_fires (row:=s.row rows) (d:=c.d) (k:=c.k) hs)
    have hland := c.landings _ hd
    have hne := c.valid.1.2.2.2.2.2.2.2.2 _ hland
    simp [hw,hs] at hne

def liveSelection {rows : Rows} {p : RankPack} {flags : Flags}
    {accepted : JobKey → Bool} {s : Cell}
    (c : Selection rows p flags (Ready accepted) s) :
    Selection rows p flags (LiveReady flags accepted) s :=
  { dst := c.dst
    valid := ⟨c.valid.1,c.valid.2,selection_dst_live c⟩
    d := c.d, q := c.q, k := c.k, geometry := c.geometry
    adopted := c.adopted, handBound := c.handBound, terminal := c.terminal
    followBound := c.followBound, costBound := c.costBound
    carries := c.carries, landings := c.landings }

def LiveNormalCoverage (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ (s : Cell), s.Valid rows p → LiveCell flags s →
    prune (s.row rows) s.rank s.duties=[] →
    FullHybridGood flags bank (s.row rows) (packMasks p) s.rank
      s.node.a s.node.b s.node.ratio s.node.x

theorem selector_of_live_coverage {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {grid : RankGrid} {accepted : JobKey → Bool}
    (hv : validRows rows=true) (hs : sizesCheck p=true) (hp : stepCheck p rows=true)
    (hg : GridSpec rows p grid) (hu : UniqueBank bank) (hb : BankReady bank grid accepted)
    (hne : JobNonempty accepted)
    (hn : LiveNormalCoverage rows p flags bank)
    (hr : RecursiveCoverage rows p flags grid accepted) :
    Selector rows p flags (LiveReady flags accepted) := by
  intro s h
  by_cases he : prune (s.row rows) s.rank s.duties=[]
  · obtain ⟨d⟩ := normal_successor hv hs hp hg hu hb h.1 he (hn s h.1 h.2.2 he)
    exact ⟨liveSelection d⟩
  · obtain ⟨d⟩ := protected_successor hv hg hne (hr s h.1 h.2.1 he)
    exact ⟨liveSelection d⟩

theorem live_need_covers {flags : Flags} {id z : Nat} {runs : Runs} {x : ℝ}
    (ha : atomIn runs z=true) (hlive : deletedAtom flags id z=false)
    (hx : (z:ℝ)/208≤x ∧ x≤((z:ℝ)+1)/208) : Covers (liveNeed flags id runs) x := by
  obtain ⟨ab,hab,hz⟩ := List.any_eq_true.mp ha
  have H := of_decide_eq_true hz
  have hm : z∈List.range' ab.1 (ab.2-ab.1) := by
    apply List.mem_range'.mpr
    exact ⟨z-ab.1,by omega,by omega⟩
  refine ⟨((z:Rat)/208,((z+1:Nat):Rat)/208),?_,?_⟩
  · apply List.mem_flatMap.mpr
    refine ⟨ab,hab,?_⟩
    apply List.mem_map.mpr
    exact ⟨z,List.mem_filter.mpr ⟨hm,by rw [hlive];rfl⟩,rfl⟩
  · constructor
    · push_cast; exact hx.1
    · push_cast; exact hx.2

def LiveFirstCertificates (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ id r z, id<rowCount → 0<r → r≤19 → z<208 →
    monitoredRow (canonicalRow rows id)=true →
    atomIn ((packFirst p r)[id]?.getD []) z=true →
    deletedAtom flags id z=false →
    ∃ tree : CoverTree TraceDonor,
      check (longHybridDonor flags bank (canonicalRow rows id) (packMasks p) r)
        (canonicalBox (canonicalRow rows id) id)
        (toBands ((packFirst p r)[id]?.getD [])) tree=true ∨
      check (longHybridDonor flags bank (canonicalRow rows id) (packMasks p) r)
        (canonicalBox (canonicalRow rows id) id)
        (liveNeed flags id ((packFirst p r)[id]?.getD [])) tree=true

def LiveOrdinaryCertificates (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ id z, id<rowCount → z<208 → monitoredRow (canonicalRow rows id)=false →
    atomIn (rows[id]?.getD []) z=true → deletedAtom flags id z=false →
    ∃ tree : CoverTree TraceDonor,
      check (longHybridDonor flags bank (canonicalRow rows id) (packMasks p) 19)
        (canonicalBox (canonicalRow rows id) id) (canonicalNeed rows id) tree=true ∨
      check (longHybridDonor flags bank (canonicalRow rows id) (packMasks p) 19)
        (canonicalBox (canonicalRow rows id) id)
        (liveNeed flags id (rows[id]?.getD [])) tree=true

theorem live_normal_coverage_from_trees {rows : Rows} {p : RankPack}
    {flags : Flags} {bank : Bank} (hfirst : LiveFirstCertificates rows p flags bank)
    (hordinary : LiveOrdinaryCertificates rows p flags bank) :
    LiveNormalCoverage rows p flags bank := by
  intro s hs hlive _
  obtain ⟨ha,hr,h19,hz,hbase,hlo,hhi,hfirstAtom,_⟩ := hs
  have hbox := ha.2.1
  have hA := hbox.1
  have hB := hbox.2.1
  cases hm : monitoredRow (s.row rows)
  · obtain ⟨tree,hcheck⟩ := hordinary s.node.id s.atom ha.1 hz hm hbase hlive
    rcases hcheck with hfull | hlivecheck
    · exact normal_unmonitored_relevel hm hr (full_hybrid_tree hfull hbox ha.2.2 hA hB)
    · have hneed := live_need_covers hbase hlive ⟨hlo,hhi⟩
      exact normal_unmonitored_relevel hm hr (full_hybrid_tree hlivecheck hbox hneed hA hB)
  · have hAtom := hfirstAtom hm
    obtain ⟨tree,hcheck⟩ := hfirst s.node.id s.rank s.atom ha.1 hr h19 hz hm hAtom hlive
    rcases hcheck with hfull | hlivecheck
    · exact full_hybrid_tree hfull hbox (atomIn_covers hAtom ⟨hlo,hhi⟩) hA hB
    · exact full_hybrid_tree hlivecheck hbox (live_need_covers hAtom hlive ⟨hlo,hhi⟩) hA hB

theorem both_from_live_coverage_and_exact_census
    {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {grid : RankGrid} {accepted : JobKey → Bool}
    (hv : validRows rows=true) (hp : packCheck p rows=true)
    (hgrid : FirstGridExact p grid)
    (hu : UniqueBank bank) (hb : BankReady bank grid accepted) (hne : JobNonempty accepted)
    (hn : LiveNormalCoverage rows p flags bank)
    (hr : RecursiveCoverage rows p flags grid accepted)
    {bounds : WidthBounds} {missing : Nat → Nat → Runs}
    (hcomplete : ResidualComplete bounds flags missing)
    (hres : ResidualRows p rows missing)
    (hgeom : flagGeometryCheck=true)
    (hwgeom : Berstein.HazelRankPilot.geometryCheck=true)
    (hwshort : widthCheck bounds=true) (hwlong : longWidthCheck bounds=true)
    (hws : WidthSupport bounds)
    (s : {s : Cell // s.Valid rows p ∧ LiveReady flags accepted s})
    (hinit : InitialZeroDuties flags s.val)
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
  have hsizes := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp hp).1).1
  have hstep := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp hp).1).2
  have hfull := (Bool.and_eq_true_iff.mp hp).2
  let sel := selector_of_live_coverage hv hsizes hstep
    (from_checked_partition hstep hfull hgrid) hu hb hne hn hr
  have cuts := every_cut_of_exact_census sel s hsizes hstep hcomplete hres hc hgeom
    hwgeom hwshort hwlong hws hinit h0
  exact both_from_local_selector sel s cuts hc h0 hroot hleft hright hg hy ht


theorem branch_both_interval_of_live_certificates
    {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {grid : RankGrid} {accepted : JobKey → Bool}
    (hv : validRows rows=true) (hp : packCheck p rows=true)
    (hgrid : FirstGridExact p grid)
    (hu : UniqueBank bank) (hb : BankReady bank grid accepted) (hne : JobNonempty accepted)
    (hn : LiveNormalCoverage rows p flags bank)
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
  let e := branchEntry
  have hf := entry_sound e branch_entry_checked
  obtain ⟨x,hxl,hxh,hxt⟩ := entry_coordinate e hf branch_height_checked hl ht
  have hmem : (e.loCell,e.hiCell)∈(rows[e.row]?.getD []) := by
    unfold rootRowCheck at hrootRow
    have H := of_decide_eq_true hrootRow
    change (22,199)∈(rows[62405]?.getD [])
    rw [H]
    simp
  have hadm := entry_admissible rows e hf hmem x hxl hxh
  have hInv := entry_node_inv rows e hf x
  have hxlo : (22:ℝ)/208≤x := by
    simpa [e,branchEntry,loCoordinate] using hxl
  have hxhi : x≤(199:ℝ)/208 := by
    simpa [e,branchEntry,hiCoordinate] using hxh
  obtain ⟨z,hzlo,hzhi,hzleft,hzright⟩ := closed_atom (by decide : 22<199) hxlo hxhi
  have hz : z<208 := by omega
  have hatom : atomIn (rows[e.row]?.getD []) z=true := by
    apply List.any_eq_true.mpr
    refine ⟨(e.loCell,e.hiCell),hmem,?_⟩
    apply decide_eq_true
    change 22≤z ∧ z+1≤199
    exact ⟨hzlo,by omega⟩
  have hstep := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp hp).1).2
  have hfull := (Bool.and_eq_true_iff.mp hp).2
  have gs := from_checked_partition hstep hfull hgrid
  have hrow : e.row<rowCount := hf.rowBound
  obtain ⟨hpos,h19,hfirst⟩ := gs.base e.row z hrow hz hatom
  let c : Cell := ⟨entryNode e x,effective grid e.row z,z,[]⟩
  have hvalid : c.Valid rows p := by
    refine ⟨hadm,hpos,h19,hz,hatom,hzleft,hzright,hfirst,?_⟩
    simp [c]
  have hLive : LiveCell flags c := by
    simp [LiveCell,deletedAtom,c,entryNode,e,branchEntry,hrootFlags]
  let s : {s : Cell // s.Valid rows p ∧ LiveReady flags accepted s} := ⟨c,hvalid,⟨Or.inl rfl,hLive⟩⟩
  have hinit : InitialZeroDuties flags s.val := empty_root_flags_initial_zero hrootFlags
  have hroot : ∀ side, rootPrefixCheck (sideWord (entryWords e) side)=true ∧
      (sideWord (entryWords e) side).length≤8 ∧
      ∃ i j, i<42 ∧ walk i (sideWord (entryWords e) side)=some j ∧
        StateRel j (source (s.val.row rows) side) := by
    intro side
    cases side
    · refine ⟨left_root_checked,by decide,?_⟩
      obtain ⟨a,ha,hw⟩ := hf.leftLegal
      exact ⟨a,leftState e,by simpa [HazelChart.n_states] using ha,hw,Or.inl rfl⟩
    · refine ⟨right_root_checked,by decide,?_⟩
      obtain ⟨a,ha,hw⟩ := hf.rightLegal
      exact ⟨a,rightState e,by simpa [HazelChart.n_states] using ha,hw,Or.inl rfl⟩
  have hh := (height_eq rows e hf x).trans hxt
  have hcap : (Berstein.HazelGuard35.cap:ℝ)≤t :=
    (by norm_num [Berstein.HazelGuard35.cap,lower] : (Berstein.HazelGuard35.cap:ℝ)≤lower).trans hl
  exact both_from_live_coverage_and_exact_census hv hp hgrid hu hb hne hn hr
    hcomplete hres hgeom hwgeom hwshort hwlong hws s hinit hc hInv hroot rfl rfl hg hh hcap


#print axioms branch_both_interval_of_live_certificates
#print axioms selection_dst_live
#print axioms selector_of_live_coverage
#print axioms live_normal_coverage_from_trees
end Berstein.HazelLiveAtoms19
