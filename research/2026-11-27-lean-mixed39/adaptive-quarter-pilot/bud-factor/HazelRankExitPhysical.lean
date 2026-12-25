import HazelRankExitReach

namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelPeriodPilot

/-- The exact first ratio bin, rather than the coarser 1/12 bound,
is needed in the reach tests. -/
theorem ratio_floor_checked : (List.range 420).all (fun i =>
    decide (ratioFloor ≤ HazelChart.cuts[i]!)) = true := by decide +kernel

theorem cut_floor {k : Int} (hk : -419 ≤ k ∧ k ≤ 0) : ratioFloor ≤ cut k := by
  have hi : (419+k).toNat < 420 := by omega
  have H := of_decide_eq_true (List.all_eq_true.mp ratio_floor_checked _ (List.mem_range.mpr hi))
  simpa [cut,hk.2] using H

theorem ratio_floor_pos : 0 < ratioFloor := cut_positive (by omega : (-419:Int) ≤ -419 ∧ (-419:Int) ≤ 419)
theorem ratio_floor_le_one : ratioFloor ≤ 1 := (cut_negative_bounds (by omega : (-419:Int) ≤ -419 ∧ (-419:Int) ≤ 0)).2

theorem precise_ratio_uniform {rows : Rows} {n : Node} (hn : Admissible rows n) :
    (ratioFloor:ℝ) ≤ n.ratio ∧ n.ratio ≤ 1 := by
  have h := hn.2.1.2.2
  let k : Int := (n.id%419:Int)-419
  have hk : -419 ≤ k ∧ k < 0 := by dsimp [k]; omega
  have hl : (ratioFloor:ℝ) ≤ cut k := by exact_mod_cast cut_floor ⟨hk.1,hk.2.le⟩
  have hh : (cut (k+1):ℝ) ≤ 1 := by exact_mod_cast (cut_negative_bounds (by omega : -419≤k+1 ∧ k+1≤0)).2
  exact ⟨hl.trans h.1,h.2.trans hh⟩

/-- Real ratio feasibility, independently of the continued fraction
geometry. u and v are the normalized multipliers of the physical
left/right widths. r and r*v/u are the ratios before and after, with
canonical order ignored. -/
theorem width_feasibility {c r u v : ℝ} (hc : 0<c)
    (hr : c ≤ r ∧ r ≤ 1/c) (hu : 0<u) (hv : 0<v)
    (hn : c ≤ r*v/u ∧ r*v/u ≤ 1/c) :
    c^2*v ≤ u ∧ c^2*u ≤ v := by
  have hhi : r*v ≤ u/c := by
    simpa [div_eq_mul_inv,mul_comm] using (div_le_iff₀ hu).mp hn.2
  have hhic : r*v*c ≤ u := (le_div_iff₀ hc).mp hhi
  have h1 : c*c*v ≤ r*v*c := by
    have H := mul_le_mul_of_nonneg_right hr.1 (mul_nonneg hv.le hc.le)
    nlinarith
  have hlo : c*u ≤ r*v := (le_div_iff₀ hu).mp hn.1
  have hrc : r*c ≤ 1 := by
    apply (le_div_iff₀ hc).mp hr.2
  have h2 : c*c*u ≤ c*(r*v) := by
    have H := mul_le_mul_of_nonneg_left hlo hc.le
    nlinarith
  have h3 : c*(r*v) ≤ v := by
    have H := mul_le_mul_of_nonneg_right hrc hv.le
    nlinarith
  exact ⟨by simpa [pow_two] using h1.trans hhic,by simpa [pow_two] using h2.trans h3⟩

theorem canonical_raw_ratio {c r R : ℝ} {k : Int} (hc : 0<c) (hc1 : c≤1)
    (hR : 0<R) (hr : c≤r ∧ r≤1) (he : r = if k<0 then R else 1/R) :
    c ≤ R ∧ R ≤ 1/c := by
  have h1 : (1:ℝ) ≤ 1/c := by
    apply (le_div_iff₀ hc).mpr
    simpa using hc1
  by_cases hk : k<0
  · rw [if_pos hk] at he
    rw [he] at hr
    exact ⟨hr.1,hr.2.trans h1⟩
  · rw [if_neg hk] at he
    rw [he] at hr
    have hleft : 1 ≤ R := by simpa using (div_le_iff₀ hR).mp hr.2
    have hright : c*R ≤ 1 := (le_div_iff₀ hR).mp hr.1
    exact ⟨hc1.trans hleft,(le_div_iff₀ hc).mpr (by simpa [mul_comm] using hright)⟩

/-- Exact ratio feasibility for the same selected donor of the
bounded ranked path, including a possible canonical swap. -/
theorem bounded_width_feasibility (hg : geometryCheck = true)
    {rows : Rows} {n m : RankedNode} {d : TraceDonor} {q : ℝ} {k : Int}
    (hn : Admissible rows n.node) (hm : Admissible rows m.node)
    (h : BoundedRelAt rows n m d q k) :
    let row := canonicalRow rows n.node.id
    let L := actualAxis row.i d.left d.i n.node.a
    let R := actualAxis row.j d.right d.j n.node.b
    (ratioFloor:ℝ)^2*(R.2-R.1) ≤ L.2-L.1 ∧
      (ratioFloor:ℝ)^2*(L.2-L.1) ≤ R.2-R.1 := by
  let row := canonicalRow rows n.node.id
  let L := actualAxis row.i d.left d.i n.node.a
  let R := actualAxis row.j d.right d.j n.node.b
  have hc : (0:ℝ)<ratioFloor := by exact_mod_cast ratio_floor_pos
  have hc1 : (ratioFloor:ℝ)≤1 := by exact_mod_cast ratio_floor_le_one
  have ⟨hri,hrj⟩ := canonical_states (rows := rows) hn.1
  obtain ⟨hgood,hcap,_,_,_,hR,_,_⟩ := h
  unfold GoodAt at hgood
  obtain ⟨_,_,_,_,hLleg,hRleg,_,_,_,_,_,_,_,_,_⟩ := hgood
  have hcap8 : donorLength d ≤ 8 := hcap.trans (min_le_left _ _)
  unfold donorLength at hcap8
  have hLm : (⟨row.i,d.left,d.i⟩ : Move) ∈ reachMoves :=
    reach_moves_complete hri hLleg (by omega)
  have hRm : (⟨row.j,d.right,d.j⟩ : Move) ∈ reachMoves :=
    reach_moves_complete hrj hRleg (by omega)
  obtain ⟨hLw,hLp⟩ := move_geometry_sound hg hLm hn.2.1.1
  obtain ⟨hRw,hRp⟩ := move_geometry_sound hg hRm hn.2.1.2.1
  have hu : 0 < L.2-L.1 := (show (0:ℝ)<(moveBounds ⟨row.i,d.left,d.i⟩).1 by exact_mod_cast hLp).trans_le hLw.1
  have hv : 0 < R.2-R.1 := (show (0:ℝ)<(moveBounds ⟨row.j,d.right,d.j⟩).1 by exact_mod_cast hRp).trans_le hRw.1
  have hpre := precise_ratio_uniform hn
  have hpost := precise_ratio_uniform hm
  have hrpos : 0<n.node.ratio := hc.trans_le hpre.1
  have hrraw : 0 < n.node.ratio*(R.2-R.1)/(L.2-L.1) :=
    div_pos (mul_pos hrpos hv) hu
  have h1 : (1:ℝ) ≤ 1/(ratioFloor:ℝ) := by
    apply (le_div_iff₀ hc).mpr
    simpa using hc1
  exact width_feasibility hc ⟨hpre.1,hpre.2.trans h1⟩ hu hv
    (canonical_raw_ratio hc hc1 hrraw hpost hR)

theorem bounded_exit_left (hg : geometryCheck = true) (he : exitReachCheck = true)
    {rows : Rows} {n m : RankedNode} {d : TraceDonor} {q : ℝ} {k : Int}
    (hn : Admissible rows n.node) (hm : Admissible rows m.node)
    (h : BoundedRelAt rows n m d q k)
    (hpos : 0<n.level) (h13 : n.level≤13)
    (hmon : monitored (canonicalRow rows n.node.id).i = true)
    (hbreak : extremeFlag (canonicalRow rows n.node.id).i d.left d.i
      (low (canonicalRow rows n.node.id).i) = false) :
    exitMatch ⟨(canonicalRow rows n.node.id).i,d.left,d.i⟩ ≤
      exitLimit (canonicalRow rows n.node.id).i n.level := by
  have ⟨hri,hrj⟩ := canonical_states (rows := rows) hn.1
  have hfeasible := (bounded_width_feasibility hg hn hm h).1
  obtain ⟨hgood,hcap,_,_,_,_,_,_⟩ := h
  unfold GoodAt at hgood
  obtain ⟨_,_,_,_,hLleg,hRleg,_,_,_,_,_,_,_,_,_⟩ := hgood
  have hcap8 : donorLength d ≤ 8 := hcap.trans (min_le_left _ _)
  unfold donorLength at hcap8 hcap
  exact exit_reach_sound hg he (reach_moves_complete hri hLleg (by omega))
    (reach_moves_complete hrj hRleg (by omega)) hpos h13 hcap hmon hbreak
    hn.2.1.1 hn.2.1.2.1 hfeasible

theorem bounded_exit_right (hg : geometryCheck = true) (he : exitReachCheck = true)
    {rows : Rows} {n m : RankedNode} {d : TraceDonor} {q : ℝ} {k : Int}
    (hn : Admissible rows n.node) (hm : Admissible rows m.node)
    (h : BoundedRelAt rows n m d q k)
    (hpos : 0<n.level) (h13 : n.level≤13)
    (hmon : monitored (canonicalRow rows n.node.id).j = true)
    (hbreak : extremeFlag (canonicalRow rows n.node.id).j d.right d.j
      (low (canonicalRow rows n.node.id).j) = false) :
    exitMatch ⟨(canonicalRow rows n.node.id).j,d.right,d.j⟩ ≤
      exitLimit (canonicalRow rows n.node.id).j n.level := by
  have ⟨hri,hrj⟩ := canonical_states (rows := rows) hn.1
  have hfeasible := (bounded_width_feasibility hg hn hm h).2
  obtain ⟨hgood,hcap,_,_,_,_,_,_⟩ := h
  unfold GoodAt at hgood
  obtain ⟨_,_,_,_,hLleg,hRleg,_,_,_,_,_,_,_,_,_⟩ := hgood
  have hcap8 : donorLength d ≤ 8 := hcap.trans (min_le_left _ _)
  unfold donorLength at hcap8 hcap
  exact exit_reach_sound hg he (reach_moves_complete hrj hRleg (by omega))
    (reach_moves_complete hri hLleg (by omega)) hpos h13 (by simpa [Nat.add_comm] using hcap) hmon hbreak
    hn.2.1.2.1 hn.2.1.1 hfeasible

#print axioms ratio_floor_checked
#print axioms bounded_width_feasibility
#print axioms bounded_exit_left
#print axioms bounded_exit_right
end Berstein.HazelRankPilot
