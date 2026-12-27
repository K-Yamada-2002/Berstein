import HazelDirectSafe19

/-! The only relaxation of a direct safe cover: a fired flag may land
in a whole atom for which the previously checked protection bank
supplies *that very duty*. The chosen future must follow that bank's
actual protection strategy. An unconditional deletion is never a
bank duty and cannot be admitted. -/
namespace Berstein.HazelHybridSafe19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelProtectOne19 Berstein.HazelDuties35
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

abbrev Bank := Array (List (Nat × List Duty))

def bankHas (bank : Bank) (id z : Nat) (d : Duty) : Bool :=
  (bank[id]?.getD []).any fun p => decide (p.1=z) && p.2.contains d

def hybridRow (flags : Flags) (bank : Bank) (row : RowData) (d : TraceDonor) (k : Int) : Bool :=
  (flags[childId row d k]?.getD []).all fun f =>
    if decide (bandLo row d k≤f.z ∧ f.z<bandHi row d k) && fires row d k f then
      !f.word.isEmpty && bankHas bank (childId row d k) f.z ⟨f.side,f.word.drop f.s⟩
    else true

def hybridBand (flags : Flags) (bank : Bank) (row : RowData) (d : TraceDonor) : Bool :=
  (List.range (d.last-d.first+1).toNat).all fun j => hybridRow flags bank row d (d.first+j)

def hybridDonor (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks) (level : Nat)
    (box : Box) (don : Donated TraceDonor) : Bool :=
  cappedRankDonor row masks level box don && hybridBand flags bank row don.certificate

def HybridGood (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks) (level : Nat)
    (a b r x : ℝ) : Prop :=
  ∃ d q k, GoodAt row d q k a b r x ∧ d.first≤k ∧ k≤d.last ∧
    d.left.length+d.right.length≤min 8 (level+3) ∧
    rankBandCheck row masks level d=true ∧ hybridBand flags bank row d=true

theorem hybrid_donor_sound {flags : Flags} {bank : Bank} {row : RowData} {masks : RankMasks}
    {level : Nat} {box : Box} {don : Donated TraceDonor} {a b r x : ℝ}
    (hc : hybridDonor flags bank row masks level box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    HybridGood flags bank row masks level a b r x := by
  obtain ⟨hcap,hflag⟩ := Bool.and_eq_true_iff.mp hc
  obtain ⟨hRank,hCap⟩ := Bool.and_eq_true_iff.mp hcap
  obtain ⟨hOrd,hBand⟩ := Bool.and_eq_true_iff.mp hRank
  obtain ⟨q,k,hgood,hl,hh⟩ := checkDonor_sound_witness hOrd hbox hx hS1 hS2
  exact ⟨don.certificate,q,k,hgood,hl,hh,of_decide_eq_true hCap,hBand,hflag⟩

theorem hybrid_tree_sound {flags : Flags} {bank : Bank} {row : RowData} {masks : RankMasks}
    {level : Nat} {box : Box} {need : List Band} {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : check (hybridDonor flags bank row masks level) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    HybridGood flags bank row masks level a b r x := by
  let G := fun a b r x =>
    Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    HybridGood flags bank row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => hybrid_donor_sound h hb hx h1 h2)
    hbox hx hc
  exact H hS1 hS2

#print axioms hybrid_donor_sound
#print axioms hybrid_tree_sound
end Berstein.HazelHybridSafe19
