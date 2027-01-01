import HazelFineHybrid19

namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudPacket (ends_encl reflect_bounds ratio_bounds)
open Berstein.AdaptiveBudCoverTree
open Berstein.AdaptiveWidthGeometry
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

noncomputable def movingEnd (row : RowData) (d : TraceDonor) (a b r : ℝ) (k : Nat) : ℝ :=
  let l := actualAxis row.i d.left d.i a
  let t := actualAxis row.j d.right d.j b
  let y := if row.sign then (1-t.2,1-t.1) else t
  AdaptiveWidth.mix (realKnot l.1 l.2 k) (realKnot y.1 y.2 k) r

def checkMovingGeom (limit : Nat) (row : RowData) (box : Box) (d : TraceDonor) : Bool :=
  let (x0,x1,w) := fineAxisAt row.i d.left d.i box.left
  let (y0,y1,t) := fineAxisAt row.j d.right d.j box.right
  let z0 := if row.sign then reflect y1 else y0
  let z1 := if row.sign then reflect y0 else y1
  let lo := box.ratio.1*t.1/w.2
  let hi := box.ratio.2*t.2/w.1
  row.i < 42 && row.j < 42 && d.i < 42 && d.j < 42 &&
  legal row.i d.left d.i && legal row.j d.right d.j &&
  fineAxisCheck row.i d.left d.i && fineAxisCheck row.j d.right d.j &&
  0 ≤ box.left.1 && box.left.1 ≤ box.left.2 &&
  0 ≤ box.right.1 && box.right.1 ≤ box.right.2 &&
  0 ≤ box.ratio.1 && box.ratio.1 ≤ box.ratio.2 &&
  decide (0 < d.left.length+d.right.length ∨ d.i ≠ row.i ∨ d.j ≠ row.j) &&
  d.left.length ≤ 8 && d.right.length ≤ 8 &&
  d.left.length+d.right.length ≤ limit &&
  0 ≤ d.band.1 && d.band.1 < d.band.2 && d.band.2 ≤ 208 &&
  0 < w.1 && w.1 ≤ w.2 && 0 < t.1 && t.1 ≤ t.2 &&
  -419 ≤ d.first && d.first ≤ d.last && d.last < 419 &&
  cut d.first ≤ lo && hi ≤ cut (d.last+1) &&
  (List.range (d.last-d.first+1).toNat).all (fun k => tableCheck row d (d.first+k))

theorem moving_geom_sound_witness {limit : Nat} {row : RowData} {box : Box} {d : TraceDonor}
    {a b r x : ℝ}
    (hc : checkMovingGeom limit row box d = true) (hbox : InBox box a b r)
    (hlo : movingEnd row d a b r d.band.1 ≤ x)
    (hhi : x ≤ movingEnd row d a b r d.band.2)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    ∃ (q : ℝ) (k : Int), GoodAt row d q k a b r x ∧
      d.first ≤ k ∧ k ≤ d.last := by
  let l := actualAxis row.i d.left d.i a
  let t := actualAxis row.j d.right d.j b
  let y := if row.sign then (1-t.2,1-t.1) else t
  let p := fineAxisAt row.i d.left d.i box.left
  let q := fineAxisAt row.j d.right d.j box.right
  let z0 := if row.sign then reflect q.2.1 else q.1
  let z1 := if row.sign then reflect q.1 else q.2.1
  have Hc :
      row.i < 42 ∧ row.j < 42 ∧ d.i < 42 ∧ d.j < 42 ∧
      legal row.i d.left d.i = true ∧ legal row.j d.right d.j = true ∧
      fineAxisCheck row.i d.left d.i = true ∧ fineAxisCheck row.j d.right d.j = true ∧
      0 ≤ box.left.1 ∧ 0 ≤ box.right.1 ∧ 0 ≤ box.ratio.1 ∧
      (0 < d.left.length+d.right.length ∨ d.i ≠ row.i ∨ d.j ≠ row.j) ∧ d.band.1 ≤ 208 ∧ d.band.2 ≤ 208 ∧
      0 < p.2.2.1 ∧ 0 < q.2.2.1 ∧ -419 ≤ d.first ∧ d.first ≤ d.last ∧ d.last < 419 ∧
      cut d.first ≤ box.ratio.1*q.2.2.1/p.2.2.2 ∧
      box.ratio.2*q.2.2.2/p.2.2.1 ≤ cut (d.last+1) ∧
      (List.range (d.last-d.first+1).toNat).all (fun k => tableCheck row d (d.first+k)) = true := by
    unfold checkMovingGeom at hc
    simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
    dsimp only [p,q,z0,z1]
    aesop (add safe (by omega))
  obtain ⟨hi,hj,hdi,hdj,hL,hR,hacL,hacR,hL0,hR0,hr0,hgrow,hba,hbb,hwp,htp,hfirst,hord,hlast,
    hcl,hch,hrows⟩ := Hc
  obtain ⟨hLe,hLw⟩ := fineAxisAt_sound hi hdi hL hacL hL0 hbox.1 (legal_digits hL)
  obtain ⟨hRe,hRw⟩ := fineAxisAt_sound hj hdj hR hacR hR0 hbox.2.1 (legal_digits hR)
  change EndBounds q.1 q.2.1 t.1 t.2 at hRe
  change EndBounds p.1 p.2.1 l.1 l.2 at hLe
  have hYe : EndBounds z0 z1 y.1 y.2 := by
    by_cases hs : row.sign = true
    · simp only [z0,z1,y,hs,if_true]
      exact reflect_bounds hRe
    · simp only [z0,z1,y,hs,Bool.false_eq_true,if_false]
      exact hRe
  have hratio := ratio_bounds hLw hRw hwp htp hr0 hbox.2.2.1 hbox.2.2.2
  have hCL : (cut d.first : ℝ) ≤ ((box.ratio.1*q.2.2.1/p.2.2.2:Rat):ℝ) := by exact_mod_cast hcl
  have hCH : ((box.ratio.2*q.2.2.2/p.2.2.1:Rat):ℝ) ≤ (cut (d.last+1):ℝ) := by exact_mod_cast hch
  have hwp' : (0:ℝ) < p.2.2.1 := by exact_mod_cast hwp
  have htp' : (0:ℝ) < q.2.2.1 := by exact_mod_cast htp
  have hlpos : l.1 < l.2 := sub_pos.mp (hwp'.trans_le hLw.1)
  have htpos : t.1 < t.2 := sub_pos.mp (htp'.trans_le hRw.1)
  have hypos : y.1 < y.2 := by
    by_cases hs : row.sign = true
    · simp only [y,hs,if_true]; linarith
    · simpa only [y,hs,Bool.false_eq_true,if_false] using htpos
  have hr' : (0:ℝ) ≤ r := (show (0:ℝ) ≤ box.ratio.1 by exact_mod_cast hr0).trans hbox.2.2.1
  obtain ⟨z,hzl,hzh,hzx⟩ := inverse_child_band hlpos hypos hr' (by simpa [movingEnd,l,t,y] using hlo) (by simpa [movingEnd,l,t,y] using hhi)
  let n := (d.last-d.first+1).toNat
  have hn : 0 < n := by dsimp [n]; omega
  have he : d.first+(n:Int)=d.last+1 := by dsimp [n]; omega
  have hlow : (cut d.first : ℝ) ≤ r*(t.2-t.1)/(l.2-l.1) := hCL.trans hratio.1
  have hhigh : r*(t.2-t.1)/(l.2-l.1) ≤ (cut (d.last+1):ℝ) := hratio.2.trans hCH
  obtain ⟨k,hk,hkl,hkh⟩ := finite_cut_landing (fun k => (cut k:ℝ)) d.first n hn hlow
    (by simpa only [he] using hhigh)
  refine ⟨z,d.first+k,⟨hdi,hdj,by omega,by dsimp [n] at hk; omega,hL,hR,hgrow,legal_shape hi hL hS1,legal_shape hj hR hS2,
    hkl,hkh,List.all_eq_true.mp hrows k (List.mem_range.mpr hk),hzl,hzh,hzx⟩,?_,?_⟩
  · change d.first ≤ d.first+(k:Int)
    omega
  · change d.first+(k:Int) ≤ d.last
    dsimp [n] at hk
    omega



#print axioms moving_geom_sound_witness
end Berstein.AdaptiveHazelTraceCheck
