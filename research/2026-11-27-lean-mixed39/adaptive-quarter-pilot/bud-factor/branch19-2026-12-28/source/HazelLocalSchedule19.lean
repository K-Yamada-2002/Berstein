import HazelChosenPath19
import HazelLongTerminal19

/-! Build one global corrected schedule from a total LOCAL selector.
A state explicitly records its chosen elementary atom, rank and all
carried duties. Local selection is the only missing coverage premise;
no pre-existing infinite path or future-safe bank tail is assumed. -/
namespace Berstein.HazelLocalSchedule19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelScheduledDuties19
open Berstein.HazelScheduledPhysical19 Berstein.HazelScheduledStream19
open Berstein.HazelChosenPath19 Berstein.HazelLandingSafety19
open Berstein.HazelPath35 Berstein.HazelPathStream19
open Filter
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

structure Cell where
  node : Node
  rank : Nat
  atom : Nat
  duties : List Duty

def Cell.row (rows : Rows) (s : Cell) : RowData := canonicalRow rows s.node.id

def Cell.Valid (rows : Rows) (p : RankPack) (s : Cell) : Prop :=
  Admissible rows s.node ∧ 0<s.rank ∧ s.rank≤19 ∧
  s.atom<208 ∧ atomIn (rows[s.node.id]?.getD []) s.atom=true ∧
  (s.atom:ℝ)/208≤s.node.x ∧ s.node.x≤((s.atom:ℝ)+1)/208 ∧
  (monitoredRow (s.row rows)=true →
    atomIn ((packFirst p s.rank)[s.node.id]?.getD []) s.atom=true) ∧
  (∀ d∈s.duties, d.word≠[])

structure Selection (rows : Rows) (p : RankPack) (flags : Flags) (ready : Cell → Prop) (s : Cell) where
  dst : Cell
  valid : dst.Valid rows p ∧ ready dst
  d : TraceDonor
  q : ℝ
  k : Int
  geometry : ChosenRel rows s.node dst.node d q k
  adopted : bandLo (s.row rows) d k≤dst.atom ∧ dst.atom<bandHi (s.row rows) d k
  handBound : d.left.length≤8 ∧ d.right.length≤8
  terminal : terminalOk (s.row rows) d=true
  followBound : follow (s.row rows) d<s.rank
  costBound : 0<cost (s.row rows) d → dst.rank≤s.rank-cost (s.row rows) d
  carries : ∃ next, advanceSafe d k (prune (s.row rows) s.rank s.duties)=some next ∧
    ∀ duty∈next, duty∈dst.duties
  landings : ∀ duty∈landingDuties flags (s.row rows) d k dst.atom, duty∈dst.duties

abbrev Selector (rows : Rows) (p : RankPack) (flags : Flags) (ready : Cell → Prop) :=
  ∀ s, s.Valid rows p ∧ ready s → Nonempty (Selection rows p flags ready s)

theorem selection_legal {rows : Rows} {p : RankPack} {flags : Flags} {ready : Cell → Prop} {s : Cell}
    (c : Selection rows p flags ready s) :
    legal (s.row rows).i c.d.left c.d.i=true ∧ legal (s.row rows).j c.d.right c.d.j=true := by
  have h := c.geometry
  unfold ChosenRel at h
  obtain ⟨_,_,_,_,hl,hr,_,_,_,_,_,_,_⟩ := h
  exact ⟨hl,hr⟩

theorem selection_child {rows : Rows} {p : RankPack} {flags : Flags} {ready : Cell → Prop} {s : Cell}
    (c : Selection rows p flags ready s) :
    (c.dst.row rows).i=(if c.k<0 then c.d.i else c.d.j) ∧
    (c.dst.row rows).j=(if c.k<0 then c.d.j else c.d.i) := by
  have h := c.geometry
  unfold ChosenRel at h
  obtain ⟨hi,hj,hk1,hk2,_,_,_,hid,_,_,_,_,_⟩ := h
  let row := s.row rows
  have H := rowId_structure hi hj (actualParity_lt row c.d) ⟨hk1,hk2⟩
  change c.dst.node.id=rowId c.k c.d.i c.d.j (actualParity row c.d) at hid
  unfold Cell.row canonicalRow
  simp only
  rw [hid]
  exact ⟨H.2.1,H.2.2.1⟩

noncomputable def chosen {rows : Rows} {p : RankPack} {flags : Flags} {ready : Cell → Prop}
    (select : Selector rows p flags ready) (s : {s : Cell // s.Valid rows p ∧ ready s}) :
    Selection rows p flags ready s.val := Classical.choice (select s.val s.property)

noncomputable def orbit {rows : Rows} {p : RankPack} {flags : Flags} {ready : Cell → Prop}
    (select : Selector rows p flags ready) (s : {s : Cell // s.Valid rows p ∧ ready s}) :
    Nat → {s : Cell // s.Valid rows p ∧ ready s}
  | 0 => s
  | n+1 => let c := chosen select (orbit select s n)
           ⟨c.dst,c.valid⟩

noncomputable def orbitChoice {rows : Rows} {p : RankPack} {flags : Flags} {ready : Cell → Prop}
    (select : Selector rows p flags ready) (s : {s : Cell // s.Valid rows p ∧ ready s}) (n : Nat) :
    Selection rows p flags ready (orbit select s n).val :=
  chosen select (orbit select s n)

noncomputable def makeSchedule {rows : Rows} {p : RankPack} {flags : Flags} {ready : Cell → Prop}
    (select : Selector rows p flags ready) (s : {s : Cell // s.Valid rows p ∧ ready s}) : ScheduledPath flags where
  row n := (orbit select s n).val.row rows
  rank n := (orbit select s n).val.rank
  duty n := (orbit select s n).val.duties
  move n := (orbitChoice select s n).d
  bin n := (orbitChoice select s n).k
  atom n := (orbit select s n).val.atom
  validLeft n := (canonical_states (rows:=rows) (orbit select s n).property.1.1.1).1
  validRight n := (canonical_states (rows:=rows) (orbit select s n).property.1.1.1).2
  positive n := (orbit select s n).property.1.2.1
  leftLegal n := (selection_legal (orbitChoice select s n)).1
  rightLegal n := (selection_legal (orbitChoice select s n)).2
  childLeft n := (selection_child (orbitChoice select s n)).1
  childRight n := (selection_child (orbitChoice select s n)).2
  follows n := (orbitChoice select s n).followBound
  descends n := (orbitChoice select s n).costBound
  dutyNonempty n := (orbit select s n).property.1.2.2.2.2.2.2.2.2
  carries n := (orbitChoice select s n).carries
  landings n := (orbitChoice select s n).landings

/-- The same local choice produces the pair words, not a second
existential choice of a donor. Consequently all of the scheduled
duty and stream lemmas apply to this physical realization. -/
theorem selected_physical_path {rows : Rows} {p : RankPack} {flags : Flags} {ready : Cell → Prop}
    (select : Selector rows p flags ready) (s : {s : Cell // s.Valid rows p ∧ ready s})
    {w0 : PairWords} (h0 : PairInv rows s.val.node w0) :
    let P := makeSchedule select s
    let seq := fun n => (orbit select s n).val.node
    ∃ w : Nat → PairWords, w 0=w0 ∧
      (∀ n, PairInv rows (seq n) (w n)) ∧
      (∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1))) ∧
      SameAppend P w ∧
      Tendsto (fun n => (w n).left.length) atTop atTop ∧
      Tendsto (fun n => (w n).right.length) atTop atTop := by
  classical
  let seq := fun n => (orbit select s n).val.node
  let P := makeSchedule select s
  have hs (n : Nat) : Admissible rows (seq n) := (orbit select s n).property.1.1
  let step (n : Nat) (w : {w : PairWords // PairInv rows (seq n) w}) :
      {w : PairWords // PairInv rows (seq (n+1)) w} :=
    ⟨Classical.choose (chosen_physical_step (hs n) (orbitChoice select s n).geometry w.property),
      (Classical.choose_spec (chosen_physical_step (hs n) (orbitChoice select s n).geometry w.property)).1⟩
  let ws : (n : Nat) → {w : PairWords // PairInv rows (seq n) w} :=
    Nat.rec ⟨w0,h0⟩ step
  let w := fun n => (ws n).val
  have hw (n : Nat) : PairInv rows (seq n) (w n) := (ws n).property
  have hp (n : Nat) : PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1)) :=
    (Classical.choose_spec (chosen_physical_step (hs n)
      (orbitChoice select s n).geometry (ws n).property)).2.1
  have ha : SameAppend P w := by
    intro n
    exact (Classical.choose_spec (chosen_physical_step (hs n)
      (orbitChoice select s n).geometry (ws n).property)).2.2.1
  obtain ⟨hl,hr⟩ := path_growth hs hp hw
  exact ⟨w,rfl,hw,hp,ha,hl,hr⟩

#print axioms makeSchedule
#print axioms selected_physical_path
end Berstein.HazelLocalSchedule19
