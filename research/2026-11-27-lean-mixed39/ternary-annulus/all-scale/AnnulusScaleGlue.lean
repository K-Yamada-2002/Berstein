import AnnulusActualRows
import TernaryAnnulusFinite

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.PeriodicLabels
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.AnnulusAddresses Berstein.TernaryMarkovReceipt Berstein.GuardedFamily
set_option maxHeartbeats 0
set_option maxRecDepth 6000

theorem coef_scale : cfCoef 0 = rho := by
  unfold cfCoef coefficient
  rw [expr_eq_generated 0 (by decide)]
  norm_num [generatedFormula,evExpr,coefficientInput,ScaleExpr.value,rho,ev,pow_two,div_eq_mul_inv]

theorem atLevel_false (r k : Nat) (t : ℝ) :
    (atLevel r k false).value cfCoef t = normalized r k t := rfl

theorem atLevel_true (r k : Nat) (t : ℝ) :
    (atLevel r k true).value cfCoef t = rho * normalized r k (rho*t) := by
  change cfCoef 0 * normalized r k (cfCoef 0*t) = _
  rw [coef_scale]

theorem normalized_comparison {t : ℝ} (ht : t ∈ Set.Icc 0 1)
    (a k b l : Nat) (h : comp a k b l false false ∈ checks) :
    normalized b l t < normalized a k t := by
  have q := seed_overlap (boundedScale ht) h
  exact sub_pos.mp q

theorem point_comparison (n a k b l : Nat) (h : comp a k b l false false ∈ checks) :
    pointAt b l n ≤ pointAt a k n :=
  add_le_add_right (mul_le_mul_of_nonneg_left
    (normalized_comparison (scale_mem n) _ _ _ _ h).le (pow_pos rho_pos n).le) _

theorem point_touch {I : Input} {D : Atlas} {A : ByteArray}
    (G : Good I D Guard.profile)
    (hdim : I.states = 30) (hlab : atlasLabelsOK I D = true)
    (harms : seedArmsCheck I D = true) (had : allAddresses I A = true)
    (a b k n : Nat) (ha : a < 19) (hb : b < 19)
    (hl : (addressAt a).left = (addressAt b).left)
    (hr : (addressAt a).right = (addressAt b).right)
    (hu : seedArmAt (4*a) = seedArmAt (4*b))
    (hv : seedArmAt (4*a+2) = seedArmAt (4*b+2)) :
    pointAt a k n = pointAt b k n := by
  obtain ⟨s,sl,sr,_,spt⟩ := actual_row_at_scale G hdim hlab harms had a n ha
  obtain ⟨v,vl,vr,_,vpt⟩ := actual_row_at_scale G hdim hlab harms had b n hb
  rw [←spt k, ←vpt k, hl,hr, sl,sr,vl,vr,
    word_same_on_arm _ _ n hu, word_same_on_arm _ _ n hv]

theorem range_chain {S : Set ℝ} {lo hi : Nat → ℝ} (first len : Nat)
    (h : ∀ r, first ≤ r → r ≤ first+len → Set.Icc (lo r) (hi r) ⊆ S)
    (edge : ∀ r, first ≤ r → r < first+len → lo (r+1) ≤ hi r) :
    Set.Icc (lo first) (hi (first+len)) ⊆ S := by
  induction len with
  | zero => exact h first le_rfl (by omega)
  | succ m ih =>
    intro x hx
    by_cases q : x ≤ hi (first+m)
    · refine ih (fun r h1 h2 => h r h1 (by omega)) (fun r h1 h2 => edge r h1 (by omega)) ⟨hx.1,q⟩
    · apply h (first+(m+1)) (by omega) le_rfl
      exact ⟨(edge (first+m) (by omega) (by omega)).trans (lt_of_not_ge q).le,hx.2⟩

theorem disp_continuousAt (i : Nat) : ContinuousAt (disp i) 0 := by
  unfold disp
  apply continuousAt_const.div
  · fun_prop
  · norm_num

theorem normalized_continuousAt (r k : Nat) : ContinuousAt (normalized r k) 0 := by
  have eq : normalized r k = fun t =>
      Berstein.DirectChart.mix (((k : ℚ)/32 : ℚ) : ℝ) (disp (4*r) t) (disp (4*r+1) t) +
      Berstein.DirectChart.mix (((k : ℚ)/32 : ℚ) : ℝ) (disp (4*r+2) t) (disp (4*r+3) t) :=
    funext (normalized_eq r k)
  rw [eq]
  unfold Berstein.DirectChart.mix
  have h (i : Nat) := disp_continuousAt i
  fun_prop

theorem left_link (t : ℝ) (ht : t ∈ Set.Icc 0 1) :
    rho * normalized 0 26 (rho*t) ≤ normalized 10 29 t := by
  have q := seed_overlap (boundedScale ht)
    (show comp 10 29 0 26 false true ∈ checks by decide +kernel)
  change 0 < (atLevel 10 29 false).value cfCoef t - (atLevel 0 26 true).value cfCoef t at q
  rw [atLevel_false,atLevel_true] at q
  exact (sub_pos.mp q).le

theorem right_link (t : ℝ) (ht : t ∈ Set.Icc 0 1) :
    normalized 11 3 t ≤ rho * normalized 18 6 (rho*t) := by
  have q := seed_overlap (boundedScale ht)
    (show comp 18 6 11 3 true false ∈ checks by decide +kernel)
  change 0 < (atLevel 18 6 true).value cfCoef t - (atLevel 11 3 false).value cfCoef t at q
  rw [atLevel_false,atLevel_true] at q
  exact (sub_pos.mp q).le

theorem height_eq : height = (9812-53*Real.sqrt 13)/2133 := by
  have h := fixed_height_realized
  rw [leftLimit,rightLimit,val_prepend,val_prepend,allThree_val] at h
  unfold height
  linarith

theorem height_mem : height ∈ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  rw [height_eq]
  exact Guard.fixed_height_mem

theorem actual_seed_sounds {I : Input} {D : Atlas} {A : ByteArray}
    (G : Good I D Guard.profile)
    (hdim : I.states = 30) (hlab : atlasLabelsOK I D = true)
    (harms : seedArmsCheck I D = true) (had : allAddresses I A = true)
    (cells : Nat → List Cell)
    (hc : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hp : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (r n : Nat) (hr : r < 19) :
    Set.Icc (pointAt r ((addressAt r).j-1) n) (pointAt r ((addressAt r).j+1) n) ∩
      Set.Ici (451/100 : ℝ) ⊆ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  obtain ⟨s,sl,sr,st,_⟩ := actual_row_at_scale G hdim hlab harms had r n hr
  have left : Guard.profile.leftRoot <+: s.left.map Subtype.val := by
    have e := (seed_data r 0 hr (by decide)).2
    rw [sl,wordAt,seedWord]
    simp [Nat.add_zero] at e
    rw [e]
    simp [List.map_append,←List.append_assoc, Guard.profile,show one.val=1 by decide,show two.val=2 by decide]
  have right : Guard.profile.rightRoot <+: s.right.map Subtype.val := by
    have e := (seed_data r 2 hr (by decide)).2
    rw [sr,wordAt,seedWord,e]
    simp [List.map_append,←List.append_assoc, Guard.profile,show one.val=1 by decide,show three.val=3 by decide]
  have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
    (of_decide_eq_true (G.bands j hj)).2.1
  intro x hx
  have HS := realize_of_rows Guard.ready (G.transports Guard.ready.ne)
    hp cells (fun g hg => .inl (hc g hg)) order s (st ▸ hx.1) left right
  obtain ⟨a,hd,hf,hw,ul,vr,hh⟩ := HS
  apply rooted_both Guard.ready a hd hf hw ul vr _ hh
  simpa [Guard.profile] using hx.2

#print axioms actual_seed_sounds
end Berstein.TernaryAnnulus.Bands
