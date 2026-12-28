import HazelFlagOnly19
import HazelHybridCore19

/-! Same-tree hybrid replay. Exact original rank/geometry acceptance
plus all selected donation bank checks suffices for hybrid acceptance,
without rerunning the geometry. The bank's joint protection is a
separate checked obligation. -/
namespace Berstein.HazelHybridFlagOnly19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelHybridSafe19 Berstein.HazelFlagOnly19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def hybridOnly (flags : Flags) (bank : Bank) (row : RowData) (tree : CoverTree TraceDonor) : Bool :=
  (allDonations tree).all (fun d => hybridBand flags bank row d.certificate)

theorem combine_row_test {flags : Flags} {bank : Bank} {row : RowData} {masks : RankMasks}
    {level : Nat} {box : Box} {ds : List (Donated TraceDonor)}
    (ha : ds.all (cappedRankDonor row masks level box)=true)
    (hf : ds.all (fun d => hybridBand flags bank row d.certificate)=true) :
    ds.all (hybridDonor flags bank row masks level box)=true := by
  apply List.all_eq_true.mpr
  intro d hd
  exact Bool.and_eq_true_iff.mpr ⟨List.all_eq_true.mp ha d hd,List.all_eq_true.mp hf d hd⟩

theorem hybrid_of_checked_and_bank {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {tree : CoverTree TraceDonor} {box : Box} {need : List Band}
    (hc : check (cappedRankDonor row masks level) box need tree=true)
    (hf : hybridOnly flags bank row tree=true) :
    check (hybridDonor flags bank row masks level) box need tree=true := by
  induction tree generalizing box need with
  | leaf ds =>
    obtain ⟨ha,hr⟩ := Bool.and_eq_true_iff.mp hc
    exact Bool.and_eq_true_iff.mpr ⟨combine_row_test ha hf,hr⟩
  | split ds ax k l r ihl ihr =>
    simp only [check,Bool.and_eq_true] at hc ⊢
    simp only [hybridOnly,allDonations,List.all_append,Bool.and_eq_true] at hf
    exact ⟨⟨combine_row_test hc.1.1 hf.1.1,ihl hc.1.2 hf.1.2⟩,ihr hc.2 hf.2⟩

#print axioms hybrid_of_checked_and_bank
end Berstein.HazelHybridFlagOnly19
