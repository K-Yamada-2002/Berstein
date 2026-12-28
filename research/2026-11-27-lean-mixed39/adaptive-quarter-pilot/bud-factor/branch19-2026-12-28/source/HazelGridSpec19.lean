import HazelLocalSelector19

/-! Connect the exact first-rank mapping to the selector's effective
rank. The parser's dense byte array must have this exact mapping to the
checked first-band records; its size/range alone is not sufficient. -/
namespace Berstein.HazelGridSpec19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelBranch19
open Berstein.HazelProtectRecursive19 Berstein.HazelLocalSelector19
open Berstein.HazelAdoptedAtom19
set_option maxRecDepth 50000
set_option maxHeartbeats 500000

def FirstGridExact (p : RankPack) (grid : RankGrid) : Prop :=
  (∀ id z, id<rowCount → z<208 → grid id z≤19) ∧
  (∀ id z r, id<rowCount → z<208 → 0<r → r≤19 →
    atomIn ((packFirst p r)[id]?.getD []) z=true → grid id z=r)

theorem from_checked_partition {rows : Rows} {p : RankPack} {grid : RankGrid}
    (ht : stepCheck p rows=true) (hf : fullCheck p rows=true)
    (hg : FirstGridExact p grid) : GridSpec rows p grid := by
  refine ⟨?_,hg.2⟩
  intro id z hid hz ha
  have hr : 0<effective grid id z ∧ effective grid id z≤19 := by
    unfold effective
    by_cases he : grid id z=0
    · rw [if_pos he]; omega
    · rw [if_neg he]
      exact ⟨Nat.pos_of_ne_zero he,hg.1 id z hid hz⟩
  refine ⟨hr.1,hr.2,?_⟩
  intro hmon
  have hcov : Covers (canonicalNeed rows id) (((z:ℝ)+1/2)/208) := atomIn_midpoint.mp ha
  have hc : Covers (canonicalNeed (packMasks p 19) id) (((z:ℝ)+1/2)/208) :=
    pack_full hf id hid hmon _ hcov
  have ha' : atomIn ((packMasks p 19)[id]?.getD []) z=true := atomIn_midpoint.mpr hc
  obtain ⟨r,hr1,hr2,hr3⟩ := first_rank_of_atom ht hid (by decide : 19≤19) ha'
  have he := hg.2 id z r hid hz hr1 hr2 hr3
  have hne : r≠0 := Nat.ne_of_gt hr1
  have hre : effective grid id z=r := by unfold effective; rw [he,if_neg hne]
  rw [hre]
  exact hr3

theorem first_in_mask {p : RankPack} {rows : Rows}
    (ht : stepCheck p rows=true) {id z r : Nat}
    (hi : id<rowCount) (hr : 0<r) (h19 : r≤19)
    (ha : atomIn ((packFirst p r)[id]?.getD []) z=true) :
    atomIn ((packMasks p r)[id]?.getD []) z=true := by
  have H := pack_step_at ht (l:=r-1) (by omega) hi
  rw [show r-1+1=r by omega] at H
  simp only [stepRowCheck,Bool.and_eq_true] at H
  exact atom_in_subsumed H.1.1.2 ha

theorem first_rank_unique {p : RankPack} {rows : Rows}
    (hs : sizesCheck p=true) (ht : stepCheck p rows=true)
    {id z r q : Nat} (hi : id<rowCount)
    (hr : 0<r) (h19 : r≤19) (hq : 0<q) (hq19 : q≤19)
    (ha : atomIn ((packFirst p r)[id]?.getD []) z=true)
    (hb : atomIn ((packFirst p q)[id]?.getD []) z=true) : r=q := by
  rcases lt_trichotomy r q with hlt|he|hgt
  · have H := first_atom_unearned hs ht hi hq hq19 hlt hb
    exact False.elim ((by decide : true≠false) ((first_in_mask ht hi hr h19 ha).symm.trans H))
  · exact he
  · have H := first_atom_unearned hs ht hi hr h19 hgt ha
    exact False.elim ((by decide : true≠false) ((first_in_mask ht hi hq hq19 hb).symm.trans H))

#print axioms from_checked_partition
#print axioms first_rank_unique
end Berstein.HazelGridSpec19
