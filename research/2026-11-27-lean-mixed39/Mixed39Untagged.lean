import Mixed39Shape
import Berstein.FractionalLinear

namespace Berstein.Mixed39.Untagged
open HallRay.ContinuedFraction Berstein.GraphMeaning

noncomputable def factor (w : Word) (r x y : ℝ) : ℝ :=
  let m := mobiusCoeffs w
  ((1+r*x)/((m.C+m.D*y)+r*(m.A+m.B*y)))^2

def qFactor (w : Word) (r x y : ℚ) : ℚ :=
  let m := mobiusCoeffs w
  ((1+r*x)/((m.C+m.D*y)+r*(m.A+m.B*y)))^2

theorem factor_cast (w : Word) (r x y : ℚ) :
    (qFactor w r x y : ℝ) = factor w r x y := by
  simp [qFactor, factor]

theorem positive_den (w : Word) {r y : ℝ} (hr : 0 ≤ r) (hy : 0 ≤ y) :
    let m := mobiusCoeffs w
    0 < ((m.C : ℝ)+m.D*y)+r*(m.A+m.B*y) := by
  dsimp
  have hc : (0 : ℝ) < (mobiusCoeffs w).C := by exact_mod_cast mobius_C_pos w
  positivity

theorem factor_mono (w : Word) {r x x' y y' : ℝ}
    (hr : 0 ≤ r) (hx : 0 ≤ x) (hy' : 0 ≤ y')
    (hxx : x ≤ x') (hyy : y' ≤ y) :
    factor w r x y ≤ factor w r x' y' := by
  have hy := hy'.trans hyy
  have hne : 0 ≤ (1+r*x) := by positivity
  have hnum : 1+r*x ≤ 1+r*x' := by gcongr
  let m := mobiusCoeffs w
  have hden : ((m.C : ℝ)+m.D*y')+r*(m.A+m.B*y') ≤
      ((m.C : ℝ)+m.D*y)+r*(m.A+m.B*y) := by gcongr
  have hquot := div_le_div₀ (hne.trans hnum) hnum (positive_den w hr hy') hden
  exact pow_le_pow_left₀ (div_nonneg hne (positive_den w hr hy).le) hquot 2

theorem over_shape (w : Word) {s c : QBounds} {r x y : ℝ}
    (hr : s.mem r) (hs : 0 ≤ s.lo) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hl : c.mem (factor w s.lo x y)) (hh : c.mem (factor w s.hi x y)) :
    c.mem (factor w r x y) := by
  have hlo : (0 : ℝ) ≤ s.lo := by exact_mod_cast hs
  have hhi := hlo.trans (hr.1.trans hr.2)
  let m := mobiusCoeffs w
  have he {z : ℝ} (hz : 0 ≤ z) :
      0 < (m.C+m.D*y)+(m.A+m.B*y)*z := by
    simpa [mul_comm] using positive_den w hz hy
  have hc (z : ℝ) : factor w z x y =
      ((1+x*z)/((m.C+m.D*y)+(m.A+m.B*y)*z))^2 := by
    simp [factor,m,mul_comm]
  rw [hc] at hl hh ⊢
  exact FractionalLinear.square_fractional_enclosure hr
    (he hlo) (he hhi) (he (hlo.trans hr.1)) (by positivity) (by positivity) hl hh

def checkCorners (w : Word) (s a b c : QBounds) : Prop :=
  0 ≤ s.lo ∧ 0 ≤ a.lo ∧ 0 ≤ b.lo ∧
    ∀ i j : Bool,
      let z := qFactor w (if i then s.hi else s.lo)
        (if j then a.hi else a.lo) (if j then b.lo else b.hi)
      c.lo ≤ z ∧ z ≤ c.hi

instance (w : Word) (s a b c : QBounds) : Decidable (checkCorners w s a b c) := by
  unfold checkCorners
  infer_instance

theorem derivative_sound (u w : Word) {s a b out : QBounds} {x y : ℝ}
    (hd : checkCorners w s a b out)
    (hs : s.mem (denominatorRatio u)) (hx : a.mem x) (hy : b.mem y) :
    out.mem (Normalization.scale (u++w) y / Normalization.scale u x) := by
  obtain ⟨hslo, halo, hblo, h⟩ := hd
  have ha : (0 : ℝ) ≤ a.lo := by exact_mod_cast halo
  have hb : (0 : ℝ) ≤ b.lo := by exact_mod_cast hblo
  have hsl : (0 : ℝ) ≤ s.lo := by exact_mod_cast hslo
  have hcorner (i j : Bool) :
      out.mem (factor w (if i then s.hi else s.lo)
        (if j then a.hi else a.lo) (if j then b.lo else b.hi)) := by
    cases i <;> cases j
    all_goals
      simp only [Bool.false_eq_true, ↓reduceIte]
      rw [← factor_cast]
      unfold QBounds.mem
      first
      | exact_mod_cast h false false
      | exact_mod_cast h false true
      | exact_mod_cast h true false
      | exact_mod_cast h true true
  have hlo := over_shape w hs hslo ha (hb.trans (hy.1.trans hy.2))
    (hcorner false false) (hcorner true false)
  have hhi := over_shape w hs hslo (ha.trans (hx.1.trans hx.2)) hb
    (hcorner false true) (hcorner true true)
  rw [scale_append_ratio u w (ha.trans hx.1) (hb.trans hy.1)]
  change out.mem (factor w (denominatorRatio u) x y)
  exact ⟨hlo.1.trans (factor_mono w (hsl.trans hs.1) ha (hb.trans hy.1) hx.1 hy.2),
    (factor_mono w (hsl.trans hs.1) (ha.trans hx.1) hb hx.2 hy.1).trans hhi.2⟩

#print axioms derivative_sound
end Berstein.Mixed39.Untagged
