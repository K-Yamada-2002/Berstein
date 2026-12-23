import HallRay.ContinuedFraction.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Rat.Cast.Order

/-! Finite, executable certificates for the true CF extrema of an
arbitrary finite ternary chart. Unlike the Bud pilot, the proof is not
specialized to the number of states or the two quadratic fields.
The minimum uses the largest available digit and the maximum uses the
smallest: every tail is in [0,1], so alternative digit branches are
ordered without computing extra quadratic expressions. -/
namespace Berstein.ExactTailChart
open HallRay.ContinuedFraction Filter
open scoped Topology
set_option maxHeartbeats 2000000

abbrev Box := Rat × Rat

structure Quad where
  a : Rat
  b : Rat
  rad : Nat
  sqrtLo : Rat
  sqrtHi : Rat
  deriving Inhabited

noncomputable def Quad.val (q : Quad) : ℝ :=
  (q.a:ℝ) + (q.b:ℝ) * Real.sqrt q.rad

def Quad.sqrtCheck (q : Quad) : Bool :=
  decide (0 ≤ q.sqrtLo ∧ 0 ≤ q.sqrtHi ∧
    q.sqrtLo*q.sqrtLo ≤ (q.rad:Rat) ∧ (q.rad:Rat) ≤ q.sqrtHi*q.sqrtHi)

theorem Quad.sqrtBounds (q : Quad) (h : q.sqrtCheck = true) :
    (q.sqrtLo:ℝ) ≤ Real.sqrt q.rad ∧ Real.sqrt q.rad ≤ (q.sqrtHi:ℝ) := by
  have H := of_decide_eq_true h
  have hp : (0:ℝ) ≤ q.sqrtLo := by exact_mod_cast H.1
  have hq : (0:ℝ) ≤ q.sqrtHi := by exact_mod_cast H.2.1
  have hl : (q.sqrtLo:ℝ)*(q.sqrtLo:ℝ) ≤ (q.rad:ℝ) := by exact_mod_cast H.2.2.1
  have hh : (q.rad:ℝ) ≤ (q.sqrtHi:ℝ)*(q.sqrtHi:ℝ) := by exact_mod_cast H.2.2.2
  have hs := Real.sq_sqrt (show (0:ℝ) ≤ q.rad by positivity)
  have hs0 := Real.sqrt_nonneg (q.rad:ℝ)
  constructor
  · by_contra! he
    have H' := mul_pos (sub_pos.mpr he) (show 0 < (q.sqrtLo:ℝ) + Real.sqrt q.rad by linarith)
    nlinarith
  · by_contra! he
    have H' := mul_pos (sub_pos.mpr he) (show 0 < Real.sqrt q.rad + (q.sqrtHi:ℝ) by linarith)
    nlinarith

def Quad.enclCheck (q : Quad) (b : Box) : Bool :=
  q.sqrtCheck &&
  if 0 ≤ q.b then decide (b.1 ≤ q.a+q.b*q.sqrtLo ∧ q.a+q.b*q.sqrtHi ≤ b.2)
  else decide (b.1 ≤ q.a+q.b*q.sqrtHi ∧ q.a+q.b*q.sqrtLo ≤ b.2)

theorem Quad.encl_sound (q : Quad) (b : Box) (h : q.enclCheck b = true) :
    (b.1:ℝ) ≤ q.val ∧ q.val ≤ (b.2:ℝ) := by
  have H := Bool.and_eq_true_iff.mp h
  obtain ⟨hl,hh⟩ := q.sqrtBounds H.1
  unfold Quad.val
  by_cases hb : 0 ≤ q.b
  · rw [if_pos hb] at H
    have hbox := of_decide_eq_true H.2
    have hb' : (0:ℝ) ≤ q.b := by exact_mod_cast hb
    have h1 : (b.1:ℝ) ≤ (q.a:ℝ)+(q.b:ℝ)*(q.sqrtLo:ℝ) := by exact_mod_cast hbox.1
    have h2 : (q.a:ℝ)+(q.b:ℝ)*(q.sqrtHi:ℝ) ≤ (b.2:ℝ) := by exact_mod_cast hbox.2
    constructor
    · linarith [mul_le_mul_of_nonneg_left hl hb']
    · linarith [mul_le_mul_of_nonneg_left hh hb']
  · have hb' : (q.b:ℝ) ≤ 0 := by exact_mod_cast le_of_not_ge hb
    rw [if_neg hb] at H
    have hbox := of_decide_eq_true H.2
    have h1 : (b.1:ℝ) ≤ (q.a:ℝ)+(q.b:ℝ)*(q.sqrtHi:ℝ) := by exact_mod_cast hbox.1
    have h2 : (q.a:ℝ)+(q.b:ℝ)*(q.sqrtLo:ℝ) ≤ (b.2:ℝ) := by exact_mod_cast hbox.2
    constructor
    · linarith [mul_le_mul_of_nonpos_left hh hb']
    · linarith [mul_le_mul_of_nonpos_left hl hb']

/-- Verify the rational coefficients of q*(d+r)=1 in a quadratic field. -/
def Quad.stepCheck (q : Quad) (d : Nat) (r : Quad) : Bool :=
  decide (q.rad = r.rad ∧
    q.a*((d:Rat)+r.a)+(q.rad:Rat)*q.b*r.b = 1 ∧
    q.b*((d:Rat)+r.a)+q.a*r.b = 0)

theorem Quad.step_sound (q : Quad) (d : Nat) (r : Quad)
    (h : q.stepCheck d r = true) : q.val = 1/((d:ℝ)+r.val) := by
  have H := of_decide_eq_true h
  have hrad := H.1
  have h1 : (q.a:ℝ)*((d:ℝ)+r.a)+(q.rad:ℝ)*q.b*r.b = 1 := by exact_mod_cast H.2.1
  have h0 : (q.b:ℝ)*((d:ℝ)+r.a)+(q.a:ℝ)*r.b = 0 := by exact_mod_cast H.2.2
  have hsq := Real.sq_sqrt (show (0:ℝ) ≤ q.rad by positivity)
  have hm : q.val*((d:ℝ)+r.val) = 1 := by
    unfold Quad.val
    rw [← hrad]
    calc
      _ = ((q.a:ℝ)*((d:ℝ)+r.a)+(Real.sqrt q.rad)^2*q.b*r.b) +
        ((q.b:ℝ)*((d:ℝ)+r.a)+(q.a:ℝ)*r.b)*Real.sqrt q.rad := by ring
      _ = 1 := by rw [hsq,h1,h0,zero_mul,add_zero]
  apply (eq_div_iff ?_).2 hm
  intro hz
  rw [hz,mul_zero] at hm
  norm_num at hm

structure State where
  next : List (Option Nat)
  shape : Box
  loBox : Box
  hiBox : Box
  lo : Quad
  hi : Quad
  loChoice : Nat
  hiChoice : Nat
  restrictTo : Option Nat
  deriving Inhabited

abbrev Chart := Array State

def edge (c : Chart) (i d : Nat) : Option Nat :=
  if i < c.size ∧ 1 ≤ d ∧ d ≤ 3 then (c[i]!.next[d-1]?).getD none else none

def choicesCheck (c : Chart) (i : Nat) : Bool :=
  let s := c[i]!
  decide (1 ≤ s.hiChoice ∧ s.hiChoice ≤ s.loChoice ∧ s.loChoice ≤ 3) &&
  (match edge c i s.loChoice, edge c i s.hiChoice with
    | some j, some k =>
      decide (j < c.size ∧ k < c.size) &&
      s.lo.stepCheck s.loChoice c[j]!.hi &&
      s.hi.stepCheck s.hiChoice c[k]!.lo
    | _, _ => false) &&
  ([1,2,3] : List Nat).all (fun d =>
    match edge c i d with
    | none => true
    | some j => decide (j < c.size ∧ s.hiChoice ≤ d ∧ d ≤ s.loChoice))

def boxesCheck (s : State) : Bool :=
  decide (0 ≤ s.loBox.1 ∧ s.loBox.2 < s.hiBox.1 ∧ s.hiBox.2 ≤ 1) &&
  s.lo.enclCheck s.loBox && s.hi.enclCheck s.hiBox

def check (c : Chart) : Bool :=
  (List.range c.size).all (fun i => boxesCheck c[i]! && choicesCheck c i)

theorem local_checked {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size) :
    boxesCheck c[i]! = true ∧ choicesCheck c i = true :=
  Bool.and_eq_true_iff.mp (List.all_eq_true.mp hc i (List.mem_range.mpr hi))

theorem endpoint_order {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size) :
    0 ≤ c[i]!.lo.val ∧ c[i]!.lo.val < c[i]!.hi.val ∧ c[i]!.hi.val ≤ 1 := by
  have H := (local_checked hc hi).1
  have H1 := Bool.and_eq_true_iff.mp H
  have H2 := Bool.and_eq_true_iff.mp H1.1
  have ho := of_decide_eq_true H2.1
  have hl := Quad.encl_sound _ _ H2.2
  have hh := Quad.encl_sound _ _ H1.2
  have h0 : (0:ℝ) ≤ c[i]!.loBox.1 := by exact_mod_cast ho.1
  have hg : (c[i]!.loBox.2:ℝ) < c[i]!.hiBox.1 := by exact_mod_cast ho.2.1
  have h1 : (c[i]!.hiBox.2:ℝ) ≤ 1 := by exact_mod_cast ho.2.2
  exact ⟨h0.trans hl.1, hl.2.trans_lt (hg.trans_le hh.1), hh.2.trans h1⟩

theorem edge_bounds {c : Chart} (hc : check c = true) {i d j : Nat} (hi : i < c.size)
    (he : edge c i d = some j) :
    j < c.size ∧ c[i]!.hiChoice ≤ d ∧ d ≤ c[i]!.loChoice := by
  have hd : d ∈ ([1,2,3] : List Nat) := by
    unfold edge at he
    split at he
    · rename_i h; simp; omega
    · contradiction
  have H := Bool.and_eq_true_iff.mp (local_checked hc hi).2
  have H' := List.all_eq_true.mp H.2 d hd
  rw [he] at H'
  exact of_decide_eq_true H'

theorem choice_sound {c : Chart} (hc : check c = true) {i : Nat} (hi : i < c.size) :
    ∃ j k : Nat, edge c i c[i]!.loChoice = some j ∧ edge c i c[i]!.hiChoice = some k ∧
      j < c.size ∧ k < c.size ∧ 0 < c[i]!.loChoice ∧ 0 < c[i]!.hiChoice ∧
      c[i]!.lo.val = 1/((c[i]!.loChoice:ℝ)+c[j]!.hi.val) ∧
      c[i]!.hi.val = 1/((c[i]!.hiChoice:ℝ)+c[k]!.lo.val) := by
  have H := Bool.and_eq_true_iff.mp (local_checked hc hi).2
  have H' := Bool.and_eq_true_iff.mp H.1
  have hd := of_decide_eq_true H'.1
  cases hl : edge c i c[i]!.loChoice with
  | none => simp [hl] at H'
  | some j =>
    cases hu : edge c i c[i]!.hiChoice with
    | none => simp [hl,hu] at H'
    | some k =>
      simp only [hl,hu] at H'
      have hh := Bool.and_eq_true_iff.mp H'.2
      have hh' := Bool.and_eq_true_iff.mp hh.1
      have hsize := of_decide_eq_true hh'.1
      exact ⟨j,k,rfl,rfl,hsize.1,hsize.2,by omega,by omega,
        Quad.step_sound _ _ _ hh'.2, Quad.step_sound _ _ _ hh.2⟩

theorem edge_maps_hull {c : Chart} (hc : check c = true) {i j : Nat} {d : PartialQuotient}
    (hi : i < c.size) (he : edge c i d.val = some j) {x : ℝ}
    (hx : c[j]!.lo.val ≤ x ∧ x ≤ c[j]!.hi.val) :
    c[i]!.lo.val ≤ 1/((d.val:ℝ)+x) ∧ 1/((d.val:ℝ)+x) ≤ c[i]!.hi.val := by
  obtain ⟨hj,hmin,hmax⟩ := edge_bounds hc hi he
  obtain ⟨a,b,ha,hb,hac,hbc,hda,hdb,hl,hu⟩ := choice_sound hc hi
  obtain ⟨hj0,_,hj1⟩ := endpoint_order hc hj
  obtain ⟨ha0,_,ha1⟩ := endpoint_order hc hac
  obtain ⟨hb0,_,hb1⟩ := endpoint_order hc hbc
  have hd : (0:ℝ) < d.val := by exact_mod_cast d.property
  have hx0 := hj0.trans hx.1
  have hx1 := hx.2.trans hj1
  rw [hl,hu]
  constructor
  · apply one_div_le_one_div_of_le (by positivity)
    by_cases h : d.val = c[i]!.loChoice
    · have hj' : j = a := by rw [h,ha] at he; simpa using he.symm
      rw [hj'] at hx
      rw [h]
      linarith [hx.2]
    · have hd' : (d.val:ℝ)+1 ≤ (c[i]!.loChoice:ℝ) := by exact_mod_cast (show d.val+1 ≤ c[i]!.loChoice by omega)
      linarith [ha0.trans (endpoint_order hc hac).2.1.le]
  · apply one_div_le_one_div_of_le (by positivity)
    by_cases h : d.val = c[i]!.hiChoice
    · have hj' : j = b := by rw [h,hb] at he; simpa using he.symm
      rw [hj'] at hx
      rw [h]
      linarith [hx.1]
    · have hd' : (c[i]!.hiChoice:ℝ)+1 ≤ (d.val:ℝ) := by exact_mod_cast (show c[i]!.hiChoice+1 ≤ d.val by omega)
      linarith [(endpoint_order hc hbc).2.1.le]

theorem finite_path_hull {c : Chart} (hc : check c = true) (n : Nat)
    (u : Nat → PartialQuotient) (s : Nat → Nat)
    (hs : ∀ k, s k < c.size) (he : ∀ k, edge c (s k) (u k).val = some (s (k+1))) :
    let x := tailMap ((List.range n).map u) c[s n]!.lo.val
    c[s 0]!.lo.val ≤ x ∧ x ≤ c[s 0]!.hi.val := by
  induction n generalizing u s with
  | zero => exact ⟨le_rfl,(endpoint_order hc (hs 0)).2.1.le⟩
  | succ n ih =>
    have ht := ih (fun k => u (k+1)) (fun k => s (k+1)) (fun k => hs (k+1)) (fun k => he (k+1))
    simp only [List.range_succ_eq_map,List.map_cons,List.map_map,Function.comp_def,Nat.succ_eq_add_one,
      tailMap_cons]
    exact edge_maps_hull hc (hs 0) (he 0) ht

theorem infinite_path_hull {c : Chart} (hc : check c = true) (u : Nat → PartialQuotient)
    (s : Nat → Nat) (hs : ∀ k, s k < c.size)
    (he : ∀ k, edge c (s k) (u k).val = some (s (k+1))) :
    c[s 0]!.lo.val ≤ value 0 u ∧ value 0 u ≤ c[s 0]!.hi.val := by
  have H (k : Nat) :=
    abs_value_zero_sub_tailMap_prefix_le u (2*k)
      (t := c[s (2*k)]!.lo.val) ⟨(endpoint_order hc (hs (2*k))).1,
        (endpoint_order hc (hs (2*k))).2.1.le.trans (endpoint_order hc (hs (2*k))).2.2⟩
  have hz : Tendsto (fun k : Nat => (1:ℝ)/4^k) atTop (𝓝 0) := by
    simpa [one_div, inv_pow] using
      tendsto_pow_atTop_nhds_zero_of_lt_one (show (0:ℝ) ≤ 1/4 by norm_num) (show (1:ℝ)/4 < 1 by norm_num)
  have hl (k : Nat) : c[s 0]!.lo.val - value 0 u ≤ 1/4^k := by
    have hh := H k
    rw [show 2*k/2=k by omega] at hh
    have hg := finite_path_hull hc (2*k) u s hs he
    have hab := (abs_le.mp hh).1
    linarith [hg.1]
  have hu (k : Nat) : value 0 u - c[s 0]!.hi.val ≤ 1/4^k := by
    have hh := H k
    rw [show 2*k/2=k by omega] at hh
    have hg := finite_path_hull hc (2*k) u s hs he
    have hab := (abs_le.mp hh).2
    linarith [hg.2]
  constructor
  · have hh := ge_of_tendsto hz (Eventually.of_forall hl)
    linarith
  · have hh := ge_of_tendsto hz (Eventually.of_forall hu)
    linarith

#print axioms Quad.sqrtBounds
#print axioms Quad.encl_sound
#print axioms Quad.step_sound
#print axioms infinite_path_hull
end Berstein.ExactTailChart
