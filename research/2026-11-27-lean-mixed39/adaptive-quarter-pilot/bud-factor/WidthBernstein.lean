import AdaptiveWidthGeometry

/-! Exact quadratic Bernstein enclosure of normalized width. This
keeps the dependence on the shape parameter common to the two factors,
rather than evaluating them at opposite adverse endpoints. No
differentiation or transcendental logarithm is necessary. -/
namespace Berstein.WidthBernstein
open Berstein.AdaptiveWidthGeometry
set_option maxHeartbeats 3000000

def p0 {K : Type*} [Field K] (a m M : K) := (1+a*m)*(1+a*M)
def p1 {K : Type*} [Field K] (a b m M : K) := ((1+a*m)*(1+b*M)+(1+b*m)*(1+a*M))/2

def coeffLo {K : Type*} [Field K] [Min K] (a b m M u v : K) :=
  min (p0 a m M / p0 a u v) (min (p1 a b m M / p1 a b u v) (p0 b m M / p0 b u v))
def coeffHi {K : Type*} [Field K] [Max K] (a b m M u v : K) :=
  max (p0 a m M / p0 a u v) (max (p1 a b m M / p1 a b u v) (p0 b m M / p0 b u v))

theorem p0_pos {a m M : ℝ} (ha : 0 ≤ a) (hm : 0 ≤ m) (hM : 0 ≤ M) :
    0 < p0 a m M := by
  unfold p0; positivity

theorem p1_pos {a b m M : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hm : 0 ≤ m) (hM : 0 ≤ M) :
    0 < p1 a b m M := by
  unfold p1; positivity

theorem bernstein_identity (a b m M t : ℝ) :
    p0 ((1-t)*a+t*b) m M =
      (1-t)^2*p0 a m M + 2*t*(1-t)*p1 a b m M + t^2*p0 b m M := by
  unfold p0 p1
  ring

theorem ratio_bounds {a b m M u v r : ℝ}
    (ha : 0 ≤ a) (har : a ≤ r) (hrb : r ≤ b)
    (hm : 0 ≤ m) (hM : 0 ≤ M) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    coeffLo a b m M u v ≤ p0 r m M / p0 r u v ∧
      p0 r m M / p0 r u v ≤ coeffHi a b m M u v := by
  have hr := ha.trans har
  have hb := hr.trans hrb
  let lo := coeffLo a b m M u v
  let hi := coeffHi a b m M u v
  have d0 := p0_pos ha hu hv
  have d1 := p1_pos ha hb hu hv
  have d2 := p0_pos hb hu hv
  have dr := p0_pos hr hu hv
  have l0 : lo * p0 a u v ≤ p0 a m M := (le_div_iff₀ d0).1 (min_le_left _ _)
  have l1 : lo * p1 a b u v ≤ p1 a b m M :=
    (le_div_iff₀ d1).1 ((min_le_right _ _).trans (min_le_left _ _))
  have l2 : lo * p0 b u v ≤ p0 b m M :=
    (le_div_iff₀ d2).1 ((min_le_right _ _).trans (min_le_right _ _))
  have h0 : p0 a m M ≤ hi * p0 a u v := (div_le_iff₀ d0).1 (le_max_left _ _)
  have h1 : p1 a b m M ≤ hi * p1 a b u v :=
    (div_le_iff₀ d1).1 ((le_max_left _ _).trans (le_max_right _ _))
  have h2 : p0 b m M ≤ hi * p0 b u v :=
    (div_le_iff₀ d2).1 ((le_max_right _ _).trans (le_max_right _ _))
  by_cases hab : a=b
  · have he : r=a := by linarith
    rw [he]
    exact ⟨(le_div_iff₀ d0).2 l0,(div_le_iff₀ d0).2 h0⟩
  · let t := (r-a)/(b-a)
    have hp : 0 < b-a := sub_pos.mpr (lt_of_le_of_ne (har.trans hrb) hab)
    have ht0 : 0 ≤ t := div_nonneg (sub_nonneg.mpr har) hp.le
    have ht1 : t ≤ 1 := (div_le_iff₀ hp).2 (by linarith)
    have ht : (1-t)*a+t*b=r := by
      dsimp [t]
      field_simp [hp.ne']
      ring
    have hn := bernstein_identity a b m M t
    have hd := bernstein_identity a b u v t
    rw [ht] at hn hd
    have w0 : (0:ℝ) ≤ (1-t)^2 := sq_nonneg _
    have w1 : (0:ℝ) ≤ 2*t*(1-t) := by positivity
    have w2 : (0:ℝ) ≤ t^2 := sq_nonneg _
    constructor
    · apply (le_div_iff₀ dr).2
      calc
        lo * p0 r u v = (1-t)^2*(lo*p0 a u v)+2*t*(1-t)*(lo*p1 a b u v)+t^2*(lo*p0 b u v) := by rw [hd]; ring
        _ ≤ (1-t)^2*p0 a m M + 2*t*(1-t)*p1 a b m M + t^2*p0 b m M :=
          add_le_add (add_le_add (mul_le_mul_of_nonneg_left l0 w0) (mul_le_mul_of_nonneg_left l1 w1)) (mul_le_mul_of_nonneg_left l2 w2)
        _ = _ := hn.symm
    · apply (div_le_iff₀ dr).2
      calc
        p0 r m M = (1-t)^2*p0 a m M + 2*t*(1-t)*p1 a b m M + t^2*p0 b m M := hn
        _ ≤ (1-t)^2*(hi*p0 a u v)+2*t*(1-t)*(hi*p1 a b u v)+t^2*(hi*p0 b u v) :=
          add_le_add (add_le_add (mul_le_mul_of_nonneg_left h0 w0) (mul_le_mul_of_nonneg_left h1 w1)) (mul_le_mul_of_nonneg_left h2 w2)
        _ = _ := by rw [hd]; ring

theorem ratio_factor (r m M u v : ℝ) :
    p0 r m M / p0 r u v = factor M v r * factor m u r := by
  unfold p0 factor
  rw [div_mul_div_comm,mul_comm (1+r*M) (1+r*m),mul_comm (1+r*v) (1+r*u)]

theorem width_bernstein {m M u v ml mh Ml Mh ul uh vl vh a b r : ℝ}
    (hml : 0 ≤ ml) (hm : ml ≤ m) (hm' : m ≤ mh)
    (hM : Ml ≤ M) (hM' : M ≤ Mh) (hu : ul ≤ u) (hu' : u ≤ uh)
    (hv : vl ≤ v) (hv' : v ≤ vh)
    (hul : 0 ≤ ul) (hvl : 0 ≤ vl) (gap : mh < Ml) (hgap : uh ≤ vl)
    (hmu : m ≤ u) (huv : u ≤ v) (hvM : v ≤ M)
    (ha : 0 ≤ a) (har : a ≤ r) (hrb : r ≤ b) :
    ((vl-uh)/(Mh-ml))*coeffLo a b ml Ml uh vh ≤
      coord m M r v - coord m M r u ∧
    coord m M r v - coord m M r u ≤
      ((vh-ul)/(Ml-mh))*coeffHi a b mh Mh ul vl := by
  have hr := ha.trans har
  have hb := hr.trans hrb
  have hm0 := hml.trans hm
  have hmh := hm0.trans hm'
  have hMl := hmh.trans gap.le
  have hM0 := hMl.trans hM
  have hMh := hM0.trans hM'
  have hu0 := hul.trans hu
  have hv0 := hvl.trans hv
  have huh := hu0.trans hu'
  have hvh := hv0.trans hv'
  have hden : m < M := hm'.trans_lt (gap.trans_le hM)
  have hd := div_box (sub_nonneg.mpr hgap) (sub_pos.mpr gap)
      (sub_le_sub hv hu') (sub_le_sub hv' hu)
      (sub_le_sub hM hm') (sub_le_sub hM' hm)
  have k0 : 0 ≤ (vl-uh)/(Mh-ml) := div_nonneg (sub_nonneg.mpr hgap) (by linarith)
  have kn : 0 ≤ (v-u)/(M-m) := div_nonneg (sub_nonneg.mpr huv) (sub_nonneg.mpr hden.le)
  have fM := factor_box hMl hvl hM hM' hv hv' hr
  have fm := factor_box hml hul hm hm' hu hu' hr
  have fl := (ratio_bounds ha har hrb hml hMl huh hvh).1
  have fu := (ratio_bounds ha har hrb hmh hMh hul hvl).2
  rw [ratio_factor] at fl fu
  have hl := fl.trans (mul_le_mul fM.1 fm.1 (factor_nonneg hml huh hr) (factor_nonneg hM0 hv0 hr))
  have hh := (mul_le_mul fM.2 fm.2 (factor_nonneg hm0 hu0 hr) (factor_nonneg hMh hvl hr)).trans fu
  rw [coord_width hm0 hmu huv hden hr]
  constructor
  · calc
      _ ≤ ((vl-uh)/(Mh-ml))*(factor M v r*factor m u r) := mul_le_mul_of_nonneg_left hl k0
      _ ≤ _ := by
        rw [mul_assoc]
        exact mul_le_mul_of_nonneg_right hd.1 (mul_nonneg (factor_nonneg hM0 hv0 hr) (factor_nonneg hm0 hu0 hr))
  · rw [mul_assoc]
    exact (mul_le_mul_of_nonneg_right hd.2 (mul_nonneg (factor_nonneg hM0 hv0 hr) (factor_nonneg hm0 hu0 hr))).trans
      (mul_le_mul_of_nonneg_left hh (kn.trans hd.2))

#print axioms ratio_bounds
#print axioms width_bernstein
end Berstein.WidthBernstein
