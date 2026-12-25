import HazelRankStartReach
import HazelRankExitPhysical

namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry Berstein.AdaptiveBudCoverTree Berstein.HazelPeriodPilot

theorem actual_width_le_one {i j : Nat} {w : List Nat} {a : ℝ}
    (hi : i<42) (hj : j<42) (hl : legal i w j = true) (ha : 0≤a) :
    (actualAxis i w j a).2-(actualAxis i w j a).1 ≤ 1 := by
  have H := endpoint_order hj
  have H' := endpoint_order hi
  have hgap : exactLo i < exactHi i := by linarith [uniform_state_gap i hi]
  have hlo := legal_word_hull hi hl (x:=exactLo j) ⟨le_rfl,H.2.1⟩
  have hhi := legal_word_hull hi hl (x:=exactHi j) ⟨H.2.1,le_rfl⟩
  have hu0 : 0 ≤ AdaptiveWidthGeometry.coord (exactLo i) (exactHi i) a (wordImage w (exactLo j)) := by
    unfold AdaptiveWidthGeometry.coord
    exact mul_nonneg (div_nonneg (sub_nonneg.mpr hlo.1) (sub_nonneg.mpr hgap.le))
      (AdaptiveWidthGeometry.factor_nonneg (H'.1.trans H'.2.1) (H'.1.trans hlo.1) ha)
  have hv0 : 0 ≤ AdaptiveWidthGeometry.coord (exactLo i) (exactHi i) a (wordImage w (exactHi j)) := by
    unfold AdaptiveWidthGeometry.coord
    exact mul_nonneg (div_nonneg (sub_nonneg.mpr hhi.1) (sub_nonneg.mpr hgap.le))
      (AdaptiveWidthGeometry.factor_nonneg (H'.1.trans H'.2.1) (H'.1.trans hhi.1) ha)
  have hu1 := coord_unit H'.1 hlo.1 hlo.2 hgap ha
  have hv1 := coord_unit H'.1 hhi.1 hhi.2 hgap ha
  unfold actualAxis actualChild AdaptiveBudPacket.actualChild
  split <;> simp only <;> linarith

theorem geometry_shape_nonneg (hg : geometryCheck = true)
    {m : Move} (hm : m ∈ reachMoves) {a : ℝ}
    (ha : Encl sides[m.src]!.shape a) : 0 ≤ a := by
  have H := List.all_eq_true.mp hg ⟨m,moveBounds m⟩ (List.mem_map.mpr ⟨m,hm,rfl⟩)
  simp only [moveGeometryCheck,Bool.and_eq_true,decide_eq_true_eq] at H
  have hs : 0 ≤ sides[m.src]!.shape.1 := H.1.1.2.2.1
  exact (show (0:ℝ) ≤ sides[m.src]!.shape.1 by exact_mod_cast hs).trans ha.1

theorem start_match_length {m : Move} {z : Nat} (h : startMatch m z = true) :
    2 ≤ z ∧ z ≤ m.word.length+1 ∧ monitored m.dst = true := by
  simp only [startMatch,Bool.and_eq_true,decide_eq_true_eq] at h
  exact ⟨h.1.2.2.1,h.1.2.2.2,h.1.1⟩

/-- Actual focused/other landing ratio has a certified upper bound.
The before ratio is between c and 1/c; the actual move supplies the
two width multipliers and a hard total word-length cap. -/
theorem start_focus_ratio_bound (hg : geometryCheck = true) {bounds : Array Rat}
    (hc : startUpperCheck bounds = true)
    {m other : Move} (hm : m ∈ reachMoves) (ho : other ∈ reachMoves)
    (hsrc : other.src < 42) (hdst : other.dst<42)
    (hleg : legal other.src other.word other.dst = true)
    (hlen : m.word.length+other.word.length≤8)
    {z : Nat} (hmatch : startMatch m z = true)
    {a b r : ℝ} (ha : Encl sides[m.src]!.shape a) (hb : Encl sides[other.src]!.shape b)
    (hr : (ratioFloor:ℝ) ≤ r) :
    let L := actualAxis m.src m.word m.dst a
    let R := actualAxis other.src other.word other.dst b
    (L.2-L.1)/(r*(R.2-R.1)) ≤ (startUpper bounds m.dst other.dst z:ℝ) := by
  let L := actualAxis m.src m.word m.dst a
  let R := actualAxis other.src other.word other.dst b
  have hfloor : (0:ℝ)<ratioFloor := by exact_mod_cast ratio_floor_pos
  have hd : 8-m.word.length≤8 := by omega
  have hmz := start_match_length hmatch
  obtain ⟨hLw,hLp⟩ := move_geometry_sound hg hm ha
  obtain ⟨hRw,hRp⟩ := move_geometry_sound hg ho hb
  have hmin := lower_landing_le ho hdst hd (by omega : other.word.length≤8-m.word.length)
  have hminpos := lower_landing_pos hg hdst hd
  have hmin' : (lowerLanding other.dst (8-m.word.length):ℝ) ≤ (moveBounds other).1 := by
    exact_mod_cast hmin
  have hminp : (0:ℝ)<lowerLanding other.dst (8-m.word.length) := by exact_mod_cast hminpos
  have hlowR := hmin'.trans hRw.1
  have hRpos := hminp.trans_le hlowR
  have hLpos : 0 < L.2-L.1 :=
    (show (0:ℝ)<(moveBounds m).1 by exact_mod_cast hLp).trans_le hLw.1
  have hR1 := actual_width_le_one hsrc hdst hleg (geometry_shape_nonneg hg ho hb)
  have hlo : lowerLanding other.dst (8-m.word.length) ≤ 1 := by
    exact_mod_cast hlowR.trans hR1
  have hU := start_upper_sound hc hm (by omega : z<10) hdst hmatch hlo
  have hU' : (moveBounds m).2/((ratioFloor:ℝ)*lowerLanding other.dst (8-m.word.length)) ≤
      startUpper bounds m.dst other.dst z := by exact_mod_cast hU
  have hden : 0<r*(R.2-R.1) := mul_pos (hfloor.trans_le hr) hRpos
  have hden0 : 0<(ratioFloor:ℝ)*lowerLanding other.dst (8-m.word.length) := mul_pos hfloor hminp
  have hdenle : (ratioFloor:ℝ)*lowerLanding other.dst (8-m.word.length) ≤ r*(R.2-R.1) :=
    mul_le_mul hr hlowR hminp.le (hfloor.trans_le hr).le
  have hUpos : 0 ≤ ((moveBounds m).2:ℝ) := hLpos.le.trans hLw.2
  exact ((div_le_div_of_nonneg_right hLw.2 hden.le).trans
    (div_le_div_of_nonneg_left hUpos hden0 hdenle)).trans hU'

/-- Every actual first-rank landing with a positive first band obeys
the exact rank-conditioned test. The global bound covers ranks 1–7. -/
theorem least_rank_first_nonempty {p : RankPack} {rows : Rows} (ht : stepCheck p rows = true)
    {n : RankedNode} (hn : LeastRank rows (packMasks p) 13 n)
    (hmon : monitoredRow (canonicalRow rows n.node.id) = true) :
    ((packFirst p n.level)[n.node.id]?.getD []).isEmpty = false := by
  obtain ⟨b,hb,_⟩ := least_rank_in_first_band ht hn hmon
  unfold canonicalNeed at hb
  obtain ⟨u,hu,_⟩ := List.mem_map.mp hb
  cases H : (packFirst p n.level)[n.node.id]?.getD [] <;> simp_all

/-- Map an actual focused left-arm landing to the canonical row
ratio constraint, in either orientation. -/
theorem focused_landing_left {bounds : Array Rat} {p : RankPack} {rows : Rows}
    (hglobal : globalStartCheck bounds = true) (hstarts : rankStartCheck bounds p rows = true)
    (hpack : stepCheck p rows = true)
    {n m : RankedNode} {d : TraceDonor} {q : ℝ} {k : Int} {z : Nat}
    (_hn : Admissible rows n.node) (hm : LeastRank rows (packMasks p) 13 m)
    (h : BoundedRelAt rows n m d q k)
    (hz : z<10) (hmon : monitored d.i = true)
    (hpos : 0<n.node.ratio*
      ((actualAxis (canonicalRow rows n.node.id).j d.right d.j n.node.b).2-
       (actualAxis (canonicalRow rows n.node.id).j d.right d.j n.node.b).1)/
      ((actualAxis (canonicalRow rows n.node.id).i d.left d.i n.node.a).2-
       (actualAxis (canonicalRow rows n.node.id).i d.left d.i n.node.a).1))
    (hupper : 1/(n.node.ratio*
      ((actualAxis (canonicalRow rows n.node.id).j d.right d.j n.node.b).2-
       (actualAxis (canonicalRow rows n.node.id).j d.right d.j n.node.b).1)/
      ((actualAxis (canonicalRow rows n.node.id).i d.left d.i n.node.a).2-
       (actualAxis (canonicalRow rows n.node.id).i d.left d.i n.node.a).1)) ≤
      (startUpper bounds d.i d.j z:ℝ)) :
    z ≤ startLimit m.level := by
  let row := canonicalRow rows n.node.id
  let raw := n.node.ratio*
      ((actualAxis row.j d.right d.j n.node.b).2-(actualAxis row.j d.right d.j n.node.b).1)/
      ((actualAxis row.i d.left d.i n.node.a).2-(actualAxis row.i d.left d.i n.node.a).1)
  have hfloor : (0:ℝ)<ratioFloor := by exact_mod_cast ratio_floor_pos
  have hfloor1 : (ratioFloor:ℝ)≤1 := by exact_mod_cast ratio_floor_le_one
  have hpost := precise_ratio_uniform hm.1.1
  obtain ⟨hg,_,hID,_,_,hR,_,_⟩ := h
  change m.node.ratio = (if k<0 then raw else 1/raw) at hR
  unfold GoodAt at hg
  obtain ⟨hi,hj,hk1,hk2,_,_,_,_,_,_,_,_,_,_,_⟩ := hg
  have H := rowId_structure hi hj (actualParity_lt row d) ⟨hk1,hk2⟩
  have hI : (canonicalRow rows m.node.id).i = if k<0 then d.i else d.j := by
    unfold canonicalRow; simp only; rw [hID]; exact H.2.1
  have hJ : (canonicalRow rows m.node.id).j = if k<0 then d.j else d.i := by
    unfold canonicalRow; simp only; rw [hID]; exact H.2.2.1
  have hr := canonical_raw_ratio hfloor hfloor1 hpos hpost hR
  have hf : (ratioFloor:ℝ)≤1/raw := by
    apply (le_div_iff₀ hpos).mpr
    have H' := (le_div_iff₀ hfloor).mp hr.2
    simpa [mul_comm] using H'
  have hz7 := global_start_sound hglobal hi hj hz (by exact_mod_cast hf.trans hupper)
  by_cases hl : m.level<8
  · simpa [startLimit,show m.level≠13 by omega,show m.level≠12 by omega] using hz7
  · have hmon' : monitoredRow (canonicalRow rows m.node.id) = true := by
      unfold monitoredRow; rw [hI,hJ]; by_cases h : k<0 <;> simp [h,hmon]
    have hcheck := rank_start_at hstarts (by omega : 8≤m.level) hm.1.2.2.1 hm.1.1.1
      (least_rank_first_nonempty hpack hm hmon')
    have hb := hm.1.1.2.1.2.2
    let bin : Int := (m.node.id%419:Int)-419
    have hbin : -419≤bin ∧ bin<0 := by dsimp [bin]; omega
    by_cases hk : k<0
    · rw [if_pos hk] at hR
      have hc : (0:ℝ)<cut (bin+1) := by exact_mod_cast cut_positive (by omega : -419≤bin+1 ∧ bin+1≤419)
      have hcut : raw ≤ (cut (bin+1):ℝ) := hR ▸ hb.2
      apply row_start_left_sound hcheck hz
      rw [hI,hJ,if_pos hk,if_pos hk]
      exact_mod_cast (one_div_le_one_div_of_le hpos hcut).trans hupper
    · rw [if_neg hk] at hR
      have hcut : (cut bin:ℝ) ≤ 1/raw := hR ▸ hb.1
      apply row_start_right_sound hcheck hz
      rw [hI,hJ,if_neg hk,if_neg hk]
      exact_mod_cast hcut.trans hupper

theorem focused_landing_right {bounds : Array Rat} {p : RankPack} {rows : Rows}
    (hglobal : globalStartCheck bounds = true) (hstarts : rankStartCheck bounds p rows = true)
    (hpack : stepCheck p rows = true)
    {n m : RankedNode} {d : TraceDonor} {q : ℝ} {k : Int} {z : Nat}
    (_hn : Admissible rows n.node) (hm : LeastRank rows (packMasks p) 13 m)
    (h : BoundedRelAt rows n m d q k)
    (hz : z<10) (hmon : monitored d.j = true)
    (hpos : 0<n.node.ratio*
      ((actualAxis (canonicalRow rows n.node.id).j d.right d.j n.node.b).2-
       (actualAxis (canonicalRow rows n.node.id).j d.right d.j n.node.b).1)/
      ((actualAxis (canonicalRow rows n.node.id).i d.left d.i n.node.a).2-
       (actualAxis (canonicalRow rows n.node.id).i d.left d.i n.node.a).1))
    (hupper : (n.node.ratio*
      ((actualAxis (canonicalRow rows n.node.id).j d.right d.j n.node.b).2-
       (actualAxis (canonicalRow rows n.node.id).j d.right d.j n.node.b).1)/
      ((actualAxis (canonicalRow rows n.node.id).i d.left d.i n.node.a).2-
       (actualAxis (canonicalRow rows n.node.id).i d.left d.i n.node.a).1)) ≤
      (startUpper bounds d.j d.i z:ℝ)) :
    z ≤ startLimit m.level := by
  let row := canonicalRow rows n.node.id
  let raw := n.node.ratio*
      ((actualAxis row.j d.right d.j n.node.b).2-(actualAxis row.j d.right d.j n.node.b).1)/
      ((actualAxis row.i d.left d.i n.node.a).2-(actualAxis row.i d.left d.i n.node.a).1)
  have hfloor : (0:ℝ)<ratioFloor := by exact_mod_cast ratio_floor_pos
  have hfloor1 : (ratioFloor:ℝ)≤1 := by exact_mod_cast ratio_floor_le_one
  have hpost := precise_ratio_uniform hm.1.1
  obtain ⟨hg,_,hID,_,_,hR,_,_⟩ := h
  change m.node.ratio = (if k<0 then raw else 1/raw) at hR
  unfold GoodAt at hg
  obtain ⟨hi,hj,hk1,hk2,_,_,_,_,_,_,_,_,_,_,_⟩ := hg
  have H := rowId_structure hi hj (actualParity_lt row d) ⟨hk1,hk2⟩
  have hI : (canonicalRow rows m.node.id).i = if k<0 then d.i else d.j := by
    unfold canonicalRow; simp only; rw [hID]; exact H.2.1
  have hJ : (canonicalRow rows m.node.id).j = if k<0 then d.j else d.i := by
    unfold canonicalRow; simp only; rw [hID]; exact H.2.2.1
  have hr := canonical_raw_ratio hfloor hfloor1 hpos hpost hR
  have hz7 := global_start_sound hglobal hj hi hz (by exact_mod_cast hr.1.trans hupper)
  by_cases hl : m.level<8
  · simpa [startLimit,show m.level≠13 by omega,show m.level≠12 by omega] using hz7
  · have hmon' : monitoredRow (canonicalRow rows m.node.id) = true := by
      unfold monitoredRow; rw [hI,hJ]; by_cases h : k<0 <;> simp [h,hmon]
    have hcheck := rank_start_at hstarts (by omega : 8≤m.level) hm.1.2.2.1 hm.1.1.1
      (least_rank_first_nonempty hpack hm hmon')
    have hb := hm.1.1.2.1.2.2
    let bin : Int := (m.node.id%419:Int)-419
    have hbin : -419≤bin ∧ bin<0 := by dsimp [bin]; omega
    by_cases hk : k<0
    · rw [if_pos hk] at hR
      have hcut : (cut bin:ℝ) ≤ raw := hR ▸ hb.1
      apply row_start_right_sound hcheck hz
      rw [hI,hJ,if_pos hk,if_pos hk]
      exact_mod_cast hcut.trans hupper
    · rw [if_neg hk] at hR
      have hcut : 1/raw ≤ (cut (bin+1):ℝ) := hR ▸ hb.2
      have hrInv : 0 < 1/raw := one_div_pos.mpr hpos
      have hbound := one_div_le_one_div_of_le hrInv hcut
      have hbound' : 1/(cut (bin+1):ℝ) ≤ raw := by simpa using hbound
      apply row_start_left_sound hcheck hz
      rw [hI,hJ,if_neg hk,if_neg hk]
      exact_mod_cast hbound'.trans hupper

/-- Actual donor starts in either physical arm satisfy the first-rank
landing bound. The only extra premise is the local combinatorial
start-match condition (proved separately from the numerical reach). -/
theorem bounded_start_support (hg : geometryCheck = true) {bounds : Array Rat}
    {p : RankPack} {rows : Rows}
    (hc : startUpperCheck bounds = true) (hglobal : globalStartCheck bounds = true)
    (hstarts : rankStartCheck bounds p rows = true) (hpack : stepCheck p rows = true)
    {n m : RankedNode} {d : TraceDonor} {q : ℝ} {k : Int} {z : Nat}
    (hn : Admissible rows n.node) (hm : LeastRank rows (packMasks p) 13 m)
    (h : BoundedRelAt rows n m d q k) :
    let row := canonicalRow rows n.node.id
    (startMatch ⟨row.i,d.left,d.i⟩ z = true → z ≤ startLimit m.level) ∧
    (startMatch ⟨row.j,d.right,d.j⟩ z = true → z ≤ startLimit m.level) := by
  let row := canonicalRow rows n.node.id
  let L := actualAxis row.i d.left d.i n.node.a
  let R := actualAxis row.j d.right d.j n.node.b
  have ⟨hri,hrj⟩ := canonical_states (rows := rows) hn.1
  have hp := h
  obtain ⟨hg',hcap,_,_,_,_,_,_⟩ := hp
  unfold GoodAt at hg'
  obtain ⟨hdi,hdj,_,_,hLleg,hRleg,_,_,_,_,_,_,_,_,_⟩ := hg'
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
  have hfloor : (0:ℝ)<ratioFloor := by exact_mod_cast ratio_floor_pos
  have hfloor1 : (ratioFloor:ℝ)≤1 := by exact_mod_cast ratio_floor_le_one
  have hr : 0<n.node.ratio := hfloor.trans_le hpre.1
  have hraw : 0 < n.node.ratio*(R.2-R.1)/(L.2-L.1) :=
    div_pos (mul_pos hr hv) hu
  have hinv : (ratioFloor:ℝ)≤1/n.node.ratio :=
    hfloor1.trans (by apply (le_div_iff₀ hr).mpr; simpa using hpre.2)
  constructor
  · intro hmatch
    have H := start_match_length hmatch
    change 2≤z ∧ z≤d.left.length+1 ∧ monitored d.i=true at H
    have hup := start_focus_ratio_bound hg hc hLm hRm hrj hdj hRleg hcap8 hmatch
      hn.2.1.1 hn.2.1.2.1 hpre.1
    change (L.2-L.1)/(n.node.ratio*(R.2-R.1)) ≤ (startUpper bounds d.i d.j z:ℝ) at hup
    have he : 1/(n.node.ratio*(R.2-R.1)/(L.2-L.1)) =
        (L.2-L.1)/(n.node.ratio*(R.2-R.1)) := by field_simp
    exact focused_landing_left hglobal hstarts hpack hn hm h (by omega) H.2.2 hraw (he.symm ▸ hup)
  · intro hmatch
    have H := start_match_length hmatch
    change 2≤z ∧ z≤d.right.length+1 ∧ monitored d.j=true at H
    have hlen : d.right.length+d.left.length≤8 := by omega
    have hup := start_focus_ratio_bound hg hc hRm hLm hri hdi hLleg hlen hmatch
      hn.2.1.2.1 hn.2.1.1 hinv
    change (R.2-R.1)/((1/n.node.ratio)*(L.2-L.1)) ≤ (startUpper bounds d.j d.i z:ℝ) at hup
    have he : (R.2-R.1)/((1/n.node.ratio)*(L.2-L.1)) =
        n.node.ratio*(R.2-R.1)/(L.2-L.1) := by
      field_simp [hr.ne',hu.ne'] <;> ring
    exact focused_landing_right hglobal hstarts hpack hn hm h (by omega) H.2.2 hraw (he ▸ hup)

#print axioms focused_landing_right
#print axioms bounded_start_support

#print axioms actual_width_le_one
#print axioms start_focus_ratio_bound
#print axioms least_rank_first_nonempty
#print axioms focused_landing_left
end Berstein.HazelRankPilot
