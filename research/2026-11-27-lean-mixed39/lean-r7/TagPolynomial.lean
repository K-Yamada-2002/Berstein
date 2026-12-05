import ActualShape
import PeriodicLabels

/-!
A derivative tag denotes one positive algebraic denominator, even when
different words and periodic anchors give the tag. We need no fixed
quadratic field or approximation-equality rule. Check a polynomial up to
proportionality and a strict choice of branch at its vertex.
-/
namespace Berstein.TagPolynomial
open HallRay.ContinuedFraction Berstein.PeriodicLabels Berstein.ActualShape
open Berstein.DirectChart

structure Quadratic where
  a : ℤ
  b : ℤ
  c : ℤ
  deriving Repr

noncomputable def eval (P : Quadratic) (x : ℝ) : ℝ := (P.a : ℝ)*x^2 + (P.b : ℝ)*x + P.c

def periodPoly (w : Word) : Quadratic :=
  let m := mobiusCoeffs w
  ⟨m.D,(m.C : ℤ)-m.B,-(m.A : ℤ)⟩

/-- Pull a polynomial in y back along den*y=num, allowing arbitrary
linear forms den and num in the new root x. -/
def substLinear (P : Quadratic) (n1 n0 d1 d0 : ℤ) : Quadratic :=
  ⟨P.a*n1^2+P.b*n1*d1+P.c*d1^2,
    2*P.a*n1*n0+P.b*(n1*d0+n0*d1)+2*P.c*d1*d0,
    P.a*n0^2+P.b*n0*d0+P.c*d0^2⟩

theorem subst_sound (P : Quadratic) (n1 n0 d1 d0 : ℤ) (x y : ℝ)
    (hy : eval P y = 0)
    (eq : (d1*x+d0)*y = n1*x+n0) :
    eval (substLinear P n1 n0 d1 d0) x = 0 := by
  unfold eval substLinear
  push_cast
  have H : (P.a : ℝ)*((n1 : ℝ)*x+n0)^2 +
      (P.b : ℝ)*((n1 : ℝ)*x+n0)*((d1 : ℝ)*x+d0) +
      (P.c : ℝ)*((d1 : ℝ)*x+d0)^2 = 0 := by
    rw [← eq]
    calc
      _ = (((d1 : ℝ)*x+d0)^2) * eval P y := by unfold eval; ring
      _ = 0 := by rw [hy,mul_zero]
  linarith only [H]

theorem period_fixed (v : Word) (hne : v ≠ []) :
    val ⟨[],v⟩ = tailMap v (val ⟨[],v⟩) := by
  have hv : 0 < v.length := List.length_pos_iff.mpr hne
  have hprefix : Berstein.GuardTree.pref (digit ⟨[],v⟩) v.length = v := by
    apply List.ext_getElem (by simp)
    intro i hi h
    simp [Berstein.GuardTree.pref,digit,Nat.mod_eq_of_lt h,List.getElem?_eq_getElem h]
  have shift : (fun k => digit ⟨[],v⟩ (v.length+k)) = digit ⟨[],v⟩ := by
    funext k
    simp [digit,Nat.add_mod_left]
  calc
    val ⟨[],v⟩ = tailMap (Berstein.GuardTree.pref (digit ⟨[],v⟩) v.length)
        (value 0 (fun n => digit ⟨[],v⟩ (v.length+n))) :=
      value_zero_eq_tailMap_prefix _ _
    _ = tailMap v (val ⟨[],v⟩) := by rw [hprefix,shift]; rfl

theorem period_root (v : Word) (hne : v ≠ []) : eval (periodPoly v) (val ⟨[],v⟩) = 0 := by
  let y := val (⟨[],v⟩ : Label)
  have hy : 0 ≤ y := (val_unit _).1
  have hC : (0 : ℝ) < (mobiusCoeffs v).C := by exact_mod_cast mobius_C_pos v
  have den : 0 < ((mobiusCoeffs v).C : ℝ)+(mobiusCoeffs v).D*y := by positivity
  have f := period_fixed v hne
  change y = tailMap v y at f
  rw [tailMap_eq_mobius v y hy,eq_div_iff den.ne'] at f
  change eval (periodPoly v) y = 0
  unfold eval periodPoly
  push_cast
  nlinarith only [f]

def labelPoly (z : Label) : Quadratic :=
  let P := periodPoly z.per
  let m := mobiusCoeffs z.pre
  substLinear P m.C (-(m.A : ℤ)) (-(m.D : ℤ)) m.B

theorem label_root (z : Label) (hne : z.per ≠ []) : eval (labelPoly z) (val z) = 0 := by
  let v := z.per
  let y := val (⟨[],v⟩ : Label)
  let x := val z
  have hy : 0 ≤ y := (val_unit _).1
  have hC : (0 : ℝ) < (mobiusCoeffs z.pre).C := by exact_mod_cast mobius_C_pos z.pre
  have de : 0 < ((mobiusCoeffs z.pre).C : ℝ)+(mobiusCoeffs z.pre).D*y := by positivity
  have e : x = tailMap z.pre y := by
    have t := val_prepend z.pre ⟨[],v⟩
    simpa [x,y,v,prepend] using t
  rw [tailMap_eq_mobius _ _ hy,eq_div_iff de.ne'] at e
  unfold labelPoly
  apply subst_sound _ _ _ _ _ x y (period_root v hne)
  push_cast
  nlinarith only [e]

def denPoly (w : Word) (z : Label) : Quadratic :=
  let m := mobiusCoeffs w
  substLinear (labelPoly z) 1 (-(m.C : ℤ)) 0 m.D

noncomputable def den (w : Word) (z : Label) : ℝ :=
  (mobiusCoeffs w).C + (mobiusCoeffs w).D*val z

theorem den_root (w : Word) (z : Label) (hne : z.per ≠ []) :
    eval (denPoly w z) (den w z) = 0 := by
  unfold denPoly
  apply subst_sound _ _ _ _ _ (den w z) (val z) (label_root z hne)
  simp [den]

theorem unique_branch (P : Quadratic) {x y : ℝ}
    (hx : eval P x = 0) (hy : eval P y = 0)
    (h : (0 < 2*(P.a : ℝ)*x+P.b ∧ 0 < 2*(P.a : ℝ)*y+P.b) ∨
      (2*(P.a : ℝ)*x+P.b < 0 ∧ 2*(P.a : ℝ)*y+P.b < 0)) : x = y := by
  have eq : (x-y)*((P.a : ℝ)*(x+y)+P.b) = 0 := by unfold eval at hx hy; nlinarith only [hx,hy]
  rcases mul_eq_zero.mp eq with e|e
  · linarith
  · rcases h with ⟨hl,hr⟩|⟨hl,hr⟩ <;> nlinarith only [e,hl,hr]

def samePoly (P Q : Quadratic) : Bool :=
  decide (P.a ≠ 0 ∧ Q.a ≠ 0 ∧ Q.a*P.b=P.a*Q.b ∧ Q.a*P.c=P.a*Q.c)

theorem poly_transfer (P Q : Quadratic) (h : samePoly P Q = true) {x : ℝ}
    (hx : eval P x = 0) : eval Q x = 0 := by
  obtain ⟨a,b,eq1,eq2⟩ := (of_decide_eq_true h : _)
  have a' : (P.a : ℝ) ≠ 0 := by exact_mod_cast a
  have b' : (Q.a : ℝ)*(P.b : ℝ) = (P.a : ℝ)*(Q.b : ℝ) := by exact_mod_cast eq1
  have c' : (Q.a : ℝ)*(P.c : ℝ) = (P.a : ℝ)*(Q.c : ℝ) := by exact_mod_cast eq2
  have e : (P.a : ℝ)*eval Q x = (Q.a : ℝ)*eval P x := by
    unfold eval
    grind -abstractProof
  rwa [hx,mul_zero,mul_eq_zero,or_iff_right a'] at e

def denBox (w : Word) (a : QBounds) : QBounds := denQ w a

def branchCheck (P : Quadratic) (box : QBounds) (above : Bool) : Bool :=
  let a := (2 : ℚ)*P.a
  let b := (P.b : ℚ)
  if above then decide (0 < a*box.lo+b ∧ 0 < a*box.hi+b)
  else decide (a*box.lo+b < 0 ∧ a*box.hi+b < 0)

theorem branch_sound (P : Quadratic) (B : QBounds) (above : Bool)
    (h : branchCheck P B above = true) {x : ℝ} (hx : B.mem x) :
    if above then 0 < 2*(P.a : ℝ)*x+P.b else 2*(P.a : ℝ)*x+P.b < 0 := by
  by_cases hh : (0 : ℝ) ≤ 2*(P.a : ℝ)
  · have lo := mul_le_mul_of_nonneg_left hx.1 hh
    have hi := mul_le_mul_of_nonneg_left hx.2 hh
    cases above
    · have h2 : (2 : ℝ)*(P.a : ℝ)*(B.hi : ℝ)+P.b < 0 := by
        have hh := (of_decide_eq_true h : (2 : ℚ)*P.a*B.lo+P.b < 0 ∧ _).2
        exact_mod_cast hh
      simp only [Bool.false_eq_true,↓reduceIte]
      linarith
    · have h2 : (0 : ℝ) < (2 : ℝ)*P.a*(B.lo : ℝ)+P.b := by
        have hh := (of_decide_eq_true h : (0 : ℚ) < (2 : ℚ)*P.a*B.lo+P.b ∧ _).1
        exact_mod_cast hh
      simp only [↓reduceIte]
      linarith
  · have hn := le_of_not_ge hh
    have lo := mul_le_mul_of_nonpos_left hx.1 hn
    have hi := mul_le_mul_of_nonpos_left hx.2 hn
    cases above
    · have h2 : (2 : ℝ)*(P.a : ℝ)*(B.lo : ℝ)+P.b < 0 := by
        have hh := (of_decide_eq_true h : (2 : ℚ)*P.a*B.lo+P.b < 0 ∧ _).1
        exact_mod_cast hh
      simp only [Bool.false_eq_true,↓reduceIte]
      linarith
    · have h2 : (0 : ℝ) < (2 : ℝ)*P.a*(B.hi : ℝ)+P.b := by
        have hh := (of_decide_eq_true h : (0 : ℚ) < (2 : ℚ)*P.a*B.lo+P.b ∧ _).2
        exact_mod_cast hh
      simp only [↓reduceIte]
      linarith

#print axioms den_root
#print axioms unique_branch
#print axioms poly_transfer
#print axioms branch_sound
end Berstein.TagPolynomial
