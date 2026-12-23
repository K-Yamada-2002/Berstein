import AdaptiveBudRoot

namespace Berstein.AdaptiveBudPacket
open Berstein.AdaptiveWidth

noncomputable def affineBand (u v u' v' r q : ℝ) :=
  AdaptiveWidth.mix u u' r + AdaptiveWidth.mix (v-u) (v'-u') r*q

/-- The child band is an affine copy of the parent's weighted projection.
No searching or topological argument is involved in the coordinate change. -/
theorem affine_projection {u v u' v' r q : ℝ} (hr : 0 ≤ r) :
    AdaptiveWidth.mix (u+(v-u)*q) (u'+(v'-u')*q) r = affineBand u v u' v' r q := by
  unfold affineBand AdaptiveWidth.mix
  have h : 1+r ≠ 0 := by linarith
  field_simp [h]
  ring

theorem realKnot_affine (u v : ℝ) (k : Nat) :
    realKnot u v k = u+(v-u)*(k/36:ℝ) := by
  unfold realKnot
  ring

theorem affine_positive {u v u' v' r : ℝ} (hu : u < v) (hv : u' < v') (hr : 0 ≤ r) :
    0 < AdaptiveWidth.mix (v-u) (v'-u') r := by
  unfold AdaptiveWidth.mix
  have hx := sub_pos.mpr hu
  have hy := sub_pos.mpr hv
  positivity

theorem inverse_child_band {u v u' v' r x : ℝ} {a b : Nat}
    (hu : u < v) (hv : u' < v') (hr : 0 ≤ r)
    (hl : AdaptiveWidth.mix (realKnot u v a) (realKnot u' v' a) r ≤ x)
    (hh : x ≤ AdaptiveWidth.mix (realKnot u v b) (realKnot u' v' b) r) :
    ∃ q : ℝ, (a/36:ℝ) ≤ q ∧ q ≤ (b/36:ℝ) ∧ affineBand u v u' v' r q = x := by
  let w := AdaptiveWidth.mix (v-u) (v'-u') r
  let l := AdaptiveWidth.mix u u' r
  have hw : 0 < w := affine_positive hu hv hr
  let q := (x-l)/w
  rw [realKnot_affine,realKnot_affine,affine_projection hr] at hl hh
  unfold affineBand at hl hh
  refine ⟨q, ?_, ?_, ?_⟩
  · apply (le_div_iff₀ hw).2
    change (a/36:ℝ)*w ≤ x-l
    linarith [show w = _ from rfl, show l = _ from rfl]
  · apply (div_le_iff₀ hw).2
    change x-l ≤ (b/36:ℝ)*w
    linarith [show w = _ from rfl, show l = _ from rfl]
  · unfold affineBand q
    change l+w*((x-l)/w) = x
    rw [mul_comm w, div_mul_cancel₀ _ hw.ne']
    ring

/-- Substituting the child width ratio into its pair coordinate commutes
with mapping back into the parent, for arbitrary child points. -/
theorem child_mix_commutes {u v u' v' r p q : ℝ}
    (hu : u < v) (hv : u' < v') (hr : 0 ≤ r) :
    affineBand u v u' v' r (AdaptiveWidth.mix p q (r*(v'-u')/(v-u))) =
      AdaptiveWidth.mix (u+(v-u)*p) (u'+(v'-u')*q) r := by
  have hx := sub_pos.mpr hu
  have hy := sub_pos.mpr hv
  have h1 : 1+r ≠ 0 := by positivity
  have h2 : 1+r*(v'-u')/(v-u) ≠ 0 := by positivity
  unfold affineBand AdaptiveWidth.mix
  field_simp [h1,h2,hx.ne'] <;> ring

theorem mix_reflect {p q t : ℝ} (ht : 0 ≤ t) :
    AdaptiveWidth.mix (1-p) (1-q) t = 1-AdaptiveWidth.mix p q t := by
  unfold AdaptiveWidth.mix
  field_simp [show 1+t ≠ 0 by positivity]
  ring

theorem mix_swap {p q t : ℝ} (ht : 0 < t) :
    AdaptiveWidth.mix q p (1/t) = AdaptiveWidth.mix p q t := by
  unfold AdaptiveWidth.mix
  have h1 : 1+t ≠ 0 := by positivity
  have h2 : 1+1/t ≠ 0 := by positivity
  field_simp [h1,h2,ht.ne'] <;> ring

theorem actual_donor_width_pos {d : Donor} (hd : d ∈ donors) {a b : ℝ}
    (ha : Encl sides[3]!.shape a) (hb : Encl sides[4]!.shape b) :
    let x := actualAxis exactData 3 d.left d.i a
    let y := actualAxis exactData 4 d.right d.j b
    x.1 < x.2 ∧ y.1 < y.2 := by
  have hc := List.all_eq_true.mp fourDonorsChecked d hd
  obtain ⟨hl,hr⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp axes_checked d hd)
  have hi := List.all_eq_true.mp inputs_checked d hd
  unfold inputsCheck at hi
  simp only [Bool.and_eq_true, decide_eq_true_eq] at hi
  obtain ⟨⟨⟨⟨⟨⟨⟨hli,hrj⟩,hl0⟩,hl1⟩,hr0⟩,hr1⟩,hld⟩,hrd⟩ := hi
  obtain ⟨hL,hR⟩ := actual_hulls d hd
  have hL' := checked_axis_actual hl exact_data_enclosed (by decide : 3 < 15) hli ⟨hl0,hl1⟩
    (fun n hn => of_decide_eq_true (List.all_eq_true.mp hld n hn)) hL ha
  have hR' := checked_axis_actual hr exact_data_enclosed (by decide : 4 < 15) hrj ⟨hr0,hr1⟩
    (fun n hn => of_decide_eq_true (List.all_eq_true.mp hrd n hn)) hR hb
  obtain ⟨_,_,_,_,hw,ht,_,_,_,_,_,_,_⟩ := check_facts hc
  have hw' : (0 : ℝ) < (axis 3 d.left d.i).2.2.1 := by exact_mod_cast hw
  have ht' : (0 : ℝ) < (axis 4 d.right d.j).2.2.1 := by exact_mod_cast ht
  exact ⟨sub_pos.mp (hw'.trans_le hL'.2.1),sub_pos.mp (ht'.trans_le hR'.2.1)⟩

/-- Every target in the inward rational Bud entrance maps by a legal positive
digit donor to a real normalized child-band value in at least one of
the checked rows. Iteration across the full table is not yet proved. -/
theorem bud_root_child_band {y : ℝ}
    (h1 : 4377195833022159576/1000000000000000000 ≤ y)
    (h2 : y ≤ 437739/100000) :
    ∃ x : ℝ, rootHeight x = y ∧ ∃ d ∈ donors, ∃ q : ℝ,
      let a := actualAxis exactData 3 d.left d.i (18/41)
      let b := actualAxis exactData 4 d.right d.j (30/43)
      (cut d.first : ℝ) < rootRatio*(b.2-b.1)/(a.2-a.1) ∧
      rootRatio*(b.2-b.1)/(a.2-a.1) < (cut (d.last+1) : ℝ) ∧
      (List.range (d.last-d.first+1).toNat).all (fun k => rowCheck d (d.first+k)) = true ∧
      0 < d.left.length+d.right.length ∧
      (d.band.1/36:ℝ) ≤ q ∧ q ≤ (d.band.2/36:ℝ) ∧
      affineBand a.1 a.2 (1-b.2) (1-b.1) rootRatio q = x := by
  obtain ⟨x,hx,d,hd,hlo,hhi,hrows,hgrow,hl,hh⟩ := bud_root_one_step h1 h2
  obtain ⟨hp,hq⟩ := actual_donor_width_pos hd root_shapes.1 root_shapes.2
  have hq' : 1-(actualAxis exactData 4 d.right d.j (30/43)).2 <
      1-(actualAxis exactData 4 d.right d.j (30/43)).1 := by linarith
  have hr : (0 : ℝ) ≤ rootRatio := by
    have h : (0 : ℝ) ≤ ratioLow := by exact_mod_cast (show 0 ≤ ratioLow by decide +kernel)
    exact h.trans root_ratio_box.1
  obtain ⟨q,hql,hqh,hqeq⟩ := inverse_child_band hp hq' hr hl hh
  exact ⟨x,hx,d,hd,q,hlo,hhi,hrows,hgrow,hql,hqh,hqeq⟩

theorem finite_cut_landing (f : Int → ℝ) (k : Int) (n : Nat) {x : ℝ}
    (hn : 0 < n) (hl : f k ≤ x) (hh : x ≤ f (k+n)) :
    ∃ j < n, f (k+j) ≤ x ∧ x ≤ f (k+j+1) := by
  induction n generalizing k with
  | zero => omega
  | succ n ih =>
    by_cases H : x ≤ f (k+1)
    · exact ⟨0,by omega,by simpa using hl,by simpa using H⟩
    · have hn' : 0 < n := by
        by_contra! h
        have hn0 : n=0 := by omega
        subst n
        exact H (by simpa using hh)
      obtain ⟨j,hj,ha,hb⟩ := ih (k+1) hn' (le_of_lt (lt_of_not_ge H))
        (by simpa [add_assoc,add_comm,add_left_comm] using hh)
      refine ⟨j+1,by omega,?_,?_⟩
      · simpa [add_assoc,add_comm,add_left_comm] using ha
      · simpa [add_assoc,add_comm,add_left_comm] using hb

theorem checked_bin_landing {d : Donor} (hd : d ∈ donors) {r : ℝ}
    (hl : (cut d.first:ℝ) < r) (hh : r < (cut (d.last+1):ℝ)) :
    ∃ k : Int, d.first ≤ k ∧ k ≤ d.last ∧
      (cut k : ℝ) ≤ r ∧ r ≤ (cut (k+1):ℝ) ∧ rowCheck d k = true := by
  have hOrder : d.first ≤ d.last := by
    have H : donors.all (fun d => decide (d.first ≤ d.last)) = true := by decide +kernel
    exact of_decide_eq_true (List.all_eq_true.mp H d hd)
  let n := (d.last-d.first+1).toNat
  have hn : 0 < n := by dsimp [n]; omega
  have he : d.first+(n:Int) = d.last+1 := by dsimp [n]; omega
  obtain ⟨j,hj,ha,hb⟩ := finite_cut_landing (fun k => (cut k:ℝ)) d.first n hn hl.le
    (by simpa only [he] using hh.le)
  have hc := check_facts (List.all_eq_true.mp fourDonorsChecked d hd)
  unfold NumericFacts at hc
  obtain ⟨_,_,_,_,_,_,_,_,hrows,_,_,_,_⟩ := hc
  exact ⟨d.first+j, by omega,by omega,ha,hb,List.all_eq_true.mp hrows j (List.mem_range.mpr hj)⟩

def childParity (d : Donor) : Nat := (1+d.left.length+d.right.length)%2
def childFlip (d : Donor) (k : Int) : Bool :=
  decide ((d.left.length % 2 + if childParity d = 1 ∧ k ≥ 0 then 1 else 0) % 2 = 1)

theorem literal_bands_valid {d : Donor} (hd : d ∈ donors) {k : Int}
    (hc : rowCheck d k = true) :
    ∀ p ∈ fixedRow (rowId k d.i d.j (childParity d)), p.1 ≤ 36 ∧ p.2 ≤ 36 := by
  -- All nonempty definitions of fixedRow are checked; all other IDs give [].
  intro p hp
  unfold fixedRow at hp
  split at hp <;> simp_all <;> rcases hp with rfl|rfl <;> decide

theorem row_check_semantic {d : Donor} (hd : d ∈ donors) {k : Int}
    (hc : rowCheck d k = true) {q : ℝ}
    (hl : (d.band.1/36:ℝ) ≤ q) (hh : q ≤ (d.band.2/36:ℝ)) :
    ∃ p ∈ fixedRow (rowId k d.i d.j (childParity d)),
      (p.1/36:ℝ) ≤ (if childFlip d k then 1-q else q) ∧
      (if childFlip d k then 1-q else q) ≤ (p.2/36:ℝ) := by
  unfold rowCheck at hc
  obtain ⟨p,hp,hp'⟩ := List.any_eq_true.mp hc
  have hv := literal_bands_valid hd hc p hp
  refine ⟨p,hp,?_⟩
  dsimp only at hp'
  by_cases h : (d.left.length % 2 + if (1+d.left.length+d.right.length)%2 = 1 ∧ k ≥ 0 then 1 else 0) % 2 = 1
  · have H : 36-p.2 ≤ d.band.1 ∧ d.band.2 ≤ 36-p.1 := by
      rcases p with ⟨a,b⟩
      simpa only [h, if_true, Bool.and_eq_true, decide_eq_true_eq] using hp'
    have h1 : ((36-p.2:Nat):ℝ) ≤ d.band.1 := by exact_mod_cast H.1
    have h2 : (d.band.2:ℝ) ≤ ((36-p.1:Nat):ℝ) := by exact_mod_cast H.2
    rw [Nat.cast_sub hv.2] at h1
    rw [Nat.cast_sub hv.1] at h2
    have hf : childFlip d k = true := by exact decide_eq_true h
    rw [hf]
    simp only [if_true]
    constructor <;> norm_num at h1 h2 ⊢ <;> linarith
  · have H : p.1 ≤ d.band.1 ∧ d.band.2 ≤ p.2 := by
      rcases p with ⟨a,b⟩
      simpa only [h, if_false, Bool.and_eq_true, decide_eq_true_eq] using hp'
    have h1 : (p.1:ℝ) ≤ d.band.1 := by exact_mod_cast H.1
    have h2 : (d.band.2:ℝ) ≤ p.2 := by exact_mod_cast H.2
    have hf : childFlip d k = false := by exact decide_eq_false h
    rw [hf]
    simp only [Bool.false_eq_true,if_false]
    constructor <;> linarith

theorem bud_root_lands_in_row {y : ℝ}
    (h1 : 4377195833022159576/1000000000000000000 ≤ y)
    (h2 : y ≤ 437739/100000) :
    ∃ x : ℝ, rootHeight x = y ∧ ∃ d ∈ donors, ∃ q : ℝ, ∃ k : Int,
      let a := actualAxis exactData 3 d.left d.i (18/41)
      let b := actualAxis exactData 4 d.right d.j (30/43)
      (cut k : ℝ) ≤ rootRatio*(b.2-b.1)/(a.2-a.1) ∧
      rootRatio*(b.2-b.1)/(a.2-a.1) ≤ (cut (k+1):ℝ) ∧
      0 < d.left.length+d.right.length ∧
      affineBand a.1 a.2 (1-b.2) (1-b.1) rootRatio q = x ∧
      ∃ p ∈ fixedRow (rowId k d.i d.j (childParity d)),
        (p.1/36:ℝ) ≤ (if childFlip d k then 1-q else q) ∧
        (if childFlip d k then 1-q else q) ≤ (p.2/36:ℝ) := by
  obtain ⟨x,hx,d,hd,q,hlo,hhi,_,hgrow,hql,hqh,hqeq⟩ := bud_root_child_band h1 h2
  obtain ⟨k,_,_,hkl,hkh,hrow⟩ := checked_bin_landing hd hlo hhi
  exact ⟨x,hx,d,hd,q,k,hkl,hkh,hgrow,hqeq,row_check_semantic hd hrow hql hqh⟩

#print axioms bud_root_lands_in_row
#print axioms row_check_semantic
#print axioms checked_bin_landing
#print axioms actual_donor_width_pos
#print axioms bud_root_child_band
#print axioms inverse_child_band
#print axioms child_mix_commutes
#print axioms mix_reflect
#print axioms mix_swap
end Berstein.AdaptiveBudPacket
