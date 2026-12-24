import HazelCanonicalLanding

namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry
open HallRay.ContinuedFraction
open Filter
open scoped Topology

def goodDigits (w : List Nat) : Prop := ∀ d ∈ w, 1 ≤ d ∧ d ≤ 3

theorem wordImage_in_unit {w : List Nat} (hw : goodDigits w) {x : ℝ} (hx : x ∈ Set.Icc (0:ℝ) 1) :
    wordImage w x ∈ Set.Icc (0:ℝ) 1 := by
  induction w with
  | nil => exact hx
  | cons d ds ih =>
    have h := ih (fun n hn => hw n (List.mem_cons_of_mem _ hn))
    have hd : (1:ℝ) ≤ d := by exact_mod_cast (hw d (by simp)).1
    simp only [wordImage]
    have hp : 0 < (d:ℝ)+wordImage ds x := by linarith [h.1]
    exact ⟨div_nonneg (by norm_num) hp.le,(div_le_iff₀ hp).2 (by linarith [h.1])⟩

theorem one_step_width_lower {d : Nat} (hd : 1 ≤ d ∧ d ≤ 3)
    {x y : ℝ} (hx : x ∈ Set.Icc (0:ℝ) 1) (hy : y ∈ Set.Icc (0:ℝ) 1) :
    |x-y|/16 ≤ |1/((d:ℝ)+x)-1/((d:ℝ)+y)| := by
  have hd1 : (1:ℝ) ≤ d := by exact_mod_cast hd.1
  have hd3 : (d:ℝ) ≤ 3 := by exact_mod_cast hd.2
  have p : 0 < (d:ℝ)+x := by linarith [hx.1]
  have q : 0 < (d:ℝ)+y := by linarith [hy.1]
  have he : 1/((d:ℝ)+x)-1/((d:ℝ)+y) = (y-x)/(((d:ℝ)+x)*((d:ℝ)+y)) := by
    field_simp [p.ne',q.ne']
    ring
  rw [he,abs_div,abs_of_pos (mul_pos p q),abs_sub_comm y x]
  apply div_le_div_of_nonneg_left (abs_nonneg _) (mul_pos p q)
  exact (mul_le_mul (show (d:ℝ)+x ≤ 4 by linarith [hx.2])
    (show (d:ℝ)+y ≤ 4 by linarith [hy.2]) q.le (by norm_num : (0:ℝ)≤4)).trans_eq (by norm_num)

theorem word_width_lower {w : List Nat} (hw : goodDigits w)
    {x y : ℝ} (hx : x ∈ Set.Icc (0:ℝ) 1) (hy : y ∈ Set.Icc (0:ℝ) 1) :
    |x-y|/(16:ℝ)^w.length ≤ |wordImage w x-wordImage w y| := by
  induction w with
  | nil => simp [wordImage]
  | cons d ds ih =>
    have hw' : goodDigits ds := fun n hn => hw n (List.mem_cons_of_mem _ hn)
    have H := one_step_width_lower (hw d (by simp)) (wordImage_in_unit hw' hx) (wordImage_in_unit hw' hy)
    change |x-y|/(16:ℝ)^(ds.length+1) ≤ _
    rw [pow_succ, ← div_div]
    exact (div_le_div_of_nonneg_right (ih hw') (by norm_num)).trans H

def positiveWord (w : List Nat) (hw : goodDigits w) : Word :=
  w.attach.map (fun d => ⟨d.val, (hw d.val d.property).1⟩)

theorem word_eq_tailMap (w : List Nat) (hw : goodDigits w) (x : ℝ) :
    wordImage w x = tailMap (positiveWord w hw) x := by
  induction w with
  | nil => rfl
  | cons d ds ih =>
    simp only [positiveWord, List.attach_cons,List.map_cons,List.map_map,Function.comp_def,
      wordImage,tailMap_cons]
    rw [ih (fun a ha => hw a (List.mem_cons_of_mem _ ha))]
    rfl

theorem word_width_upper {w : List Nat} (hw : goodDigits w)
    {x y : ℝ} (hx : x ∈ Set.Icc (0:ℝ) 1) (hy : y ∈ Set.Icc (0:ℝ) 1) :
    |wordImage w x-wordImage w y| ≤ 1/(4:ℝ)^(w.length/2) := by
  rw [word_eq_tailMap w hw,word_eq_tailMap w hw]
  have H := abs_tailMap_le_cylinder (positiveWord w hw) hx hy
  simpa [positiveWord] using H

theorem uniform_gaps_checked : (List.range 42).all (fun i =>
    decide ((1/100:Rat) ≤ sides[i]!.hiBox.1-sides[i]!.loBox.2)) = true := by decide +kernel

theorem uniform_state_gap : ∀ i, i < 42 → (1/100:ℝ) ≤ exactHi i-exactLo i := by
  intro i hi
  have hb := exact_data_enclosed hi
  have h := of_decide_eq_true (List.all_eq_true.mp uniform_gaps_checked i (List.mem_range.mpr hi))
  have h' := (Rat.cast_le (K := ℝ)).2 h
  simp only [Rat.cast_div,Rat.cast_ofNat,Rat.cast_sub,Rat.cast_one] at h'
  exact h'.trans (sub_le_sub hb.2.1 hb.1.2)

noncomputable def widthOf (w : List Nat) (i : Nat) : ℝ :=
  |wordImage w (exactHi i)-wordImage w (exactLo i)|

theorem widthOf_bounds {w : List Nat} {i : Nat} (hw : goodDigits w) (hi : i < 42) :
    (1/100:ℝ)/16^w.length ≤ widthOf w i ∧ widthOf w i ≤ 1/4^(w.length/2) := by
  have h := endpoint_order hi
  have hlo : exactLo i ∈ Set.Icc (0:ℝ) 1 := ⟨h.1,h.2.1.trans h.2.2⟩
  have hhi : exactHi i ∈ Set.Icc (0:ℝ) 1 := ⟨h.1.trans h.2.1,h.2.2⟩
  have H := word_width_lower hw hhi hlo
  rw [abs_of_nonneg (sub_nonneg.mpr h.2.1)] at H
  exact ⟨(div_le_div_of_nonneg_right (uniform_state_gap i hi) (by positivity)).trans H,
    word_width_upper hw hhi hlo⟩

/-- On a balanced two-arm construction whose total length tends to infinity,
neither side can stop growing. This reuses the original
common-prefix estimate and an elementary lower width bound. -/
theorem balanced_lengths (l r : Nat → List Nat) (i j : Nat → Nat)
    (hl : ∀ n, goodDigits (l n)) (hr : ∀ n, goodDigits (r n))
    (hi : ∀ n, i n < 42) (hj : ∀ n, j n < 42)
    (hg : Tendsto (fun n => (l n).length+(r n).length) atTop atTop)
    {K : ℝ} (hK : 1 ≤ K)
    (hL : ∀ n, widthOf (l n) (i n) ≤ K*widthOf (r n) (j n))
    (hR : ∀ n, widthOf (r n) (j n) ≤ K*widthOf (l n) (i n)) :
    Tendsto (fun n => (l n).length) atTop atTop ∧ Tendsto (fun n => (r n).length) atTop atTop := by
  have hkp : 0 < K := by linarith
  have hz : Tendsto (fun n : Nat => K*((1/4:ℝ)^n)) atTop (𝓝 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (show 0 ≤ (1/4:ℝ) by norm_num)
      (show (1/4:ℝ)<1 by norm_num)).const_mul K
  have aux (J : Nat) :
      ∃ N : Nat, ∀ n ≥ N, J ≤ (l n).length ∧ J ≤ (r n).length := by
    let δ := (1/100:ℝ)/(16:ℝ)^J
    have hδ : 0 < δ := by unfold δ; positivity
    obtain ⟨A,hA⟩ := eventually_atTop.1 (hz.eventually_lt_const hδ)
    obtain ⟨N,hN⟩ := eventually_atTop.1 (tendsto_atTop.1 hg (4*A))
    refine ⟨N,?_⟩
    intro n hn
    have hlen : 2*A ≤ (l n).length ∨ 2*A ≤ (r n).length := by
      have h := hN n hn
      omega
    have bl := widthOf_bounds (hl n) (hi n)
    have br := widthOf_bounds (hr n) (hj n)
    have smallL : widthOf (l n) (i n) < δ := by
      rcases hlen with h | h
      · have e : A ≤ (l n).length/2 := by omega
        have hbound : 1/(4:ℝ)^((l n).length/2) ≤ (1/4:ℝ)^A := by
          simp only [one_div,← inv_pow]
          exact pow_le_pow_of_le_one (show (0:ℝ)≤(4:ℝ)⁻¹ by norm_num) (show (4:ℝ)⁻¹≤1 by norm_num) e
        exact (bl.2.trans (hbound.trans (by nlinarith [pow_nonneg (show 0≤(1/4:ℝ) by norm_num) A]))).trans_lt (hA A le_rfl)
      · have e : A ≤ (r n).length/2 := by omega
        have hbound : 1/(4:ℝ)^((r n).length/2) ≤ (1/4:ℝ)^A := by
          simp only [one_div,← inv_pow]
          exact pow_le_pow_of_le_one (show (0:ℝ)≤(4:ℝ)⁻¹ by norm_num) (show (4:ℝ)⁻¹≤1 by norm_num) e
        exact ((hL n).trans (mul_le_mul_of_nonneg_left (br.2.trans hbound) hkp.le)).trans_lt (hA A le_rfl)
    have smallR : widthOf (r n) (j n) < δ := by
      rcases hlen with h | h
      · have e : A ≤ (l n).length/2 := by omega
        have hbound : 1/(4:ℝ)^((l n).length/2) ≤ (1/4:ℝ)^A := by
          simp only [one_div,← inv_pow]
          exact pow_le_pow_of_le_one (show (0:ℝ)≤(4:ℝ)⁻¹ by norm_num) (show (4:ℝ)⁻¹≤1 by norm_num) e
        exact ((hR n).trans (mul_le_mul_of_nonneg_left (bl.2.trans hbound) hkp.le)).trans_lt (hA A le_rfl)
      · have e : A ≤ (r n).length/2 := by omega
        have hbound : 1/(4:ℝ)^((r n).length/2) ≤ (1/4:ℝ)^A := by
          simp only [one_div,← inv_pow]
          exact pow_le_pow_of_le_one (show (0:ℝ)≤(4:ℝ)⁻¹ by norm_num) (show (4:ℝ)⁻¹≤1 by norm_num) e
        exact (br.2.trans (hbound.trans (by nlinarith [pow_nonneg (show 0≤(1/4:ℝ) by norm_num) A]))).trans_lt (hA A le_rfl)
    constructor
    · by_contra! h
      have H : δ ≤ (1/100:ℝ)/16^(l n).length := by
        apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
        exact pow_le_pow_right₀ (by norm_num) h.le
      exact (not_le_of_gt smallL) (H.trans bl.1)
    · by_contra! h
      have H : δ ≤ (1/100:ℝ)/16^(r n).length := by
        apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
        exact pow_le_pow_right₀ (by norm_num) h.le
      exact (not_le_of_gt smallR) (H.trans br.1)
  constructor
  · apply tendsto_atTop.2
    intro J
    obtain ⟨N,hN⟩ := aux J
    exact eventually_atTop.2 ⟨N,fun n hn => (hN n hn).1⟩
  · apply tendsto_atTop.2
    intro J
    obtain ⟨N,hN⟩ := aux J
    exact eventually_atTop.2 ⟨N,fun n hn => (hN n hn).2⟩

#print axioms widthOf_bounds
#print axioms balanced_lengths
end Berstein.AdaptiveHazelTraceCheck
