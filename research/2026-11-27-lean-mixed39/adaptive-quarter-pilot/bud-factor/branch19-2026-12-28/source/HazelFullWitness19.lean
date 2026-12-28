import HazelLocalSchedule19
import HazelHybridLong19

/-! Retain exact adopted band boundaries and the complete donor
conditions when passing from a checked covering tree to its local
geometric witness. This also transports the older short hybrid
certificates into the longer common policy. -/
namespace Berstein.HazelFullWitness19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19
open Berstein.HazelHybridLong19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 16000000

theorem long_band_valid {limit : Nat} {row : RowData} {box : Box} {don : Donated TraceDonor}
    (h : checkDonorLong limit row box don=true) :
    don.certificate.band.1<don.certificate.band.2 ∧ don.certificate.band.2≤208 := by
  unfold checkDonorLong at h
  simp only [Bool.and_eq_true,decide_eq_true_eq] at h
  aesop

theorem long_hand_valid {limit : Nat} {row : RowData} {box : Box} {don : Donated TraceDonor}
    (h : checkDonorLong limit row box don=true) :
    don.certificate.left.length≤8 ∧ don.certificate.right.length≤8 := by
  unfold checkDonorLong at h
  simp only [Bool.and_eq_true,decide_eq_true_eq] at h
  aesop

theorem short_donor_long {row : RowData} {box : Box} {don : Donated TraceDonor}
    (h : checkDonor row box don=true) : checkDonorLong 16 row box don=true := by
  unfold checkDonorLong checkDonor at *
  simp only [Bool.and_eq_true,decide_eq_true_eq] at *
  aesop (add safe (by omega))

theorem short_terminal {row : RowData} {box : Box} {don : Donated TraceDonor}
    (h : checkDonor row box don=true) : terminalOk row don.certificate=true := by
  have H : don.certificate.left.length+don.certificate.right.length≤8 := by
    unfold checkDonor at h
    simp only [Bool.and_eq_true,decide_eq_true_eq] at h
    aesop
  simp [terminalOk,H]

theorem hybrid_short_long {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {don : Donated TraceDonor}
    (h : hybridDonor flags bank row masks level box don=true) :
    longHybridDonor flags bank row masks level box don=true := by
  obtain ⟨⟨⟨hg,hr⟩,_⟩,hf⟩ := (Bool.and_eq_true_iff.mp h).imp_left
    (fun H => (Bool.and_eq_true_iff.mp H).imp_left Bool.and_eq_true_iff.mp)
  exact Bool.and_eq_true_iff.mpr ⟨Bool.and_eq_true_iff.mpr
    ⟨Bool.and_eq_true_iff.mpr ⟨short_donor_long hg,hr⟩,short_terminal hg⟩,hf⟩

def FullHybridGood (flags : Flags) (bank : Bank) (row : RowData)
    (masks : RankMasks) (level : Nat) (a b r x : ℝ) : Prop :=
  ∃ d q k, GoodAt row d q k a b r x ∧ d.first≤k ∧ k≤d.last ∧
    d.band.1<d.band.2 ∧ d.band.2≤208 ∧
    (d.left.length≤8 ∧ d.right.length≤8) ∧ rankBandCheck row masks level d=true ∧
    terminalOk row d=true ∧ hybridBand flags bank row d=true

theorem full_hybrid_donor {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {don : Donated TraceDonor}
    {a b r x : ℝ} (hc : longHybridDonor flags bank row masks level box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    FullHybridGood flags bank row masks level a b r x := by
  obtain ⟨⟨⟨hg,hr⟩,ht⟩,hf⟩ := (Bool.and_eq_true_iff.mp hc).imp_left
    (fun H => (Bool.and_eq_true_iff.mp H).imp_left Bool.and_eq_true_iff.mp)
  obtain ⟨q,k,hgood,hl,hh⟩ := checkDonorLong_sound_witness hg hbox hx hS1 hS2
  obtain ⟨hb1,hb2⟩ := long_band_valid hg
  exact ⟨don.certificate,q,k,hgood,hl,hh,hb1,hb2,long_hand_valid hg,hr,ht,hf⟩

theorem full_hybrid_tree {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : check (longHybridDonor flags bank row masks level) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    FullHybridGood flags bank row masks level a b r x := by
  let G := fun a b r x => Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    FullHybridGood flags bank row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => full_hybrid_donor h hb hx h1 h2) hbox hx hc
  exact H hS1 hS2

def FullRecursiveGood (grid : RankGrid) (accepted : JobKey → Bool) (flags : Flags)
    (row : RowData) (rank : Nat) (ps : List Duty) (a b r x : ℝ) : Prop :=
  ∃ d q k, GoodAt row d q k a b r x ∧ d.first≤k ∧ k≤d.last ∧
    d.band.1<d.band.2 ∧ d.band.2≤208 ∧
    (d.left.length≤8 ∧ d.right.length≤8) ∧ follow row d<rank ∧
    checkChild grid accepted flags row rank ps d k=true ∧ terminalOk row d=true

theorem full_recursive_donor {limit : Nat} {grid : RankGrid} {accepted : JobKey → Bool}
    {flags : Flags} {row : RowData} {rank : Nat} {ps : List Duty} {box : Box}
    {don : Donated TraceDonor} {a b r x : ℝ}
    (hc : checkLongRecursive limit grid accepted flags row rank ps box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    FullRecursiveGood grid accepted flags row rank ps a b r x := by
  obtain ⟨hrec,ht⟩ := Bool.and_eq_true_iff.mp hc
  obtain ⟨⟨ho,hf⟩,hchild⟩ := (Bool.and_eq_true_iff.mp hrec).imp_left Bool.and_eq_true_iff.mp
  obtain ⟨q,k,hgood,hl,hh⟩ := checkDonorLong_sound_witness ho hbox hx hS1 hS2
  obtain ⟨hb1,hb2⟩ := long_band_valid ho
  let j := (k-don.certificate.first).toNat
  have hj : j<(don.certificate.last-don.certificate.first+1).toNat := by dsimp [j]; omega
  have he : don.certificate.first+(j:Int)=k := by dsimp [j]; omega
  refine ⟨don.certificate,q,k,hgood,hl,hh,hb1,hb2,long_hand_valid ho,of_decide_eq_true hf,?_,ht⟩
  rw [← he]
  exact List.all_eq_true.mp hchild j (List.mem_range.mpr hj)

theorem full_recursive_tree {limit : Nat} {grid : RankGrid} {accepted : JobKey → Bool}
    {flags : Flags} {row : RowData} {rank : Nat} {ps : List Duty}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : check (checkLongRecursive limit grid accepted flags row rank ps) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    FullRecursiveGood grid accepted flags row rank ps a b r x := by
  let G := fun a b r x => Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    FullRecursiveGood grid accepted flags row rank ps a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => full_recursive_donor h hb hx h1 h2) hbox hx hc
  exact H hS1 hS2

#print axioms long_band_valid
#print axioms hybrid_short_long
#print axioms full_hybrid_tree
#print axioms full_recursive_tree
end Berstein.HazelFullWitness19
