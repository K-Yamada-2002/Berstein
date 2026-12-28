import HazelAtomRank19
import HazelProtectOne19

/-! Choose a closed elementary atom at the actual donated coordinate.
Its first earned rank is determined from that atom, including endpoints
shared with another atom. No floating point floor or arbitrary reset to
a larger rank is used. -/
namespace Berstein.HazelAdoptedAtom19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelBranch19
open Berstein.HazelProtectOne19
open Berstein.HazelRankPilot (rankRow)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem closed_atom {lo hi : Nat} (hlt : lo<hi) {x : ℝ}
    (hlo : (lo:ℝ)/208≤x) (hhi : x≤(hi:ℝ)/208) :
    ∃ z, lo≤z ∧ z<hi ∧ (z:ℝ)/208≤x ∧ x≤((z:ℝ)+1)/208 := by
  induction hi generalizing lo with
  | zero => omega
  | succ hi ih =>
    by_cases h : lo<hi ∧ x≤(hi:ℝ)/208
    · obtain ⟨z,h1,h2,h3,h4⟩ := ih h.1 hlo h.2
      exact ⟨z,h1,by omega,h3,h4⟩
    · have hle : lo≤hi := by omega
      refine ⟨hi,hle,by omega,?_,?_⟩
      · by_cases he : lo=hi
        · simpa [he] using hlo
        · exact le_of_lt (lt_of_not_ge (fun h' => h ⟨by omega,h'⟩))
      · simpa [Nat.cast_succ] using hhi

theorem adopted_coordinate {row : RowData} {d : TraceDonor} {k : Int} {q : ℝ}
    (hlt : d.band.1<d.band.2) (hcap : d.band.2≤208)
    (hlo : (d.band.1:ℝ)/208≤q) (hhi : q≤(d.band.2:ℝ)/208) :
    ∃ z, bandLo row d k≤z ∧ z<bandHi row d k ∧
      (z:ℝ)/208≤(if actualFlip row d k then 1-q else q) ∧
      (if actualFlip row d k then 1-q else q)≤((z:ℝ)+1)/208 := by
  cases hf : actualFlip row d k
  · simpa [bandLo,bandHi,hf] using closed_atom hlt hlo hhi
  · have h1 : 208-d.band.2 < 208-d.band.1 := by omega
    have h2 : ((208-d.band.2:Nat):ℝ)/208≤1-q := by
      rw [Nat.cast_sub hcap]; norm_num; linarith
    have h3 : 1-q≤((208-d.band.1:Nat):ℝ)/208 := by
      rw [Nat.cast_sub (by omega : d.band.1≤208)]; norm_num; linarith
    simpa [bandLo,bandHi,hf] using closed_atom h1 h2 h3

theorem table_atom {row : RowData} {d : TraceDonor} {k : Int} {z : Nat}
    (hv : RowsValid row) (hc : tableCheck row d k=true)
    (hcap : d.band.2≤208)
    (hz : bandLo row d k≤z ∧ z<bandHi row d k) :
    atomIn (row.rows[childId row d k]?.getD []) z=true := by
  unfold tableCheck at hc
  obtain ⟨p,hp,ht⟩ := List.any_eq_true.mp hc
  have hp' : p ∈ row.rows[childId row d k]?.getD [] := by
    simpa [childId,actualParity] using hp
  have hb := hv _ p hp'
  apply List.any_eq_true.mpr
  refine ⟨p,hp',?_⟩
  dsimp only at ht
  by_cases h : (d.left.length % 2 + if ((if row.sign then 1 else 0)+d.left.length+d.right.length)%2 = 1 ∧ k ≥ 0 then 1 else 0) % 2 = 1
  · have H : 208-p.2≤d.band.1 ∧ d.band.2≤208-p.1 := by
      rcases p with ⟨a,b⟩
      simpa only [h,if_true,Bool.and_eq_true,decide_eq_true_eq] using ht
    have hf : actualFlip row d k=true := decide_eq_true h
    simp only [bandLo,bandHi,hf,if_true] at hz
    exact decide_eq_true ⟨by omega,by omega⟩
  · have H : p.1≤d.band.1 ∧ d.band.2≤p.2 := by
      rcases p with ⟨a,b⟩
      simpa only [h,if_false,Bool.and_eq_true,decide_eq_true_eq] using ht
    have hf : actualFlip row d k=false := decide_eq_false h
    simp only [bandLo,bandHi,hf,Bool.false_eq_true,if_false] at hz
    exact decide_eq_true ⟨by omega,by omega⟩

theorem first_rank_of_atom {p : RankPack} {rows : Rows}
    (ht : stepCheck p rows=true) {id l z : Nat} (hi : id<rowCount) (hl : l≤19)
    (ha : atomIn ((packMasks p l)[id]?.getD []) z=true) :
    ∃ j, 0<j ∧ j≤l ∧ atomIn ((packFirst p j)[id]?.getD []) z=true := by
  have H := earlier_first_band ht hi hl (atomIn_midpoint.mp ha)
  obtain ⟨j,hj,hjl,hmem⟩ := H
  exact ⟨j,hj,hjl,atomIn_midpoint.mpr hmem⟩

/-- Rank of an actual chosen atom is bounded by the consumed active
word cost. This follows from whole adopted band membership, not a
least rank assigned to the real coordinate alone. -/
theorem lower_first_rank_of_atom {p : RankPack} {rows : Rows}
    (hs : sizesCheck p=true) (ht : stepCheck p rows=true)
    {row : RowData} {d : TraceDonor} {k : Int} {z level : Nat}
    (hc : rankBandCheck row (packMasks p) level d=true)
    (hcost : 0<cost row d) (hlevel : level≤19)
    (hklo : d.first≤k) (hkhi : k≤d.last)
    (hi : childId row d k<rowCount) (hcap : d.band.2≤208)
    (hz : bandLo row d k≤z ∧ z<bandHi row d k) :
    ∃ r, 0<r ∧ r≤level-cost row d ∧
      atomIn ((packFirst p r)[childId row d k]?.getD []) z=true := by
  simp only [rankBandCheck,hcost,if_true,Bool.and_eq_true,decide_eq_true_eq] at hc
  let j := (k-d.first).toNat
  have hj : j<(d.last-d.first+1).toNat := by dsimp [j]; omega
  have he : d.first+(j:Int)=k := by dsimp [j]; omega
  have ht' := List.all_eq_true.mp hc.2.2 j (List.mem_range.mpr hj)
  rw [he] at ht'
  have hv : RowsValid (rankRow row (packMasks p) (level-cost row d)) :=
    validRows_sound (pack_sizes_at hs _).2
  have ha := table_atom (row := rankRow row (packMasks p) (level-cost row d)) (d:=d) (k:=k) (z:=z) hv ht' hcap (by exact hz)
  have ha' : atomIn ((packMasks p (level-cost row d))[childId row d k]?.getD []) z=true := by
    exact ha
  exact first_rank_of_atom ht hi (by omega) ha'

#print axioms closed_atom
#print axioms adopted_coordinate
#print axioms table_atom
#print axioms first_rank_of_atom
#print axioms lower_first_rank_of_atom
end Berstein.HazelAdoptedAtom19
