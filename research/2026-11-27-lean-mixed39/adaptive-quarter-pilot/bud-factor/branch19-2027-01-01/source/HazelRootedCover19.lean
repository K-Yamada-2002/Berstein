import HazelRootedShape19

namespace Berstein.HazelRootedCover19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19 Berstein.HazelFullWitness19
open Berstein.HazelFineHybrid19 Berstein.HazelMovingPair19 Berstein.HazelMixedCover19
open Berstein.HazelLiveAtoms19 Berstein.HazelLiveNeed19 Berstein.HazelRootedShape19
open Berstein.HazelLocalSchedule19 Berstein.HazelCertificateBinding19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

abbrev RootedMoveCert := Sum MoveCert Unit

def rootedDonor (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level depth : Nat) (box : Box) (don : Donated RootedMoveCert) : Bool :=
  match don.certificate with
  | .inl d => mixedDonor flags bank row masks level box ⟨don.band,d⟩
  | .inr _ => noRooted box.left depth [] || noRooted box.right depth []

theorem rooted_donor_sound {flags : Flags} {bank : Bank} {row : RowData} {masks : RankMasks}
    {level depth : Nat} {box : Box} {don : Donated RootedMoveCert} {a b r x : ℝ}
    (hc : rootedDonor flags bank row masks level depth box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (ha : Encl sides[row.i]!.shape a) (hb : Encl sides[row.j]!.shape b)
    (ra : RootedShape a) (rb : RootedShape b) :
    FullHybridGood flags bank row masks level a b r x := by
  unfold rootedDonor at hc
  split at hc
  · exact mixed_donor_sound hc hbox hx ha hb
  · simp only [Bool.or_eq_true] at hc
    exfalso
    rcases hc with h | h
    · exact no_rooted_sound h hbox.1 ra
    · exact no_rooted_sound h hbox.2.1 rb

theorem rooted_tree_sound {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level depth : Nat} {box : Box} {need : List Band}
    {tree : CoverTree RootedMoveCert} {a b r x : ℝ}
    (hc : check (rootedDonor flags bank row masks level depth) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (ha : Encl sides[row.i]!.shape a) (hb : Encl sides[row.j]!.shape b)
    (ra : RootedShape a) (rb : RootedShape b) :
    FullHybridGood flags bank row masks level a b r x := by
  let G := fun a b r x => Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
     RootedShape a → RootedShape b → FullHybridGood flags bank row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hbox hx h1 h2 r1 r2 => rooted_donor_sound h hbox hx h1 h2 r1 r2)
    hbox hx hc
  exact H ha hb ra rb

theorem rooted_ordinary_tree_masks {row : RowData} {box : Box} {tree : CoverTree RootedMoveCert}
    {need : List Band} {flags : Flags} {bank : Bank} {masks other : RankMasks} {level depth : Nat}
    (hm : monitoredRow row=false) (hl : 0<level) :
    check (rootedDonor flags bank row masks level depth) box need tree =
      check (rootedDonor flags bank row other level depth) box need tree := by
  have E : rootedDonor flags bank row masks level depth = rootedDonor flags bank row other level depth := by
    funext b don
    unfold rootedDonor
    split
    · exact mixed_ordinary_donor_masks hm hl
    · rfl
  rw [E]

def RootedOrdinaryCertificates (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ id z, id<rowCount → z<208 → monitoredRow (canonicalRow rows id)=false →
    atomIn (rows[id]?.getD []) z=true → deletedAtom flags id z=false →
    (∃ tree : CoverTree TraceDonor,
      check (longHybridDonor flags bank (canonicalRow rows id) (packMasks p) 19)
        (canonicalBox (canonicalRow rows id) id) (canonicalNeed rows id) tree=true ∨
      check (longHybridDonor flags bank (canonicalRow rows id) (packMasks p) 19)
        (canonicalBox (canonicalRow rows id) id)
        (liveNeed flags id (rows[id]?.getD [])) tree=true) ∨
    (∃ tree : CoverTree MoveCert,
      check (mixedDonor flags bank (canonicalRow rows id) (packMasks p) 19)
        (canonicalBox (canonicalRow rows id) id) (canonicalNeed rows id) tree=true ∨
      check (mixedDonor flags bank (canonicalRow rows id) (packMasks p) 19)
        (canonicalBox (canonicalRow rows id) id)
        (liveNeed flags id (rows[id]?.getD [])) tree=true) ∨
    (∃ (depth : Nat) (tree : CoverTree RootedMoveCert),
      check (rootedDonor flags bank (canonicalRow rows id) (packMasks p) 19 depth)
        (canonicalBox (canonicalRow rows id) id) (canonicalNeed rows id) tree=true ∨
      check (rootedDonor flags bank (canonicalRow rows id) (packMasks p) 19 depth)
        (canonicalBox (canonicalRow rows id) id)
        (liveNeed flags id (rows[id]?.getD [])) tree=true)

theorem rooted_normal_from_trees {rows : Rows} {p : RankPack}
    {flags : Flags} {bank : Bank} (hfirst : LiveFirstCertificates rows p flags bank)
    (hordinary : RootedOrdinaryCertificates rows p flags bank) :
    RootedNormalCoverage rows p flags bank := by
  intro s hs hlive hroot _
  obtain ⟨ha,hr,h19,hz,hbase,hlo,hhi,hfirstAtom,_⟩ := hs
  have hbox := ha.2.1
  have hA := hbox.1
  have hB := hbox.2.1
  obtain ⟨ra,rb⟩ := rooted_pair_shapes hroot
  cases hm : monitoredRow (s.row rows)
  · rcases hordinary s.node.id s.atom ha.1 hz hm hbase hlive with h | h | h
    · obtain ⟨tree,hcheck⟩ := h
      rcases hcheck with hfull | hlivecheck
      · exact normal_unmonitored_relevel hm hr (full_hybrid_tree hfull hbox ha.2.2 hA hB)
      · exact normal_unmonitored_relevel hm hr (full_hybrid_tree hlivecheck hbox (live_need_covers hbase hlive ⟨hlo,hhi⟩) hA hB)
    · obtain ⟨tree,hcheck⟩ := h
      rcases hcheck with hfull | hlivecheck
      · exact normal_unmonitored_relevel hm hr (mixed_tree_sound hfull hbox ha.2.2 hA hB)
      · exact normal_unmonitored_relevel hm hr (mixed_tree_sound hlivecheck hbox (live_need_covers hbase hlive ⟨hlo,hhi⟩) hA hB)
    · obtain ⟨depth,tree,hcheck⟩ := h
      rcases hcheck with hfull | hlivecheck
      · exact normal_unmonitored_relevel hm hr (rooted_tree_sound hfull hbox ha.2.2 hA hB ra rb)
      · exact normal_unmonitored_relevel hm hr (rooted_tree_sound hlivecheck hbox (live_need_covers hbase hlive ⟨hlo,hhi⟩) hA hB ra rb)
  · have hAtom := hfirstAtom hm
    obtain ⟨tree,hcheck⟩ := hfirst s.node.id s.rank s.atom ha.1 hr h19 hz hm hAtom hlive
    rcases hcheck with hfull | hlivecheck
    · exact full_hybrid_tree hfull hbox (atomIn_covers hAtom ⟨hlo,hhi⟩) hA hB
    · exact full_hybrid_tree hlivecheck hbox (live_need_covers hAtom hlive ⟨hlo,hhi⟩) hA hB

#print axioms rooted_tree_sound
#print axioms rooted_ordinary_tree_masks
#print axioms rooted_normal_from_trees
end Berstein.HazelRootedCover19
