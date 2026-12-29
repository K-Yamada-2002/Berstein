import HazelCertificateBinding19
import HazelFlagOnly19
import HazelHybridFlagOnly19
import HazelProtectRecursiveCached19

/-! Transfer the old exact same-tree receipts to the common full
certificate predicates. Geometry is not rerun when the exact tree,
box, rank, bands and flags coincide. No receipt count or hash alone
is used as a mathematical proof of acceptance. -/
namespace Berstein.HazelReceiptTransport19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19
open Berstein.HazelDirectSafe19 Berstein.HazelFullWitness19
open Berstein.HazelFlagOnly19 Berstein.HazelHybridFlagOnly19
open Berstein.HazelRankPilot (RankMasks)

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem check_mono {C : Type} {p q : Box → Donated C → Bool}
    (hm : ∀ b d, p b d=true → q b d=true)
    {b : Box} {need : List Band} {tree : CoverTree C}
    (h : check p b need tree=true) : check q b need tree=true := by
  induction tree generalizing b need with
  | leaf ds =>
    obtain ⟨hd,hr⟩ := Bool.and_eq_true_iff.mp h
    exact Bool.and_eq_true_iff.mpr ⟨List.all_eq_true.mpr
      (fun d hmem => hm b d (List.all_eq_true.mp hd d hmem)),hr⟩
  | split ds ax k l r ihl ihr =>
    obtain ⟨⟨hd,hl⟩,hr⟩ := (Bool.and_eq_true_iff.mp h).imp_left Bool.and_eq_true_iff.mp
    exact Bool.and_eq_true_iff.mpr ⟨Bool.and_eq_true_iff.mpr
      ⟨List.all_eq_true.mpr (fun d hmem => hm b d (List.all_eq_true.mp hd d hmem)),ihl hl⟩,ihr hr⟩

theorem noFlagBand_hybrid {flags : Flags} {bank : Bank} {row : RowData} {d : TraceDonor}
    (h : noFlagBand flags row d=true) : hybridBand flags bank row d=true := by
  apply List.all_eq_true.mpr
  intro j hj
  have H := List.all_eq_true.mp h j hj
  apply List.all_eq_true.mpr
  intro f hf
  have H' := List.all_eq_true.mp H f hf
  have E : (decide (bandLo row d (d.first+j)≤f.z ∧ f.z<bandHi row d (d.first+j)) &&
      fires row d (d.first+j) f)=false := by
    change (!(decide (bandLo row d (d.first+j)≤f.z ∧ f.z<bandHi row d (d.first+j)) && fires row d (d.first+j) f))=true at H'
    cases he : (decide (bandLo row d (d.first+j)≤f.z ∧ f.z<bandHi row d (d.first+j)) && fires row d (d.first+j) f)
    · rfl
    · rw [he] at H'
      contradiction
  simp only [E,Bool.false_eq_true,if_false]

theorem direct_donor_long_hybrid {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {don : Donated TraceDonor}
    (h : directDonor flags row masks level box don=true) :
    longHybridDonor flags bank row masks level box don=true := by
  obtain ⟨hcap,hno⟩ := Bool.and_eq_true_iff.mp h
  exact hybrid_short_long (Bool.and_eq_true_iff.mpr ⟨hcap,noFlagBand_hybrid hno⟩)

theorem direct_tree_long_hybrid {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor}
    (h : check (directDonor flags row masks level) box need tree=true) :
    check (longHybridDonor flags bank row masks level) box need tree=true :=
  check_mono (fun _ _ h => direct_donor_long_hybrid h) h

theorem hybrid_tree_long_hybrid {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor}
    (h : check (hybridDonor flags bank row masks level) box need tree=true) :
    check (longHybridDonor flags bank row masks level) box need tree=true :=
  check_mono (fun _ _ h => hybrid_short_long h) h

theorem flag_only_receipt_long {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor}
    (hg : check (cappedRankDonor row masks level) box need tree=true)
    (hf : flagOnly flags row tree=true) :
    check (longHybridDonor flags bank row masks level) box need tree=true :=
  direct_tree_long_hybrid (direct_of_checked_and_flags hg hf)

theorem hybrid_only_receipt_long {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor}
    (hg : check (cappedRankDonor row masks level) box need tree=true)
    (hf : hybridOnly flags bank row tree=true) :
    check (longHybridDonor flags bank row masks level) box need tree=true :=
  hybrid_tree_long_hybrid (hybrid_of_checked_and_bank hg hf)

theorem cached_direct_receipt_long {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor} {cache : AxisCache}
    (h : (cachedDirectTree flags row masks level box need tree cache).1=true) :
    check (longHybridDonor flags bank row masks level) box need tree=true := by
  rw [cachedDirectTree_eq] at h
  exact direct_tree_long_hybrid h

theorem recursive_short_long {grid : RankGrid} {accepted : JobKey → Bool}
    {flags : Flags} {row : RowData} {rank : Nat} {ps : List Duty} {box : Box}
    {don : Donated TraceDonor}
    (h : checkRecursive 8 grid accepted flags row rank ps box don=true) :
    checkLongRecursive 16 grid accepted flags row rank ps box don=true := by
  unfold checkRecursive at h
  obtain ⟨⟨hg,hfollow⟩,hchild⟩ := (Bool.and_eq_true_iff.mp h).imp_left Bool.and_eq_true_iff.mp
  rw [checkLong8_eq] at hg
  exact Bool.and_eq_true_iff.mpr ⟨Bool.and_eq_true_iff.mpr
    ⟨Bool.and_eq_true_iff.mpr ⟨short_donor_long hg,hfollow⟩,hchild⟩,short_terminal hg⟩

theorem cached_recursive_receipt_long {grid : RankGrid} {accepted : JobKey → Bool}
    {flags : Flags} {row : RowData} {rank : Nat} {ps : List Duty}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor} {cache : AxisCache}
    (h : (cachedRecTree grid accepted flags row rank ps box need tree cache).1=true) :
    check (checkLongRecursive 16 grid accepted flags row rank ps) box need tree=true := by
  rw [cachedRecTree_eq] at h
  exact check_mono (fun _ _ h => recursive_short_long h) h

#print axioms check_mono
#print axioms flag_only_receipt_long
#print axioms hybrid_only_receipt_long
#print axioms cached_direct_receipt_long
#print axioms cached_recursive_receipt_long
end Berstein.HazelReceiptTransport19
