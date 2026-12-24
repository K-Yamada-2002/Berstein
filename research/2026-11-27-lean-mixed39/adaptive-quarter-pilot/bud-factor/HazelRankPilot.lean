import HazelTraceSound
import HazelPeriodPilot

/-! Local rank-donor checker for the simultaneous periodic departure
strategy. This pilot certifies the rank lookup and cost semantics, not
the full ranked cover or the global period bound. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveBudCoverTree Berstein.HazelPeriodPilot

abbrev RankMasks := Nat → Array (List (Nat × Nat))

def keepsCycle (row : RowData) (d : TraceDonor) : Bool :=
  (monitored row.i && extremeFlag row.i d.left d.i (low row.i)) ||
  (monitored row.j && extremeFlag row.j d.right d.j (low row.j))

def cost (d : TraceDonor) : Nat :=
  max 1 (max (if monitored d.i then d.left.length else 0)
    (if monitored d.j then d.right.length else 0))

def rankRow (row : RowData) (masks : RankMasks) (level : Nat) : RowData :=
  {row with rows := masks level}

/-- An empty transition pays at least one. Both arms, including a
newly monitored landing arm, contribute to the common cost. -/
theorem cost_bounds (d : TraceDonor) :
    1 ≤ cost d := by
  unfold cost
  omega

theorem cost_left {d : TraceDonor} (h : monitored d.i = true) :
    d.left.length ≤ cost d := by
  simp [cost,h]
theorem cost_right {d : TraceDonor} (h : monitored d.j = true) :
    d.right.length ≤ cost d := by
  simp [cost,h]

/-- Lower-rank availability is demanded only if at least one of the
parent cycles continues. The usual geometry checker still validates
every selected donor. -/
def rankBandCheck (row : RowData) (masks : RankMasks) (level : Nat) (d : TraceDonor) : Bool :=
  if keepsCycle row d then
    decide (cost d < level) &&
      (List.range (d.last-d.first+1).toNat).all
        (fun k => tableCheck (rankRow row masks (level-cost d)) d (d.first+k))
  else true

def checkRankDonor (row : RowData) (masks : RankMasks) (level : Nat)
    (box : Box) (don : Donated TraceDonor) : Bool :=
  checkDonor row box don && rankBandCheck row masks level don.certificate

theorem checkRankDonor_standard {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {don : Donated TraceDonor}
    (h : checkRankDonor row masks level box don = true) :
    checkDonor row box don = true :=
  (Bool.and_eq_true_iff.mp h).1

theorem lower_rank_band {row : RowData} {masks : RankMasks} {level : Nat} {d : TraceDonor}
    (h : rankBandCheck row masks level d = true) (hk : keepsCycle row d = true)
    (hv : validRows (masks (level-cost d)) = true) {k : Nat}
    (hbin : k < (d.last-d.first+1).toNat) {q : ℝ}
    (hlo : (d.band.1/208:ℝ) ≤ q) (hhi : q ≤ (d.band.2/208:ℝ)) :
    0 < level-cost d ∧ level-cost d < level ∧
      ∃ p ∈ (masks (level-cost d))[rowId (d.first+k) d.i d.j (actualParity row d)]?.getD [],
        (p.1/208:ℝ) ≤ (if actualFlip row d (d.first+k) then 1-q else q) ∧
        (if actualFlip row d (d.first+k) then 1-q else q) ≤ (p.2/208:ℝ) := by
  simp only [rankBandCheck,hk,if_true,Bool.and_eq_true,decide_eq_true_eq] at h
  have hc : tableCheck (rankRow row masks (level-cost d)) d (d.first+k) = true :=
    List.all_eq_true.mp h.2 k (List.mem_range.mpr hbin)
  have hcost : 1 ≤ cost d := by unfold cost; omega
  refine ⟨by omega, by omega,?_⟩
  have H := table_check_semantic (row := rankRow row masks (level-cost d))
    (validRows_sound hv) hc hlo hhi
  exact H

def treeDonorList : CoverTree TraceDonor → List (Donated TraceDonor)
  | .leaf ds => ds
  | .split ds _ _ a b => ds ++ treeDonorList a ++ treeDonorList b

/-- All donors in an accepted ranked tree carry the extra rank check.
The box-dependent numerical conditions remain with the ordinary checker. -/
theorem rank_tree_all_bands {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor}
    (h : check (checkRankDonor row masks level) box need tree = true) :
    ∀ d ∈ treeDonorList tree, rankBandCheck row masks level d.certificate = true := by
  induction tree generalizing box need with
  | leaf ds =>
    intro d hd
    have H : ds.all (checkRankDonor row masks level box) = true := by
      exact (Bool.and_eq_true_iff.mp h).1
    have hd' := List.all_eq_true.mp H d (by simpa [treeDonorList] using hd)
    exact (Bool.and_eq_true_iff.mp hd').2
  | split ds ax k a b iha ihb =>
    intro d hd
    simp only [check,Bool.and_eq_true] at h
    simp only [treeDonorList,List.mem_append] at hd
    rcases hd with (hd|hd)|hd
    · exact (Bool.and_eq_true_iff.mp (List.all_eq_true.mp h.1.1 d hd)).2
    · exact iha h.1.2 d hd
    · exact ihb h.2 d hd

theorem rank_one_breaks {row : RowData} {masks : RankMasks}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor}
    (h : check (checkRankDonor row masks 1) box need tree = true) :
    ∀ d ∈ treeDonorList tree, keepsCycle row d.certificate = false := by
  intro d hd
  have H := rank_tree_all_bands h d hd
  by_cases hk : keepsCycle row d.certificate = true
  · have hn : ¬ cost d.certificate < 1 := Nat.not_lt.mpr (cost_bounds _)
    simp [rankBandCheck,hk,hn] at H
  · exact Bool.eq_false_iff.mpr hk

#print axioms checkRankDonor_standard
#print axioms lower_rank_band
#print axioms rank_tree_all_bands
#print axioms rank_one_breaks
end Berstein.HazelRankPilot
