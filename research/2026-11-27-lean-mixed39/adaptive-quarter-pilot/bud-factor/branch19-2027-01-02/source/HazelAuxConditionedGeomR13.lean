import HazelAuxDonorR13
import HazelConditionedRatio19
import HazelMovingPair19
import HazelCanonicalLanding

/-! R13's conditioned donor: a different union of child bands may be
used for each possible child ratio bin. The parent ratio is restricted
by the certified positive widths, not by a floating-point sample. -/
namespace Berstein.HazelAuxConditionedR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelAuxDonorR13 Berstein.HazelAuxGraphR13
open Berstein.HazelConditionedRatio19
open Berstein.AdaptiveBudPacket (ratio_bounds)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def widthPair (row : RowData) (box : Box) (d : TraceDonor) : Bnd × Bnd :=
  ((fineAxisAt row.i d.left d.i box.left).2.2,
   (fineAxisAt row.j d.right d.j box.right).2.2)

theorem possible_bin {row : RowData} {box : Box} {d : TraceDonor} {a b r : ℝ}
    (hc : checkMovingGeom 16 row box d=true) (hbox : InBox box a b r) :
    let x := actualAxis row.i d.left d.i a
    let y := actualAxis row.j d.right d.j b
    let v := r*(y.2-y.1)/(x.2-x.1)
    ∃ k : Int, d.first≤k ∧ k≤d.last ∧ (cut k:ℝ)≤v ∧ v≤(cut (k+1):ℝ) ∧
      Encl (conditionRatio box.ratio (widthPair row box d).1 (widthPair row box d).2 k) r := by
  let p := (fineAxisAt row.i d.left d.i box.left).2.2
  let q := (fineAxisAt row.j d.right d.j box.right).2.2
  have H : row.i<42 ∧ row.j<42 ∧ d.i<42 ∧ d.j<42 ∧
      legal row.i d.left d.i=true ∧ legal row.j d.right d.j=true ∧
      fineAxisCheck row.i d.left d.i=true ∧ fineAxisCheck row.j d.right d.j=true ∧
      0≤box.left.1 ∧ 0≤box.right.1 ∧ 0≤box.ratio.1 ∧
      0<p.1 ∧ 0<q.1 ∧ -419≤d.first ∧ d.first≤d.last ∧ d.last<419 ∧
      cut d.first≤box.ratio.1*q.1/p.2 ∧ box.ratio.2*q.2/p.1≤cut (d.last+1) := by
    unfold checkMovingGeom at hc
    simp only [Bool.and_eq_true,decide_eq_true_eq,and_assoc] at hc
    obtain ⟨hi,hj,hdi,hdj,hL,hR,hcL,hcR,hL0,_,hR0,_,hr0,_,_,_,_,_,_,_,_,hp,_,hq,_,hf,ho,hl,hc0,hc1,_⟩ := hc
    exact ⟨hi,hj,hdi,hdj,hL,hR,hcL,hcR,hL0,hR0,hr0,hp,hq,hf,ho,hl,hc0,hc1⟩
  obtain ⟨hi,hj,hdi,hdj,hL,hR,hcL,hcR,hL0,hR0,hr0,hp,hq,hf,ho,hl,hc0,hc1⟩ := H
  obtain ⟨_,hw⟩ := fineAxisAt_sound hi hdi hL hcL hL0 hbox.1 (legal_digits hL)
  obtain ⟨_,ht⟩ := fineAxisAt_sound hj hdj hR hcR hR0 hbox.2.1 (legal_digits hR)
  have hr := ratio_bounds hw ht hp hq hr0 hbox.2.2.1 hbox.2.2.2
  have hc0' : (cut d.first:ℝ)≤((box.ratio.1*q.1/p.2:Rat):ℝ) := by exact_mod_cast hc0
  have hc1' : ((box.ratio.2*q.2/p.1:Rat):ℝ)≤(cut (d.last+1):ℝ) := by exact_mod_cast hc1
  let n := (d.last-d.first+1).toNat
  have hn : 0<n := by dsimp [n]; omega
  have he : d.first+(n:Int)=d.last+1 := by dsimp [n]; omega
  obtain ⟨k,hk,hkl,hkh⟩ := finite_cut_landing (fun k => (cut k:ℝ)) d.first n hn
    (hc0'.trans hr.1) (by simpa only [he] using hr.2.trans hc1')
  have hk0 : d.first≤d.first+(k:Int) := by omega
  have hk1 : d.first+(k:Int)≤d.last := by dsimp [n] at hk; omega
  have hkpos : 0≤cut (d.first+(k:Int)) := (cut_positive (by omega)).le
  exact ⟨d.first+k,hk0,hk1,hkl,hkh,
    conditioned_ratio_sound hw ht hp hq hbox.2.2 hkpos hkl hkh⟩

theorem all_bands_table {row : RowData} {d : TraceDonor} {k : Int}
    (hi : d.i<56) (hj : d.j<56) (hk : -419≤k ∧ k<419) (hb : d.band.2≤208)
    (hlo : d.band.1≤d.band.2) :
    tableCheck (mappedRow row) (mappedDonor d) k=true := by
  let r := mappedRow row
  let e := mappedDonor d
  have H := rowId_structure (phi_bound hi) (phi_bound hj) (actualParity_lt r e) hk
  have hid := H.1
  unfold tableCheck
  change ((allBands[rowId k (phi d.i) (phi d.j) (actualParity row d)]?).getD []).any _ = true
  have hi' : rowId k (phi d.i) (phi d.j) (actualParity row d)<1478232 := hid
  have hfull : allBands[rowId k (phi d.i) (phi d.j) (actualParity row d)]?=some [(0,208)] := by
    rw [allBands,Array.getElem?_replicate,if_pos hi']
  rw [hfull]
  simp only [Option.getD_some,List.any_cons,List.any_nil,Bool.or_false]
  split <;> simp [mappedDonor,hb,hlo]

theorem retarget_good {row : RowData} {d : TraceDonor} {a b r x q : ℝ} {k oldk : Int}
    (h : GoodAt (mappedRow row) (mappedDonor d) q oldk a b r x)
    (hd : d.i<56 ∧ d.j<56) (hk : -419≤k ∧ k<419)
    (hb : d.band.2≤208) (hlo : d.band.1≤d.band.2)
    (hkl : (cut k:ℝ)≤r*((actualAxis (phi row.j) d.right (phi d.j) b).2-
      (actualAxis (phi row.j) d.right (phi d.j) b).1)/
      ((actualAxis (phi row.i) d.left (phi d.i) a).2-
       (actualAxis (phi row.i) d.left (phi d.i) a).1))
    (hkh : r*((actualAxis (phi row.j) d.right (phi d.j) b).2-
      (actualAxis (phi row.j) d.right (phi d.j) b).1)/
      ((actualAxis (phi row.i) d.left (phi d.i) a).2-
       (actualAxis (phi row.i) d.left (phi d.i) a).1)≤(cut (k+1):ℝ)) :
    GoodAt (mappedRow row) (mappedDonor d) q k a b r x := by
  unfold GoodAt at h ⊢
  obtain ⟨hi,hj,_,_,hL,hR,hg,hA,hB,_,_,_,hl,hh,he⟩ := h
  exact ⟨hi,hj,hk.1,hk.2,hL,hR,hg,hA,hB,hkl,hkh,
    all_bands_table hd.1 hd.2 hk hb hlo,hl,hh,he⟩

#print axioms possible_bin
#print axioms retarget_good
end Berstein.HazelAuxConditionedR13
