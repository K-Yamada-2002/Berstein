import TernaryAnnulus

namespace Berstein.RightAnnulus
open Set

/-- The even-period case, when the continued-fraction Möbius matrix
has determinant one. These identities are independent of a particular
period length and do not encode any numerical interval certificate. -/
structure Mobius where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ

noncomputable def Mobius.eval (m : Mobius) (x : ℝ) := (m.a*x+m.b)/(m.c*x+m.d)
def Mobius.Fixed (m : Mobius) (x : ℝ) := m.a*x+m.b = x*(m.c*x+m.d)
noncomputable def cross (p q x : ℝ) := (x-p)/(x-q)
noncomputable def growth (m : Mobius) (p : ℝ) := m.c*p+m.d
noncomputable def scale (m : Mobius) (p : ℝ) := 1/(growth m p)^2

theorem factor_at (m : Mobius) {p : ℝ} (hp : m.Fixed p) (x : ℝ) :
    m.a*x+m.b-p*(m.c*x+m.d) = (m.a-m.c*p)*(x-p) := by
  unfold Mobius.Fixed at hp
  nlinarith only [hp]

theorem complementary (m : Mobius) {p q : ℝ}
    (hp : m.Fixed p) (hq : m.Fixed q) (hpq : p ≠ q) :
    m.a-m.c*q = growth m p := by
  have h : (p-q)*((m.a-m.c*q)-growth m p) = 0 := by
    unfold growth Mobius.Fixed at *
    nlinarith only [hp,hq]
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hpq))

theorem determinant_fixed (m : Mobius) {p : ℝ}
    (hp : m.Fixed p) (det : m.a*m.d-m.b*m.c=1) :
    (m.a-m.c*p)*growth m p = 1 := by
  unfold growth Mobius.Fixed at *
  have e := congrArg (fun x : ℝ => m.c*x) hp
  nlinarith only [det,e]

theorem cross_step (m : Mobius) {p q x : ℝ}
    (hp : m.Fixed p) (hq : m.Fixed q) (hpq : p ≠ q)
    (det : m.a*m.d-m.b*m.c=1) (hx : x ≠ q) (den : m.c*x+m.d ≠ 0) :
    cross p q (m.eval x) = scale m p * cross p q x := by
  have dp := determinant_fixed m hp det
  have L : growth m p ≠ 0 := by intro e; rw [e,mul_zero] at dp; norm_num at dp
  have R := complementary m hp hq hpq
  have E (r : ℝ) (hr : m.Fixed r) : m.eval x-r = ((m.a-m.c*r)*(x-r))/(m.c*x+m.d) := by
    unfold Mobius.eval
    apply (eq_div_iff den).mpr
    rw [sub_mul, div_mul_cancel₀ _ den, factor_at m hr]
  rw [cross,cross,E p hp,E q hq,R,scale,div_div_div_cancel_right₀ den]
  field_simp [L,sub_ne_zero.mpr hx]
  have e := congrArg (fun y : ℝ => (x-p)*y) dp
  nlinarith only [e]

theorem cross_iterate (m : Mobius) {p q : ℝ} (S : Set ℝ)
    (hp : m.Fixed p) (hq : m.Fixed q) (hpq : p ≠ q)
    (det : m.a*m.d-m.b*m.c=1) (inv : MapsTo m.eval S S)
    (nz : ∀ x ∈ S, x ≠ q ∧ m.c*x+m.d ≠ 0)
    {x : ℝ} (hx : x ∈ S) (n : Nat) :
    cross p q (m.eval^[n] x) = (scale m p)^n * cross p q x := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    have hm := inv.iterate n hx
    rw [cross_step m hp hq hpq det (nz _ hm).1 (nz _ hm).2, ih,pow_succ']
    ring

theorem recovered_displacement {p q x : ℝ} (hx : x ≠ q) (hpq : p ≠ q) :
    x-p = (p-q)*cross p q x/(1-cross p q x) := by
  have h : 1-cross p q x = (p-q)/(x-q) := by
    unfold cross
    field_simp [sub_ne_zero.mpr hx]
    ring
  rw [h,cross]
  field_simp [sub_ne_zero.mpr hx,sub_ne_zero.mpr hpq]

#print axioms cross_step
#print axioms cross_iterate
#print axioms recovered_displacement
end Berstein.RightAnnulus
