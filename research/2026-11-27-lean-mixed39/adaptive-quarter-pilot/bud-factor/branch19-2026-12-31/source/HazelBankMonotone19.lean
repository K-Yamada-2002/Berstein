import HazelReceiptTransport19
import HazelFiniteChecks19

/-! Extending the whole-atom protection bank is conservative for already
accepted normal cover witnesses.  It is not conservative for bank readiness:
each replacement entry still requires a jointly accepted recursive job.
This separates the reusable local geometric receipts from the new actual
bank/recursive obligations. -/
namespace Berstein.HazelBankMonotone19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelProtectOne19 Berstein.HazelDuties35
open Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19
open Berstein.HazelReceiptTransport19 Berstein.HazelFiniteChecks19
open Berstein.HazelCertificateBinding19
open Berstein.HazelRankPilot (RankMasks)

set_option maxRecDepth 50000
set_option maxHeartbeats 4000000

def BankExtends (old new : Bank) : Prop :=
  ∀ id z d, bankHas old id z d = true → bankHas new id z d = true

def bankExtendsCheck (old new : Bank) : Bool :=
  (List.range old.size).all fun id =>
    (old[id]?.getD []).all fun p =>
      p.2.all fun d => bankHas new id p.1 d

theorem bank_extends_check_sound {old new : Bank}
    (hc : bankExtendsCheck old new = true) : BankExtends old new := by
  intro id z d hd
  obtain ⟨p,hp,h⟩ := List.any_eq_true.mp hd
  obtain ⟨hz,hm⟩ := Bool.and_eq_true_iff.mp h
  have he : p.1=z := of_decide_eq_true hz
  have hmem : d∈p.2 := by simpa using hm
  have hi := bank_entry_id_lt hp
  have H := List.all_eq_true.mp hc id (List.mem_range.mpr hi)
  have H' := List.all_eq_true.mp H p hp
  have H'' := List.all_eq_true.mp H' d hmem
  simpa [he] using H''

theorem hybrid_row_bank_mono {old new : Bank} (he : BankExtends old new)
    {flags : Flags} {row : RowData} {d : TraceDonor} {k : Int}
    (hc : hybridRow flags old row d k=true) : hybridRow flags new row d k=true := by
  unfold hybridRow at *
  apply List.all_eq_true.mpr
  intro f hf
  have h := List.all_eq_true.mp hc f hf
  by_cases hfires : (decide (bandLo row d k≤f.z ∧ f.z<bandHi row d k) && fires row d k f)=true
  · simp only [hfires,if_true] at h ⊢
    obtain ⟨hword,hbank⟩ := Bool.and_eq_true_iff.mp h
    exact Bool.and_eq_true_iff.mpr ⟨hword,he _ _ _ hbank⟩
  · rw [if_neg hfires]

theorem hybrid_band_bank_mono {old new : Bank} (he : BankExtends old new)
    {flags : Flags} {row : RowData} {d : TraceDonor}
    (hc : hybridBand flags old row d=true) : hybridBand flags new row d=true := by
  apply List.all_eq_true.mpr
  intro j hj
  exact hybrid_row_bank_mono he (List.all_eq_true.mp hc j hj)

theorem long_hybrid_donor_bank_mono {old new : Bank} (he : BankExtends old new)
    {flags : Flags} {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {don : Donated TraceDonor}
    (hc : longHybridDonor flags old row masks level box don=true) :
    longHybridDonor flags new row masks level box don=true := by
  unfold longHybridDonor at *
  obtain ⟨hgeom,hflag⟩ := Bool.and_eq_true_iff.mp hc
  exact Bool.and_eq_true_iff.mpr ⟨hgeom,hybrid_band_bank_mono he hflag⟩

theorem long_hybrid_tree_bank_mono {old new : Bank} (he : BankExtends old new)
    {flags : Flags} {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor}
    (hc : check (longHybridDonor flags old row masks level) box need tree=true) :
    check (longHybridDonor flags new row masks level) box need tree=true :=
  check_mono (fun _ _ h => long_hybrid_donor_bank_mono he h) hc

theorem normal_first_bank_mono {old new : Bank} (he : BankExtends old new)
    {flags : Flags} {rows : Rows} {p : RankPack}
    (hc : NormalFirstCertificates rows p flags old) :
    NormalFirstCertificates rows p flags new := by
  intro id r z hid hr h19 hz hm ha
  obtain ⟨tree,h⟩ := hc id r z hid hr h19 hz hm ha
  exact ⟨tree,long_hybrid_tree_bank_mono he h⟩

theorem normal_ordinary_bank_mono {old new : Bank} (he : BankExtends old new)
    {flags : Flags} {rows : Rows} {p : RankPack}
    (hc : NormalOrdinaryCertificates rows p flags old) :
    NormalOrdinaryCertificates rows p flags new := by
  intro id z hid hz hm ha
  obtain ⟨tree,h⟩ := hc id z hid hz hm ha
  exact ⟨tree,long_hybrid_tree_bank_mono he h⟩

#print axioms bank_extends_check_sound
#print axioms long_hybrid_tree_bank_mono
#print axioms normal_first_bank_mono
#print axioms normal_ordinary_bank_mono
end Berstein.HazelBankMonotone19
