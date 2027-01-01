import HazelStateShape19

namespace Berstein.HazelStateCover19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19 Berstein.HazelFullWitness19
open Berstein.HazelMixedCover19 Berstein.HazelRootedCover19 Berstein.HazelRootedTrim19
open Berstein.HazelLiveAtoms19 Berstein.HazelLiveNeed19 Berstein.HazelRootedShape19
open Berstein.HazelStateShape19 Berstein.HazelLocalSchedule19 Berstein.HazelCertificateBinding19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

abbrev StateMoveCert := Sum RootedMoveCert (Sum MoveCert Unit)

def stateDonor (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level depth : Nat) (box : Box) (don : Donated StateMoveCert) : Bool :=
  match don.certificate with
  | .inl d => rootedDonor flags bank row masks level depth box ⟨don.band,d⟩
  | .inr (.inl d) => trimmedDonor flags bank row masks level depth box ⟨don.band,d⟩
  | .inr (.inr _) => stateNo box.left depth [] (relatedStates row.i) ||
      stateNo box.right depth [] (relatedStates row.j)

theorem state_donor_sound {flags : Flags} {bank : Bank} {row : RowData} {masks : RankMasks}
    {level depth : Nat} {box : Box} {don : Donated StateMoveCert} {a b r x : ℝ}
    (hc : stateDonor flags bank row masks level depth box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (ha : Encl sides[row.i]!.shape a) (hb : Encl sides[row.j]!.shape b)
    (ra : RootedShape a) (rb : RootedShape b) (sa : StateShape row.i a) (sb : StateShape row.j b) :
    FullHybridGood flags bank row masks level a b r x := by
  unfold stateDonor at hc
  split at hc
  · exact rooted_donor_sound hc hbox hx ha hb ra rb
  · exact trimmed_donor_sound hc hbox hx ha hb ra rb
  · simp only [Bool.or_eq_true] at hc
    exfalso
    rcases hc with h|h
    · exact state_no_sound h hbox.1 sa
    · exact state_no_sound h hbox.2.1 sb

theorem state_tree_sound {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level depth : Nat} {box : Box} {need : List Band}
    {tree : CoverTree StateMoveCert} {a b r x : ℝ}
    (hc : check (stateDonor flags bank row masks level depth) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (ha : Encl sides[row.i]!.shape a) (hb : Encl sides[row.j]!.shape b)
    (ra : RootedShape a) (rb : RootedShape b) (sa : StateShape row.i a) (sb : StateShape row.j b) :
    FullHybridGood flags bank row masks level a b r x := by
  let G := fun a b r x => Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    RootedShape a → RootedShape b → StateShape row.i a → StateShape row.j b →
    FullHybridGood flags bank row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hbox hx h1 h2 r1 r2 s1 s2 => state_donor_sound h hbox hx h1 h2 r1 r2 s1 s2)
    hbox hx hc
  exact H ha hb ra rb sa sb

theorem rooted_ordinary_donor_masks {row : RowData} {box : Box} {don : Donated RootedMoveCert}
    {flags : Flags} {bank : Bank} {masks other : RankMasks} {level depth : Nat}
    (hm : monitoredRow row=false) (hl : 0<level) :
    rootedDonor flags bank row masks level depth box don =
      rootedDonor flags bank row other level depth box don := by
  unfold rootedDonor
  split
  · exact mixed_ordinary_donor_masks hm hl
  · rfl

theorem state_ordinary_donor_masks {row : RowData} {box : Box} {don : Donated StateMoveCert}
    {flags : Flags} {bank : Bank} {masks other : RankMasks} {level depth : Nat}
    (hm : monitoredRow row=false) (hl : 0<level) :
    stateDonor flags bank row masks level depth box don =
      stateDonor flags bank row other level depth box don := by
  unfold stateDonor
  split
  · exact rooted_ordinary_donor_masks hm hl
  · unfold trimmedDonor
    split
    · rfl
    · exact mixed_ordinary_donor_masks hm hl
  · rfl

theorem state_ordinary_tree_masks {row : RowData} {box : Box} {tree : CoverTree StateMoveCert}
    {need : List Band} {flags : Flags} {bank : Bank} {masks other : RankMasks} {level depth : Nat}
    (hm : monitoredRow row=false) (hl : 0<level) :
    check (stateDonor flags bank row masks level depth) box need tree =
      check (stateDonor flags bank row other level depth) box need tree := by
  have E : stateDonor flags bank row masks level depth = stateDonor flags bank row other level depth := by
    funext b don
    exact state_ordinary_donor_masks hm hl
  rw [E]

/-- A single predicate for ordinary or ranked normal rows, retaining the
old full/live tree as an alternative. New stateful mixed trees are
sufficient only for the actual finite state histories. -/
def RowCertificates (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank)
    (id level : Nat) (runs : Runs) : Prop :=
  let row := canonicalRow rows id
  let box := canonicalBox row id
  (∃ tree : CoverTree TraceDonor,
     check (longHybridDonor flags bank row (packMasks p) level) box (toBands runs) tree=true ∨
     check (longHybridDonor flags bank row (packMasks p) level) box (liveNeed flags id runs) tree=true) ∨
  (∃ (depth : Nat) (tree : CoverTree StateMoveCert),
     check (stateDonor flags bank row (packMasks p) level depth) box (toBands runs) tree=true ∨
     check (stateDonor flags bank row (packMasks p) level depth) box (liveNeed flags id runs) tree=true)

def StateFirstCertificates (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ id r z, id<rowCount → 0<r → r≤19 → z<208 →
    monitoredRow (canonicalRow rows id)=true →
    atomIn ((packFirst p r)[id]?.getD []) z=true → deletedAtom flags id z=false →
    RowCertificates rows p flags bank id r ((packFirst p r)[id]?.getD [])

def StateOrdinaryCertificates (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ id z, id<rowCount → z<208 → monitoredRow (canonicalRow rows id)=false →
    atomIn (rows[id]?.getD []) z=true → deletedAtom flags id z=false →
    RowCertificates rows p flags bank id 19 (rows[id]?.getD [])

theorem state_normal_from_trees {rows : Rows} {p : RankPack}
    {flags : Flags} {bank : Bank} (hfirst : StateFirstCertificates rows p flags bank)
    (hordinary : StateOrdinaryCertificates rows p flags bank) :
    StatefulNormalCoverage rows p flags bank := by
  intro s hs hlive hstate _
  obtain ⟨ha,hr,h19,hz,hbase,hlo,hhi,hfirstAtom,_⟩ := hs
  have hbox := ha.2.1
  have hA := hbox.1
  have hB := hbox.2.1
  obtain ⟨ra,rb⟩ := rooted_pair_shapes (stateful_rooted hstate)
  obtain ⟨sa,sb⟩ := stateful_shapes hstate
  cases hm : monitoredRow (s.row rows)
  · rcases hordinary s.node.id s.atom ha.1 hz hm hbase hlive with h|h
    · obtain ⟨tree,hcheck⟩ := h
      rcases hcheck with hfull | hlivecheck
      · exact normal_unmonitored_relevel hm hr (full_hybrid_tree hfull hbox (atomIn_covers hbase ⟨hlo,hhi⟩) hA hB)
      · exact normal_unmonitored_relevel hm hr (full_hybrid_tree hlivecheck hbox (live_need_covers hbase hlive ⟨hlo,hhi⟩) hA hB)
    · obtain ⟨depth,tree,hcheck⟩ := h
      rcases hcheck with hfull | hlivecheck
      · exact normal_unmonitored_relevel hm hr (state_tree_sound hfull hbox (atomIn_covers hbase ⟨hlo,hhi⟩) hA hB ra rb sa sb)
      · exact normal_unmonitored_relevel hm hr (state_tree_sound hlivecheck hbox (live_need_covers hbase hlive ⟨hlo,hhi⟩) hA hB ra rb sa sb)
  · have hAtom := hfirstAtom hm
    rcases hfirst s.node.id s.rank s.atom ha.1 hr h19 hz hm hAtom hlive with h|h
    · obtain ⟨tree,hcheck⟩ := h
      rcases hcheck with hfull | hlivecheck
      · exact full_hybrid_tree hfull hbox (atomIn_covers hAtom ⟨hlo,hhi⟩) hA hB
      · exact full_hybrid_tree hlivecheck hbox (live_need_covers hAtom hlive ⟨hlo,hhi⟩) hA hB
    · obtain ⟨depth,tree,hcheck⟩ := h
      rcases hcheck with hfull | hlivecheck
      · exact state_tree_sound hfull hbox (atomIn_covers hAtom ⟨hlo,hhi⟩) hA hB ra rb sa sb
      · exact state_tree_sound hlivecheck hbox (live_need_covers hAtom hlive ⟨hlo,hhi⟩) hA hB ra rb sa sb

#print axioms state_tree_sound
#print axioms state_ordinary_tree_masks
#print axioms state_normal_from_trees
end Berstein.HazelStateCover19
