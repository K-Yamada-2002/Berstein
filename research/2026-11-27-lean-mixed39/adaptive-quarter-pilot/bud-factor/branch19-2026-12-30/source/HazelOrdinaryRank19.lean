import HazelBranchCached19
import HazelHybridLong19

/-! An unmonitored parent has zero rank follow and cost, so a
previously checked ordinary (short) geometry tree is also ranked
geometry at every positive rank whose cap is eight. This does not
assume its later marked flags are absent. -/
namespace Berstein.HazelOrdinaryRank19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19
open Berstein.HazelRankPilot (RankMasks)
open Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19 Berstein.HazelProtectOne19

set_option maxHeartbeats 8000000

theorem ordinary_rank_band {row : RowData} {d : TraceDonor} {masks : RankMasks}
    {level : Nat} (hm : monitoredRow row=false) (hl : 0<level) :
    rankBandCheck row masks level d=true := by
  have hi : monitored row.i=false := by
    cases h : monitored row.i <;> simp [monitoredRow,h] at hm ⊢
  have hj : monitored row.j=false := by
    cases h : monitored row.j <;> simp [monitoredRow,h] at hm ⊢
  simp [rankBandCheck,follow,cost,progress,hi,hj,hl]

theorem short_length_of_geometry {row : RowData} {box : Box} {don : Donated TraceDonor}
    (h : checkDonor row box don=true) :
    don.certificate.left.length+don.certificate.right.length≤8 := by
  simp only [checkDonor,Bool.and_eq_true,decide_eq_true_eq] at h
  tauto

theorem ordinary_donor_capped {row : RowData} {box : Box} {don : Donated TraceDonor}
    {masks : RankMasks} {level : Nat} (hm : monitoredRow row=false)
    (hl : 0<level) (hcap : 5≤level) (h : checkDonor row box don=true) :
    cappedRankDonor row masks level box don=true := by
  have H := short_length_of_geometry h
  have E : min 8 (level+3)=8 := min_eq_left (by omega)
  simp [cappedRankDonor,h,ordinary_rank_band hm hl,E,H]

theorem ordinary_tree_capped {row : RowData} {box : Box}
    {tree : CoverTree TraceDonor} {need : List Band} {masks : RankMasks} {level : Nat}
    (hm : monitoredRow row=false) (hl : 0<level) (hcap : 5≤level)
    (h : check (checkDonor row) box need tree=true) :
    check (cappedRankDonor row masks level) box need tree=true := by
  induction tree generalizing box need with
  | leaf ds =>
    obtain ⟨hd,hr⟩ := Bool.and_eq_true_iff.mp h
    exact Bool.and_eq_true_iff.mpr ⟨List.all_eq_true.mpr
      (fun d hmem => ordinary_donor_capped hm hl hcap (List.all_eq_true.mp hd d hmem)),hr⟩
  | split ds ax k l r ihl ihr =>
    obtain ⟨⟨hd,hl'⟩,hr⟩ := (Bool.and_eq_true_iff.mp h).imp_left Bool.and_eq_true_iff.mp
    exact Bool.and_eq_true_iff.mpr ⟨Bool.and_eq_true_iff.mpr
      ⟨List.all_eq_true.mpr (fun d hmem =>
        ordinary_donor_capped hm hl hcap (List.all_eq_true.mp hd d hmem)),ihl hl'⟩,ihr hr⟩

theorem ordinary_long_donor_masks {row : RowData} {box : Box}
    {don : Donated TraceDonor} {flags : Flags} {bank : Bank}
    {masks other : RankMasks} {level : Nat}
    (hm : monitoredRow row=false) (hl : 0<level) :
    longHybridDonor flags bank row masks level box don =
      longHybridDonor flags bank row other level box don := by
  simp [longHybridDonor, ordinary_rank_band hm hl]

theorem ordinary_long_tree_masks {row : RowData} {box : Box}
    {tree : CoverTree TraceDonor} {need : List Band}
    {flags : Flags} {bank : Bank} {masks other : RankMasks} {level : Nat}
    (hm : monitoredRow row=false) (hl : 0<level) :
    check (longHybridDonor flags bank row masks level) box need tree =
      check (longHybridDonor flags bank row other level) box need tree := by
  have E : longHybridDonor flags bank row masks level =
      longHybridDonor flags bank row other level := by
    funext b d
    exact ordinary_long_donor_masks hm hl
  rw [E]

#print axioms ordinary_long_tree_masks
#print axioms ordinary_rank_band
#print axioms ordinary_tree_capped
end Berstein.HazelOrdinaryRank19
