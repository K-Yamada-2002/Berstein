import HazelFullWitness19
import HazelFineDonor19

/-! Retain exact adopted band boundaries and the complete donor
conditions when passing from a checked covering tree to its local
geometric witness. This also transports the older short hybrid
certificates into the longer common policy. -/
namespace Berstein.HazelFineHybrid19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19
open Berstein.HazelHybridLong19 Berstein.HazelFullWitness19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 16000000

def fineHybridDonor (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level : Nat) (box : Box) (don : Donated TraceDonor) : Bool :=
  checkDonorFine 16 row box don && rankBandCheck row masks level don.certificate &&
  terminalOk row don.certificate && hybridBand flags bank row don.certificate

def eitherHybridDonor (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level : Nat) (box : Box) (don : Donated TraceDonor) : Bool :=
  longHybridDonor flags bank row masks level box don ||
    fineHybridDonor flags bank row masks level box don

theorem fine_band_valid {limit : Nat} {row : RowData} {box : Box} {don : Donated TraceDonor}
    (h : checkDonorFine limit row box don=true) :
    don.certificate.band.1<don.certificate.band.2 ∧ don.certificate.band.2≤208 := by
  unfold checkDonorFine at h
  simp only [Bool.and_eq_true,decide_eq_true_eq] at h
  aesop

theorem fine_hand_valid {limit : Nat} {row : RowData} {box : Box} {don : Donated TraceDonor}
    (h : checkDonorFine limit row box don=true) :
    don.certificate.left.length≤8 ∧ don.certificate.right.length≤8 := by
  unfold checkDonorFine at h
  simp only [Bool.and_eq_true,decide_eq_true_eq] at h
  aesop

theorem full_fine_donor {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {don : Donated TraceDonor}
    {a b r x : ℝ} (hc : fineHybridDonor flags bank row masks level box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    FullHybridGood flags bank row masks level a b r x := by
  obtain ⟨⟨⟨hg,hr⟩,ht⟩,hf⟩ := (Bool.and_eq_true_iff.mp hc).imp_left
    (fun H => (Bool.and_eq_true_iff.mp H).imp_left Bool.and_eq_true_iff.mp)
  obtain ⟨q,k,hgood,hl,hh⟩ := checkDonorFine_sound_witness hg hbox hx hS1 hS2
  obtain ⟨hb1,hb2⟩ := fine_band_valid hg
  exact ⟨don.certificate,q,k,hgood,hl,hh,hb1,hb2,fine_hand_valid hg,hr,ht,hf⟩

theorem full_either_donor {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {don : Donated TraceDonor}
    {a b r x : ℝ} (hc : eitherHybridDonor flags bank row masks level box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    FullHybridGood flags bank row masks level a b r x := by
  simp only [eitherHybridDonor,Bool.or_eq_true] at hc
  rcases hc with h | h
  · exact full_hybrid_donor h hbox hx hS1 hS2
  · exact full_fine_donor h hbox hx hS1 hS2

theorem full_either_tree {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : check (eitherHybridDonor flags bank row masks level) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    FullHybridGood flags bank row masks level a b r x := by
  let G := fun a b r x => Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    FullHybridGood flags bank row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => full_either_donor h hb hx h1 h2) hbox hx hc
  exact H hS1 hS2


#print axioms full_either_tree
end Berstein.HazelFineHybrid19
