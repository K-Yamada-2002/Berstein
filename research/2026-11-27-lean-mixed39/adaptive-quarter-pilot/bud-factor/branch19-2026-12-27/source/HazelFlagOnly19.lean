import HazelDirectSafe19

/-! For a *byte-identical previously accepted tree* its ordinary
geometric/rank proof does not need to be replayed. A separate pure
flag-only test on all of that tree's donated certificates combines
with the previous acceptance to prove direct-safe acceptance. -/
namespace Berstein.HazelFlagOnly19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelProtectOne19 Berstein.HazelDirectSafe19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def allDonations : CoverTree TraceDonor → List (Donated TraceDonor)
  | .leaf ds => ds
  | .split ds _ _ l r => ds++allDonations l++allDonations r

def flagOnly (flags : Flags) (row : RowData) (tree : CoverTree TraceDonor) : Bool :=
  (allDonations tree).all (fun d => noFlagBand flags row d.certificate)

theorem combine_row_test {flags : Flags} {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {ds : List (Donated TraceDonor)}
    (ha : ds.all (cappedRankDonor row masks level box)=true)
    (hf : ds.all (fun d => noFlagBand flags row d.certificate)=true) :
    ds.all (directDonor flags row masks level box)=true := by
  apply List.all_eq_true.mpr
  intro d hd
  exact Bool.and_eq_true_iff.mpr ⟨List.all_eq_true.mp ha d hd,List.all_eq_true.mp hf d hd⟩

theorem direct_of_checked_and_flags {flags : Flags} {row : RowData} {masks : RankMasks}
    {level : Nat} {tree : CoverTree TraceDonor} {box : Box} {need : List Band}
    (hc : check (cappedRankDonor row masks level) box need tree=true)
    (hf : flagOnly flags row tree=true) :
    check (directDonor flags row masks level) box need tree=true := by
  induction tree generalizing box need with
  | leaf ds =>
    obtain ⟨ha,hr⟩ := Bool.and_eq_true_iff.mp hc
    exact Bool.and_eq_true_iff.mpr ⟨combine_row_test ha hf,hr⟩
  | split ds ax k l r ihl ihr =>
    simp only [check,Bool.and_eq_true] at hc ⊢
    simp only [flagOnly,allDonations,List.all_append,Bool.and_eq_true] at hf
    exact ⟨⟨combine_row_test hc.1.1 hf.1.1,ihl hc.1.2 hf.1.2⟩,ihr hc.2 hf.2⟩

#print axioms combine_row_test
#print axioms direct_of_checked_and_flags
end Berstein.HazelFlagOnly19
