import HazelStateTrim19
namespace Berstein.HazelTrimmedStateCover19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelProtectOne19 Berstein.HazelHybridSafe19
open Berstein.HazelFullWitness19 Berstein.HazelMixedCover19 Berstein.HazelStateCover19
open Berstein.HazelRootedShape19 Berstein.HazelStateShape19 Berstein.HazelStateTrim19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

abbrev TrimCert := Sum StateMoveCert (Sum MoveCert Unit)

def trimDonor (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level depth : Nat) (box : Box) (don : Donated TrimCert) : Bool :=
  match don.certificate with
  | .inl d => stateDonor flags bank row masks level depth box ⟨don.band,d⟩
  | .inr (.inl d) => stateTrimmedDonor flags bank row masks level depth box ⟨don.band,d⟩
  | .inr (.inr _) => (stateTrimBox row box depth).isNone

theorem trim_donor_sound {flags : Flags} {bank : Bank} {row : RowData} {masks : RankMasks}
    {level depth : Nat} {box : Box} {don : Donated TrimCert} {a b r x : ℝ}
    (hc : trimDonor flags bank row masks level depth box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (ha : Encl sides[row.i]!.shape a) (hb : Encl sides[row.j]!.shape b)
    (ra : RootedShape a) (rb : RootedShape b) (sa : StateShape row.i a) (sb : StateShape row.j b) :
    FullHybridGood flags bank row masks level a b r x := by
  unfold trimDonor at hc
  split at hc
  · exact state_donor_sound hc hbox hx ha hb ra rb sa sb
  · exact state_trimmed_donor_sound hc hbox hx ha hb ra rb sa sb
  · obtain ⟨box',he,_⟩ := state_trim_box_sound (depth:=depth) hbox ra rb sa sb
    simp [he] at hc

theorem trim_tree_sound {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level depth : Nat} {box : Box} {need : List Band}
    {tree : CoverTree TrimCert} {a b r x : ℝ}
    (hc : check (trimDonor flags bank row masks level depth) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (ha : Encl sides[row.i]!.shape a) (hb : Encl sides[row.j]!.shape b)
    (ra : RootedShape a) (rb : RootedShape b) (sa : StateShape row.i a) (sb : StateShape row.j b) :
    FullHybridGood flags bank row masks level a b r x := by
  let G := fun a b r x => Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    RootedShape a → RootedShape b → StateShape row.i a → StateShape row.j b →
    FullHybridGood flags bank row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hbox hx h1 h2 r1 r2 s1 s2 => trim_donor_sound h hbox hx h1 h2 r1 r2 s1 s2)
    hbox hx hc
  exact H ha hb ra rb sa sb

theorem trim_ordinary_tree_masks {row : RowData} {box : Box} {tree : CoverTree TrimCert}
    {need : List Band} {flags : Flags} {bank : Bank} {masks other : RankMasks} {level depth : Nat}
    (hm : monitoredRow row=false) (hl : 0<level) :
    check (trimDonor flags bank row masks level depth) box need tree =
      check (trimDonor flags bank row other level depth) box need tree := by
  have E : trimDonor flags bank row masks level depth = trimDonor flags bank row other level depth := by
    funext b don
    unfold trimDonor
    split
    · exact state_ordinary_donor_masks hm hl
    · unfold stateTrimmedDonor
      split
      · rfl
      · exact mixed_ordinary_donor_masks hm hl
    · rfl
  rw [E]

#print axioms trim_tree_sound
#print axioms trim_ordinary_tree_masks
end Berstein.HazelTrimmedStateCover19
