import HazelAuxConditionedR13

namespace Berstein.HazelAuxMixedCoverR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelAuxDonorR13 Berstein.HazelAuxGraphR13
open Berstein.HazelAuxConditionedR13

inductive AuxMoveCert
  | ordinary (d : TraceDonor)
  | conditioned (d : TraceDonor) (bins : Array (List (Donated TraceDonor)))

def checkAuxMove (row : RowData) (box : Box) (don : Donated AuxMoveCert) : Bool :=
  match don.certificate with
  | .ordinary d => checkAuxDonor row box ⟨don.band,d⟩
  | .conditioned d bins => checkAuxConditioned row box d don.band bins

theorem check_aux_move_sound {row : RowData} {box : Box} {don : Donated AuxMoveCert} {a b r x : ℝ}
    (hc : checkAuxMove row box don=true) (hbox : InBox box a b r)
    (hx : Contains don.band x) (ha : Encl (shape row.i) a) (hb : Encl (shape row.j) b) :
    ∃ d, AuxGood row d a b r x := by
  obtain ⟨band,c⟩ := don
  cases c with
  | ordinary d => exact ⟨d,check_aux_donor_sound hc hbox hx ha hb⟩
  | conditioned d bins => exact conditioned_aux_sound hc hbox hx ha hb

theorem check_aux_mixed_tree_sound {row : RowData} {box : Box} {need : List Band}
    {tree : CoverTree AuxMoveCert} {a b r x : ℝ}
    (hc : check (checkAuxMove row) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (ha : Encl (shape row.i) a) (hb : Encl (shape row.j) b) :
    ∃ d, AuxGood row d a b r x := by
  let G := fun a b r x => Encl (shape row.i) a → Encl (shape row.j) b →
    ∃ d, AuxGood row d a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => check_aux_move_sound h hb hx h1 h2) hbox hx hc
  exact H ha hb

#print axioms check_aux_move_sound
#print axioms check_aux_mixed_tree_sound
end Berstein.HazelAuxMixedCoverR13
