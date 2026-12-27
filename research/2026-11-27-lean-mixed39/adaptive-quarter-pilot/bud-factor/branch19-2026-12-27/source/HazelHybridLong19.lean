import HazelHybridCore19
import HazelLongTerminal19

/-! A direct hybrid donor may use a longer combined hand (up to sixteen,
at most eight on each arm). The original active rank bound is retained;
the checked terminal-suffix rule forces internally starting active
prefixes of a long hand to have length at most two. No old small-rank
digit cap is needed for this sufficient checker. -/
namespace Berstein.HazelHybridLong19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelHybridSafe19 Berstein.HazelProtectRecursive19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def longHybridDonor (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level : Nat) (box : Box) (don : Donated TraceDonor) : Bool :=
  checkDonorLong 16 row box don && rankBandCheck row masks level don.certificate &&
  terminalOk row don.certificate && hybridBand flags bank row don.certificate

def LongHybridGood (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level : Nat) (a b r x : ℝ) : Prop :=
  ∃ d q k, GoodAt row d q k a b r x ∧ d.first≤k ∧ k≤d.last ∧
    rankBandCheck row masks level d=true ∧ terminalOk row d=true ∧
    hybridBand flags bank row d=true

theorem long_hybrid_donor_sound {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {don : Donated TraceDonor}
    {a b r x : ℝ} (hc : longHybridDonor flags bank row masks level box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    LongHybridGood flags bank row masks level a b r x := by
  unfold longHybridDonor at hc
  simp only [Bool.and_eq_true] at hc
  obtain ⟨⟨⟨hg,hr⟩,ht⟩,hf⟩ := hc
  obtain ⟨q,k,hgood,hl,hh⟩ := checkDonorLong_sound_witness hg hbox hx hS1 hS2
  exact ⟨don.certificate,q,k,hgood,hl,hh,hr,ht,hf⟩

theorem long_hybrid_tree_sound {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : check (longHybridDonor flags bank row masks level) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    LongHybridGood flags bank row masks level a b r x := by
  let G := fun a b r x =>
    Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    LongHybridGood flags bank row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => long_hybrid_donor_sound h hb hx h1 h2)
    hbox hx hc
  exact H hS1 hS2

#print axioms long_hybrid_donor_sound
#print axioms long_hybrid_tree_sound
end Berstein.HazelHybridLong19
