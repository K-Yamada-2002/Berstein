import HazelChosenWidth19
import HazelChosenHeight19
import HazelLocalSchedule19
import HazelScheduleAvoid19
import HazelResidualCensusSound19

/-! The actual incoming-width candidate and actual attained height
refer to the same canonical row, elementary atom and selected path.
No existential reselection of a donor or a rank is permitted. -/
namespace Berstein.HazelChosenCutJoin19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelMarkedWords35 Berstein.HazelPhysicalCut19 Berstein.HazelCutSafety19
open Berstein.HazelFlagCensus19 Berstein.HazelResidualCensusSound19
open Berstein.HazelProtectRecursive19 Berstein.HazelScheduledDuties19
open Berstein.HazelScheduledPhysical19 Berstein.HazelPairChunkChain19
open Berstein.HazelChosenPath19 Berstein.HazelChosenWidth19 Berstein.HazelChosenHeight19
open Berstein.HazelLocalSchedule19 Berstein.HazelScheduleAvoid19 Berstein.HazelLandingSafety19
open Berstein.HazelActualHeightTest19 (flagGeometryCheck)

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

/-- Census indexing is exactly the canonical row indexing, including
the parity bit and the negative ratio bin. -/
theorem census_id_actual {rows : Rows} {id : Nat} {c : CutCandidate} {side : Bool}
    (hsource : c.landing=source (canonicalRow rows id) side) :
    censusId c (source (canonicalRow rows id) (!side)) side (canonicalRow rows id).sign
      ((id%419:Int)-419)=id := by
  unfold censusId
  rw [hsource]
  cases side <;> simp [source,canonicalRow] <;>
    by_cases hp : id/419%2=1 <;> simp [hp] <;> omega

/-- The actual side after a selected physical swap is exactly the
corresponding canonical child state. -/
theorem selected_child_side {rows : Rows} {p : RankPack} {flags : Flags}
    {ready : Cell → Prop} (select : Selector rows p flags ready)
    (s : {s : Cell // s.Valid rows p ∧ ready s}) (n : Nat) (side : Bool) :
    let P := makeSchedule select s
    source (P.row (n+1)) (newSide side (decide (0≤P.bin n)))=dest (P.move n) side := by
  let P := makeSchedule select s
  change source (P.row (n+1)) (newSide side (decide (0≤P.bin n)))=dest (P.move n) side
  by_cases hk : P.bin n<0
  · have hs : ¬0≤P.bin n := by omega
    cases side <;> simp [source,newSide,dest,hs,hk,P.childLeft n,P.childRight n]
  · have hs : 0≤P.bin n := by omega
    cases side <;> simp [source,newSide,dest,hs,hk,P.childLeft n,P.childRight n]

theorem cut_candidate_rank_lower_checked :
    cutCandidates.all (fun c => decide (5≤c.rankTest))=true := by decide +kernel

theorem cut_candidate_rank_lower {c : CutCandidate} (h : c∈cutCandidates) : 5≤c.rankTest :=
  of_decide_eq_true (List.all_eq_true.mp cut_candidate_rank_lower_checked c h)

/-- The residual-mask equality needs to hold only for legitimate
rows and ranks; this is the explicit obligation on the replay. -/
def ResidualRows (p : RankPack) (rows : Rows) (missing : Nat → Nat → Runs) : Prop :=
  ∀ r id, 5≤r → r≤19 → id<rowCount →
    monitoredRow (canonicalRow rows id)=true →
    stepRowCheck ((packMasks p r)[id]?.getD []) (rows[id]?.getD [])
      (missing r id)=true

/-- If a candidate actually occurs at a node of the selected path,
the exact first-rank census must contain its flag at the selected
atom. This combines the width test (proved separately) and attained
height, then uses the active continuation to force the residual rank. -/
theorem selected_cut_flag {rows : Rows} {p : RankPack} {flags : Flags}
    {ready : Cell → Prop} (select : Selector rows p flags ready)
    (s : {s : Cell // s.Valid rows p ∧ ready s})
    {bounds : WidthBounds} {missing : Nat → Nat → Runs}
    (hsizes : sizesCheck p=true) (hstep : stepCheck p rows=true)
    (hcomplete : ResidualComplete bounds flags missing)
    (hres : ResidualRows p rows missing)
    {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs=true) (hgeom : flagGeometryCheck=true)
    {w : Nat → PairWords}
    (hw : ∀ n, PairInv rows (orbit select s n).val.node (w n))
    (hp : ∀ n, PairRel rows (orbit select s n).val.node (orbit select s (n+1)).val.node (w n) (w (n+1)))
    (ha : SameAppend (makeSchedule select s) w) (n m : Nat) (side : Bool)
    {c : CutCandidate} (hmem : c∈cutCandidates)
    (hsource : c.landing=source ((makeSchedule select s).row n) side)
    (hactive : ActiveWord c.landing c.remain c.last) (hneq : c.remain≠[])
    (hpre : c.remain <+: finiteTail (makeSchedule select s) n m side)
    (hwidth : ratioPossible bounds c (source ((makeSchedule select s).row n) (!side))
      side (((orbit select s n).val.node.id%419:Int)-419)=true) :
    (⟨(makeSchedule select s).atom n,side,c.s,c.origin,c.word⟩ : Flag) ∈
      (flags[(orbit select s n).val.node.id]?.getD []) := by
  let P := makeSchedule select s
  let seq := fun n => (orbit select s n).val.node
  let v := (orbit select s n).val
  let bin : Int := (v.node.id%419:Int)-419
  have hrow (n : Nat) : P.row n=canonicalRow rows (seq n).id := rfl
  have hs (n : Nat) : Admissible rows (seq n) := (orbit select s n).property.1.1
  have hv := (orbit select s n).property.1
  unfold Cell.Valid at hv
  obtain ⟨hadm,hrank,h19,hz,hrowAtom,hlo,hhi,hfirst,_⟩ := hv
  have hZ : (P.atom n:ℝ)/208≤(seq n).x ∧ (seq n).x≤((P.atom n+1:Nat):ℝ)/208 :=
    ⟨hlo,by push_cast; exact hhi⟩
  have hheight := chosen_height_test hc hs hw hp ha hrow hgeom n m side hmem
    hsource hpre hactive.walked hZ
  have hmon := hactive.monitored_of_nonempty hneq
  have hmonRow : monitoredRow (P.row n)=true := by
    rw [hsource] at hmon
    change monitored (source (P.row n) side)=true at hmon
    cases side
    · have H : monitored (P.row n).i=true := hmon
      simp [monitoredRow,H]
    · have H : monitored (P.row n).j=true := hmon
      simp [monitoredRow,H]
  have hfirstAtom := hfirst hmonRow
  have hchain := pair_chain_arm (finite_chain P n m) side
  rw [← hsource] at hchain
  have hlt : c.rankTest < P.rank n := hchain.active_prefix_lt c.remain c.last hpre hactive
  have hid : censusId c (source (P.row n) (!side)) side (P.row n).sign bin = v.node.id :=
    census_id_actual (by rwa [← hrow n])
  have hother : source (P.row n) (!side)<42 := by
    cases side
    · exact P.validRight n
    · exact P.validLeft n
  have hvalid : v.node.id<rowCount := hadm.1
  have hk : -419≤bin ∧ bin<0 := by dsimp [bin]; omega
  have hle : c.rankTest≤19 := (Nat.le_of_lt hlt).trans (show P.rank n≤19 from h19)
  have hR := hres c.rankTest v.node.id (cut_candidate_rank_lower hmem) hle hvalid (by simpa only [hrow n] using hmonRow)
  have hflag := required_flag_of_first_rank hsizes hstep hcomplete hmem
    hother hk.1 hk.2 hz (by rwa [hid]) hrank h19 hlt
    (by rwa [hid]) (by rwa [hid]) (by rwa [hid]) hwidth hheight
  rwa [hid] at hflag

/-- A nonempty prefix of a legal finite tail provides the first
actual edge, even when the state at the cut is restricted. -/
theorem first_edge_of_prefix {i j d : Nat} {word tail : List Nat}
    (hpre : word <+: tail) (hhead : word.head?=some d)
    (hw : walk i tail=some j) : ∃ k, edge i d=some k := by
  cases word with
  | nil => simp at hhead
  | cons a word =>
    have E : a=d := by simpa using hhead
    subst a
    obtain ⟨u,hu⟩ := hpre
    rw [← hu] at hw
    change (edge i d).bind (fun q => walk q (word++u))=some j at hw
    cases he : edge i d with
    | none => simp [he] at hw
    | some q => exact ⟨q,rfl⟩

theorem head_some_of_nonempty {word : List Nat} (h : word≠[]) :
    ∃ d, word.head?=some d := by
  cases word with
  | nil => contradiction
  | cons a as => exact ⟨a,rfl⟩

/-- Root boundary flags have no incoming donor. The initial selected
bank must simply carry them. The geometric cut theorem makes no
claim that this required root-bank binding has already been replayed. -/
def InitialZeroDuties (flags : Flags) (s : Cell) : Prop :=
  ∀ side origin word, (origin,word)∈marks →
    (⟨s.atom,side,0,origin,word⟩ : Flag)∈(flags[s.node.id]?.getD []) →
    (⟨side,word⟩ : Duty)∈s.duties

theorem empty_root_flags_initial_zero {flags : Flags} {s : Cell}
    (he : (flags[s.node.id]?.getD [])=[]) : InitialZeroDuties flags s := by
  intro side origin word hm hf
  rw [he] at hf
  simp at hf

/-- Given exact residual and width certificates and the root duty
binding, every local cut of the actual selected policy is safe. Both
strictly interior starts and starts exactly on an existing cut are
handled, including empty restrictions and canonical arm swaps. -/
theorem every_cut_of_exact_census {rows : Rows} {p : RankPack} {flags : Flags}
    {ready : Cell → Prop} (select : Selector rows p flags ready)
    (s : {s : Cell // s.Valid rows p ∧ ready s})
    {bounds : WidthBounds} {missing : Nat → Nat → Runs}
    (hsizes : sizesCheck p=true) (hstep : stepCheck p rows=true)
    (hcomplete : ResidualComplete bounds flags missing)
    (hres : ResidualRows p rows missing)
    {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs=true) (hgeom : flagGeometryCheck=true)
    (hwgeom : Berstein.HazelRankPilot.geometryCheck=true)
    (hwshort : widthCheck bounds=true) (hwlong : longWidthCheck bounds=true)
    (hws : WidthSupport bounds)
    (hinit : InitialZeroDuties flags s.val)
    {w0 : PairWords} (h0 : PairInv rows s.val.node w0) :
    EveryCut (makeSchedule select s) := by
  let P := makeSchedule select s
  let seq := fun n => (orbit select s n).val.node
  obtain ⟨w,_,hw,hp,ha,_,_⟩ := selected_physical_path select s h0
  intro n m side i hi hrel a origin mark hprefix hpos hmark hwalk hbad
  rw [added_eq] at hprefix hpos hbad
  let d := P.move n
  let k := P.bin n
  let side' := newSide side (decide (0≤k))
  let hand := added d side
  change a <+: hand at hprefix
  change a.length<hand.length at hpos
  change hand.drop a.length <+: mark ∧ mark.drop (hand.drop a.length).length <+: finiteTail P (n+1) m side' at hbad
  have hhb : hand.length≤8 := by
    cases side
    · exact (orbitChoice select s n).handBound.1
    · exact (orbitChoice select s n).handBound.2
  have hleg : legal (source (P.row n) side) hand (dest d side)=true := by
    cases side
    · exact P.leftLegal n
    · exact P.rightLegal n
  by_cases ha0 : a=[]
  · subst a
    have E : i=origin := Option.some.inj hwalk
    subst origin
    have hp0 : hand <+: mark := by simpa using hbad.1
    have hp1 : mark.drop hand.length <+: finiteTail P (n+1) m side' := by simpa using hbad.2
    have hmarkTail : mark <+: finiteTail P n (m+1) side := by
      obtain ⟨u,hu⟩ := hp1
      have E := List.prefix_iff_eq_append.mp hp0
      refine ⟨u,?_⟩
      change mark++u=(movePair d k).added side++finiteTail P (n+1) m side'
      rw [added_eq,← hu,← E]
      simp [List.append_assoc,hand]
    have hnmark : mark≠[] := by
      intro h
      have H := mark_length hmark
      rw [h] at H
      simp at H
    obtain ⟨next,hhead⟩ := head_some_of_nonempty hnmark
    obtain ⟨j,hj⟩ := (pair_chain_arm (finite_chain P n (m+1)) side).hasWalk
    have hedge := first_edge_of_prefix hmarkTail hhead hj
    obtain ⟨last,hcens,hactive⟩ := mark_cut_in_census (s:=0) hmark (by omega)
      (by simpa using hhead) (q:=i) rfl hrel hedge
    let c : CutCandidate := ⟨i,mark,0,source (P.row n) side,last⟩
    have hwidth : ratioPossible bounds c (source (P.row n) (!side)) side
        (((seq n).id%419:Int)-419)=true := by simp [c,ratioPossible]
    have hflag := selected_cut_flag select s hsizes hstep hcomplete hres hc hgeom hw hp ha n (m+1) side
      (c:=c) hcens rfl hactive (by simpa [c,CutCandidate.remain] using hnmark)
      (by simpa [c,CutCandidate.remain] using hmarkTail) hwidth
    cases n with
    | zero =>
      have hduty := hinit side i mark hmark hflag
      exact finite_duties_safe P 0 (m+1) _ hduty hmarkTail
    | succ l =>
      have hchild : (seq (l+1)).id=childId (P.row l) (P.move l) (P.bin l) := by
        exact (orbitChoice select s l).geometry.2.2.2.2.2.2.2.1
      change (⟨P.atom (l+1),side,0,i,mark⟩ : Flag)∈(flags[(seq (l+1)).id]?.getD []) at hflag
      rw [hchild] at hflag
      have H := protected_flag_avoided (finite_landing_safe P l (m+1)) hflag rfl
        (zero_fires (f:=(⟨P.atom (l+1),side,0,i,mark⟩ : Flag)) rfl)
      exact H (by simpa using hmarkTail)
  · have hstart : 0<a.length := by
      have H : a.length≠0 := by intro h; exact ha0 (List.length_eq_zero_iff.mp h)
      omega
    have hstart' : a.length<hand.length := hpos
    have hprefix' : hand.take a.length=a := by
      obtain ⟨u,hu⟩ := hprefix
      rw [← hu]; simp
    have hw' : walk (source (P.row n) side) (hand.take a.length)=some origin := by
      rw [hprefix']
      exact physical_prefix_origin hi hrel hleg hprefix ha0 hwalk
    let suf := hand.drop a.length
    let rem := mark.drop suf.length
    have hrem : rem≠[] := by
      have H := mark_length hmark
      have H' : suf.length≤8 := by simp [suf]; omega
      intro E
      have hlen : rem.length=0 := by rw [E]; rfl
      simp [rem,List.length_drop] at hlen
      omega
    obtain ⟨next,hhead⟩ := head_some_of_nonempty hrem
    obtain ⟨j,hj⟩ := legal_child_tail P n m side
    have hpreRem : rem <+: finiteTail P (n+1) m side' := hbad.2
    have hedge : ∃ j, edge (dest d side) next=some j :=
      first_edge_of_prefix hpreRem hhead hj
    have hchosen : ChosenRel rows (seq n) (seq (n+1)) d (orbitChoice select s n).q k :=
      (orbitChoice select s n).geometry
    have hterm : terminalOk (canonicalRow rows (seq n).id) d=true :=
      (orbitChoice select s n).terminal
    obtain ⟨last,hcens,hactive,hwidth,hfire⟩ :=
      chosen_mark_cut_width hwgeom hwshort hwlong hws
        (orbit select s n).property.1.1 (orbit select s (n+1)).property.1.1
        hchosen hterm side hmark hstart hstart' hw' hbad.1 hhead hedge (P.atom (n+1))
    let c : CutCandidate := ⟨origin,mark,suf.length,dest d side,last⟩
    have hsource : c.landing=source (P.row (n+1)) side' :=
      (selected_child_side select s n side).symm
    have hother : source (P.row (n+1)) (!side')=dest d (!side) := by
      have H := selected_child_side select s n (!side)
      have E : newSide (!side) (decide (0≤k)) = !side' := by
        unfold side' newSide
        cases side <;> cases (decide (0≤k)) <;> rfl
      change source (P.row (n+1)) (newSide (!side) (decide (0≤k)))=dest d (!side) at H
      rwa [E] at H
    have hwidth' : ratioPossible bounds c (source (P.row (n+1)) (!side')) side'
        (((seq (n+1)).id%419:Int)-419)=true := by rw [hother]; exact hwidth
    have hflag := selected_cut_flag select s hsizes hstep hcomplete hres hc hgeom hw hp ha
      (n+1) m side' (c:=c) hcens hsource hactive hrem hpreRem hwidth'
    have hchild : (seq (n+1)).id=childId (P.row n) (P.move n) (P.bin n) := by
      exact hchosen.2.2.2.2.2.2.2.1
    change (⟨P.atom (n+1),side',suf.length,origin,mark⟩ : Flag)∈
      (flags[(seq (n+1)).id]?.getD []) at hflag
    rw [hchild] at hflag
    exact protected_flag_avoided (finite_landing_safe P n m) hflag rfl hfire hpreRem

#print axioms cut_candidate_rank_lower_checked
#print axioms cut_candidate_rank_lower
#print axioms empty_root_flags_initial_zero
#print axioms first_edge_of_prefix
#print axioms every_cut_of_exact_census
#print axioms census_id_actual
#print axioms selected_child_side
#print axioms selected_cut_flag
end Berstein.HazelChosenCutJoin19
