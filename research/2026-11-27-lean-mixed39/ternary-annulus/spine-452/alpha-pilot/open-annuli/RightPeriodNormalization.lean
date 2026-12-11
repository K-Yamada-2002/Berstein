import RightPeriod

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction

noncomputable def comp (U V : Mobius) : Mobius :=
  ⟨U.a*V.a+U.b*V.c,U.a*V.b+U.b*V.d,U.c*V.a+U.d*V.c,U.c*V.b+U.d*V.d⟩

noncomputable def oneM : Mobius := ⟨1,0,0,1⟩
noncomputable def powers (M : Mobius) : Nat → Mobius
  | 0 => oneM
  | n+1 => comp M (powers M n)

noncomputable def top (M : Mobius) (x y : ℝ) : ℝ := M.a*x+M.b*y
noncomputable def bottom (M : Mobius) (x y : ℝ) : ℝ := M.c*x+M.d*y

theorem comp_top (U V : Mobius) (x y : ℝ) :
    top (comp U V) x y = top U (top V x y) (bottom V x y) := by
  simp only [top,comp,bottom]
  ring
theorem comp_bottom (U V : Mobius) (x y : ℝ) :
    bottom (comp U V) x y = bottom U (top V x y) (bottom V x y) := by
  simp only [top,comp,bottom]
  ring

theorem comp_assoc (A B C : Mobius) : comp (comp A B) C = comp A (comp B C) := by
  unfold comp
  congr 1 <;> ring

theorem comp_one (A : Mobius) : comp A oneM = A := by
  cases A
  simp [comp,oneM]

theorem one_comp (A : Mobius) : comp oneM A = A := by
  cases A
  simp [comp,oneM]

noncomputable def cfM (w : Word) : Mobius :=
  let t := mobiusCoeffs w
  ⟨t.B,t.A,t.D,t.C⟩

theorem cfM_empty : cfM [] = oneM := by norm_num [cfM,mobiusCoeffs,oneM]

theorem cfM_cons (a : PartialQuotient) (w : Word) :
    cfM (a::w) = comp (cfM [a]) (cfM w) := by
  norm_num [cfM,mobiusCoeffs,comp,add_comm]

theorem cfM_append (u v : Word) : cfM (u++v) = comp (cfM u) (cfM v) := by
  induction u with
  | nil => simp only [List.nil_append,cfM_empty,one_comp]
  | cons d w ih =>
      rw [List.cons_append,cfM_cons d (w++v),ih,cfM_cons d w,comp_assoc]

def repeatWord (w : Word) : Nat → Word
  | 0 => []
  | n+1 => w++repeatWord w n

theorem cfM_repeat (w : Word) (n : Nat) : cfM (repeatWord w n) = powers (cfM w) n := by
  induction n with
  | zero => simp only [repeatWord,cfM_empty,powers]
  | succ n ih => rw [repeatWord,cfM_append,ih,powers]

theorem cfM_period : cfM period = mP := by
  norm_num [cfM,period_coeff,mP]

theorem bottom_cf_pos (w : Word) (x : ℝ) (hx : 0 ≤ x) : 0 < bottom (cfM w) x 1 := by
  have hC := mobius_C_pos w
  have hC' : (0 : ℝ) < (mobiusCoeffs w).C := by exact_mod_cast hC
  have hD' : (0 : ℝ) ≤ (mobiusCoeffs w).D := by positivity
  simp only [cfM,bottom,mul_one]
  linarith [mul_nonneg hD' hx]

noncomputable def coeffP (p q x y : ℝ) : ℝ := (x-q*y)/(p-q)
noncomputable def coeffQ (p q x y : ℝ) : ℝ := (p*y-x)/(p-q)

theorem weighted (p q x y : ℝ) (h : p ≠ q) :
    coeffP p q x y*p+coeffQ p q x y*q = x ∧
      coeffP p q x y+coeffQ p q x y = y := by
  simp only [coeffP,coeffQ]
  constructor <;> field_simp [sub_ne_zero.mpr h] <;> ring

theorem eigen_split (M : Mobius) (p q x y : ℝ)
    (hp : M.Fixed p) (hq : M.Fixed q) (hne : p ≠ q) (n : Nat) :
    top (powers M n) x y =
      growth M p^n*coeffP p q x y*p + growth M q^n*coeffQ p q x y*q ∧
    bottom (powers M n) x y =
      growth M p^n*coeffP p q x y + growth M q^n*coeffQ p q x y := by
  induction n with
  | zero =>
    simpa only [powers,oneM,top,bottom,pow_zero,one_mul,zero_mul,add_zero,zero_add] using
      And.intro (weighted p q x y hne).1.symm (weighted p q x y hne).2.symm
  | succ n ih =>
    obtain ⟨ht,hb⟩ := ih
    rw [powers,comp_top,comp_bottom,ht,hb]
    unfold Mobius.Fixed at hp hq
    constructor
    · rw [pow_succ,pow_succ]
      simp only [top]
      calc
        _ = (M.a*p+M.b)*(growth M p^n*coeffP p q x y) +
              (M.a*q+M.b)*(growth M q^n*coeffQ p q x y) := by ring
        _ = _ := by rw [hp,hq]; unfold growth; ring
    · rw [pow_succ,pow_succ]
      simp only [bottom,growth]
      ring

theorem growth_other (M : Mobius) (p q : ℝ)
    (hp : M.Fixed p) (hq : M.Fixed q) (hne : p ≠ q) (det : M.a*M.d-M.b*M.c=1) :
    growth M q = (growth M p)⁻¹ := by
  have e := determinant_fixed M hp det
  have g := complementary M hq hp (Ne.symm hne)
  rw [g] at e
  have nz : growth M p ≠ 0 := by intro z; rw [z,mul_zero] at e; norm_num at e
  rw [← one_div]
  exact (eq_div_iff nz).mpr e

noncomputable def affineDen (H S : Mobius) (p q x z : ℝ) : ℝ :=
  growth H p*coeffP p q (top S x 1) (bottom S x 1) +
    z*growth H q*coeffQ p q (top S x 1) (bottom S x 1)

theorem normalized_bottom (M H S : Mobius) (p q x : ℝ)
    (hp : M.Fixed p) (hq : M.Fixed q) (hne : p ≠ q)
    (det : M.a*M.d-M.b*M.c=1) (n : Nat) :
    bottom (comp H (comp (powers M n) S)) x 1/(growth M p)^n =
      affineDen H S p q x ((scale M p)^n) := by
  have nz : growth M p ≠ 0 := by
    intro e
    have h := determinant_fixed M hp det
    rw [e,mul_zero] at h
    norm_num at h
  obtain ⟨ht,hb⟩ := eigen_split M p q (top S x 1) (bottom S x 1) hp hq hne n
  have scale_eq : (scale M p)^n = ((growth M p)^n)⁻¹ ^ 2 := by
    simp only [scale,one_div,inv_pow, ←pow_mul]
    rw [Nat.mul_comm 2 n]
  simp only [comp_bottom,comp_top,ht,hb,growth_other M p q hp hq hne det, affineDen,scale_eq,inv_pow]
  generalize hz : (growth M p)^n = z
  have z0 : z ≠ 0 := hz ▸ pow_ne_zero n nz
  simp only [bottom,growth]
  field_simp [z0]
  ring

noncomputable def affineNum (H S : Mobius) (p q x z : ℝ) : ℝ :=
  top H p 1*coeffP p q (top S x 1) (bottom S x 1) +
    z*top H q 1*coeffQ p q (top S x 1) (bottom S x 1)

theorem normalized_top (M H S : Mobius) (p q x : ℝ)
    (hp : M.Fixed p) (hq : M.Fixed q) (hne : p ≠ q)
    (det : M.a*M.d-M.b*M.c=1) (n : Nat) :
    top (comp H (comp (powers M n) S)) x 1/(growth M p)^n =
      affineNum H S p q x ((scale M p)^n) := by
  have nz : growth M p ≠ 0 := by
    intro e
    have h := determinant_fixed M hp det
    rw [e,mul_zero] at h
    norm_num at h
  obtain ⟨ht,hb⟩ := eigen_split M p q (top S x 1) (bottom S x 1) hp hq hne n
  have scale_eq : (scale M p)^n = ((growth M p)^n)⁻¹ ^ 2 := by
    simp only [scale,one_div,inv_pow, ←pow_mul]
    rw [Nat.mul_comm 2 n]
  simp only [comp_bottom,comp_top,ht,hb,growth_other M p q hp hq hne det, affineNum,scale_eq,inv_pow]
  generalize hz : (growth M p)^n = z
  have z0 : z ≠ 0 := hz ▸ pow_ne_zero n nz
  simp only [top,bottom]
  field_simp [z0]
  ring

theorem period_word_den (h s : Word) (n : Nat) (x : ℝ) :
    bottom (cfM (h ++ repeatWord period n ++ s)) x 1/(growth mP pP)^n =
      affineDen (cfM h) (cfM s) pP qP x ((scale mP pP)^n) := by
  rw [List.append_assoc,cfM_append,cfM_append,cfM_repeat,cfM_period]
  apply normalized_bottom mP (cfM h) (cfM s) pP qP x pP_fixed qP_fixed
  · have p := period_bounds
    exact ne_of_gt (p.2.trans_le p.1.1)
  · norm_num [mP]

theorem normalized_displacement (M H S : Mobius) (p q x : ℝ)
    (hp : M.Fixed p) (hq : M.Fixed q) (hne : p ≠ q)
    (det : M.a*M.d-M.b*M.c=1) (n : Nat)
    (hD : bottom H p 1 ≠ 0)
    (hE : affineDen H S p q x ((scale M p)^n) ≠ 0) :
    (comp H (comp (powers M n) S)).eval x - H.eval p =
      (scale M p)^n *
        ((top H q 1-H.eval p*bottom H q 1)*coeffQ p q (top S x 1) (bottom S x 1)) /
          affineDen H S p q x ((scale M p)^n) := by
  let A := comp H (comp (powers M n) S)
  let lam := growth M p
  have nz : lam ≠ 0 := by
    intro e
    have h := determinant_fixed M hp det
    change growth M p = 0 at e
    rw [e,mul_zero] at h
    norm_num at h
  have N : top A x 1/lam^n = affineNum H S p q x ((scale M p)^n) :=
    normalized_top M H S p q x hp hq hne det n
  have D : bottom A x 1/lam^n = affineDen H S p q x ((scale M p)^n) :=
    normalized_bottom M H S p q x hp hq hne det n
  have E : A.eval x = affineNum H S p q x ((scale M p)^n) /
      affineDen H S p q x ((scale M p)^n) := by
    rw [← N,← D, div_div_div_cancel_right₀ (pow_ne_zero n nz)]
    simp [Mobius.eval,top,bottom]
  have Hd : H.eval p = top H p 1 / bottom H p 1 := by simp [Mobius.eval,top,bottom]
  change A.eval x - H.eval p = _
  rw [E,Hd]
  unfold affineNum
  -- Keep the already checked denominator as a single symbol until cancellation.
  generalize hz : (scale M p)^n = z at hE ⊢
  field_simp [hD,hE]
  simp only [affineDen,bottom,growth,mul_one]
  ring

theorem period_word_displacement (h s : Word) (n : Nat) (x : ℝ)
    (hD : bottom (cfM h) pP 1 ≠ 0)
    (hE : affineDen (cfM h) (cfM s) pP qP x ((scale mP pP)^n) ≠ 0) :
    (cfM (h++repeatWord period n++s)).eval x - (cfM h).eval pP =
      (scale mP pP)^n * ((top (cfM h) qP 1-(cfM h).eval pP*bottom (cfM h) qP 1) *
        coeffQ pP qP (top (cfM s) x 1) (bottom (cfM s) x 1)) /
          affineDen (cfM h) (cfM s) pP qP x ((scale mP pP)^n) := by
  rw [List.append_assoc,cfM_append,cfM_append,cfM_repeat,cfM_period]
  apply normalized_displacement mP (cfM h) (cfM s) pP qP x pP_fixed qP_fixed _ _ n hD hE
  · exact ne_of_gt (period_bounds.2.trans_le period_bounds.1.1)
  · norm_num [mP]

theorem period_scale_bounds : 0 < scale mP pP ∧ scale mP pP < 1 := by
  have hp : 0 ≤ pP := period_bounds.1.1
  have growthlo : 1 < growth mP pP := by
    unfold growth mP
    linarith
  have square : 1 < (growth mP pP)^2 := by
    have h := mul_pos (sub_pos.mpr growthlo) (show 0 < growth mP pP+1 by linarith)
    nlinarith only [h]
  unfold scale
  exact ⟨by positivity,(div_lt_iff₀ (by positivity)).mpr (by simpa using square)⟩

theorem affine_interpolate (H S : Mobius) (p q x b t : ℝ) :
    affineDen H S p q x (b*t) =
      (1-t)*affineDen H S p q x 0+t*affineDen H S p q x b := by
  unfold affineDen
  ring

theorem period_ratio_all (hl sl hr sr : Word) (x y lo hi : ℝ) (n : Nat) (hn : 1 ≤ n)
    (b0 : 0 < affineDen (cfM hr) (cfM sr) pP qP y 0)
    (b1 : 0 < affineDen (cfM hr) (cfM sr) pP qP y (scale mP pP))
    (h0 : affineDen (cfM hl) (cfM sl) pP qP x 0 /
        affineDen (cfM hr) (cfM sr) pP qP y 0 ∈ Set.Icc lo hi)
    (h1 : affineDen (cfM hl) (cfM sl) pP qP x (scale mP pP) /
        affineDen (cfM hr) (cfM sr) pP qP y (scale mP pP) ∈ Set.Icc lo hi) :
    bottom (cfM (hl++repeatWord period n++sl)) x 1 /
      bottom (cfM (hr++repeatWord period n++sr)) y 1 ∈ Set.Icc lo hi := by
  have hb := period_scale_bounds
  have nz : (growth mP pP)^n ≠ 0 := by
    have hp := period_bounds.1.1
    apply pow_ne_zero
    unfold growth mP
    intro h
    linarith
  let t := (scale mP pP)^n / (scale mP pP)
  have tn : t ∈ Set.Icc 0 1 := by
    refine ⟨div_nonneg (pow_nonneg hb.1.le _) hb.1.le, ?_⟩
    apply (div_le_iff₀ hb.1).mpr
    rw [one_mul]
    simpa only [pow_one] using pow_le_pow_of_le_one hb.1.le hb.2.le hn
  have et : scale mP pP * t = (scale mP pP)^n := by
    dsimp [t]
    field_simp [hb.1.ne']
  have H := Berstein.TernaryAnnulus.ratio_between_endpoints _ _ _ _ t lo hi tn b0 b1 h0 h1
  rw [← affine_interpolate, ← affine_interpolate,et,← period_word_den,← period_word_den,
    div_div_div_cancel_right₀ nz] at H
  exact H

#print axioms cfM_append
#print axioms period_word_den
#print axioms period_word_displacement
#print axioms period_ratio_all
end Berstein.RightAnnulus
