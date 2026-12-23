import DirectChart
import Berstein.GraphNumericSound
import Berstein.FractionalLinear

namespace Berstein.ActualShape
open HallRay.ContinuedFraction Berstein.PrefixPath Berstein.CFPrefixBounds
open Berstein.DirectChart

theorem appendAll (u v : Word) :
    mobiusCoeffs (u++v) =
      let a := mobiusCoeffs u
      let b := mobiusCoeffs v
      ⟨a.B*b.A+a.A*b.C,a.B*b.B+a.A*b.D,a.D*b.A+a.C*b.C,a.D*b.B+a.C*b.D⟩ := by
  induction v using List.reverseRecOn with
  | nil => simp [mobiusCoeffs]
  | append_singleton v a ih =>
    rw [← List.append_assoc, appendCoeffs, ih, appendCoeffs]
    dsimp only
    congr 1 <;> ring

theorem denomRatio_append_one (u : Word) (d : PartialQuotient) :
    denominatorRatio (u++[d]) = 1 / ((d.val : ℝ)+denominatorRatio u) := by
  have C : (0 : ℝ) < (mobiusCoeffs u).C := by exact_mod_cast mobius_C_pos u
  have D : (0 : ℝ) ≤ (mobiusCoeffs u).D := by positivity
  have A : (0 : ℝ) < d.val := by exact_mod_cast d.property
  have B : (0 : ℝ) < (mobiusCoeffs u).C*d.val+(mobiusCoeffs u).D :=
    add_pos_of_pos_of_nonneg (mul_pos C A) D
  rw [denominatorRatio,appendCoeffs]
  simp only [denominatorRatio,Nat.cast_add,Nat.cast_mul]
  field_simp [C.ne',B.ne']
  <;> ring

theorem denomRatio_append (u v : Word) :
    denominatorRatio (u++v) = tailMap v.reverse (denominatorRatio u) := by
  induction v using List.reverseRecOn with
  | nil => simp
  | append_singleton v a ih =>
    rw [← List.append_assoc, denomRatio_append_one, ih, List.reverse_append]
    rfl

theorem shape_step (u v : Word) (A B : QBounds)
    (hA : A.mem (denominatorRatio u)) (h0 : 0 ≤ A.lo)
    (hstep : qSub (enclose v.reverse A) B = true) :
    B.mem (denominatorRatio (u++v)) := by
  rw [denomRatio_append]
  obtain ⟨hlo,hhi⟩ := of_decide_eq_true hstep
  obtain ⟨hl,hr⟩ := enclose_sound v.reverse A h0 hA
  exact ⟨(Rat.cast_le.mpr hlo).trans hl,hr.trans (Rat.cast_le.mpr hhi)⟩

theorem factor_formula (u v : Word) {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    Normalization.scale (u++v) y / Normalization.scale u x =
      ((1+denominatorRatio u*x) /
        (((mobiusCoeffs v).C+(mobiusCoeffs v).D*y) +
          denominatorRatio u*((mobiusCoeffs v).A+(mobiusCoeffs v).B*y)))^2 := by
  have C : (0 : ℝ) < (mobiusCoeffs u).C := by exact_mod_cast mobius_C_pos u
  have Cv : (0 : ℝ) < (mobiusCoeffs v).C := by exact_mod_cast mobius_C_pos v
  have Cnew : (0 : ℝ) < (mobiusCoeffs (u++v)).C := by exact_mod_cast mobius_C_pos (u++v)
  have hxden : (0 : ℝ) < (mobiusCoeffs u).C+(mobiusCoeffs u).D*x := by positivity
  have hyden : (0 : ℝ) < (mobiusCoeffs (u++v)).C+(mobiusCoeffs (u++v)).D*y := by positivity
  unfold Normalization.scale denominatorRatio
  rw [appendAll] at hyden ⊢
  push_cast at hyden ⊢
  field_simp [C.ne',hxden.ne',hyden.ne']
  <;> ring

theorem factor_anchored (u v : Word) {y : ℝ} (hy : 0 ≤ y)
    (hy1 : y ≤ 1) :
    Normalization.scale (u++v) y / Normalization.scale u (tailMap v y) =
      (1 / ((mobiusCoeffs v).C+(mobiusCoeffs v).D*y))^2 := by
  have hx := (tailMap_mem_Icc v ⟨hy,hy1⟩).1
  rw [factor_formula u v hx hy,tailMap_eq_mobius v y hy]
  have Cv : (0 : ℝ) < (mobiusCoeffs v).C := by exact_mod_cast mobius_C_pos v
  have den : (0 : ℝ) < (mobiusCoeffs v).C+(mobiusCoeffs v).D*y := by positivity
  have r := (denominatorRatio_mem_Icc u).1
  have den' : (0 : ℝ) < ((mobiusCoeffs v).C+(mobiusCoeffs v).D*y) +
          denominatorRatio u*((mobiusCoeffs v).A+(mobiusCoeffs v).B*y) := by positivity
  congr 1
  field_simp [den.ne',den'.ne']
  <;> ring

/-- Both anchors lie in nonnegative boxes. At fixed r, the ratio is
increasing in the parent anchor and decreasing in the child anchor. -/
def ratioAt (v : Word) (r : ℚ) (a b : QBounds) : QBounds :=
  let m := mobiusCoeffs v
  let f := fun x y : ℚ => ((1+r*x)/(m.C+m.D*y+r*(m.A+m.B*y)))^2
  ⟨f a.lo b.hi,f a.hi b.lo⟩

def factorBounds (v : Word) (shape a b : QBounds) : QBounds :=
  GraphCertificate.hull (ratioAt v shape.lo a b) (ratioAt v shape.hi a b)

theorem ratioAt_sound (v : Word) (r : ℚ) (a b : QBounds) {x y : ℝ}
    (hρ : 0 ≤ r) (ha : 0 ≤ a.lo) (hb : 0 ≤ b.lo)
    (hx : a.mem x) (hy : b.mem y) :
    (ratioAt v r a b).mem (((1+(r : ℝ)*x)/
      ((mobiusCoeffs v).C+(mobiusCoeffs v).D*y+(r : ℝ)*((mobiusCoeffs v).A+(mobiusCoeffs v).B*y)))^2) := by
  let f := fun a : ℝ => 1+(r : ℝ)*a
  let g := fun b : ℝ => (mobiusCoeffs v).C+(mobiusCoeffs v).D*b+
    (r : ℝ)*((mobiusCoeffs v).A+(mobiusCoeffs v).B*b)
  have hρ' : (0 : ℝ) ≤ r := Rat.cast_nonneg.mpr hρ
  have ha' : (0 : ℝ) ≤ a.lo := Rat.cast_nonneg.mpr ha
  have hb' : (0 : ℝ) ≤ b.lo := Rat.cast_nonneg.mpr hb
  have px := ha'.trans hx.1
  have py := hb'.trans hy.1
  have fpos {a : ℝ} (ha : 0 ≤ a) : 0 < f a := by dsimp [f]; positivity
  have gpos {b : ℝ} (hb : 0 ≤ b) : 0 < g b := by
    have c : (0 : ℝ) < (mobiusCoeffs v).C := by exact_mod_cast mobius_C_pos v
    dsimp [g]; positivity
  have fm : Monotone f := fun x y h => add_le_add_right (mul_le_mul_of_nonneg_left h hρ') _
  have gm : Monotone g := by
    intro x y h
    unfold g
    gcongr
  have lo := div_le_div₀ (fpos px).le (fm hx.1) (gpos py) (gm hy.2)
  have hi := div_le_div₀ (fpos (px.trans hx.2)).le (fm hx.2) (gpos hb') (gm hy.1)
  have ls := pow_le_pow_left₀ (div_nonneg (fpos ha').le (gpos (py.trans hy.2)).le) lo 2
  have hs := pow_le_pow_left₀ (div_nonneg (fpos px).le (gpos py).le) hi 2
  simpa only [ratioAt,QBounds.mem,Rat.cast_pow,Rat.cast_div,Rat.cast_add,Rat.cast_mul,
    Rat.cast_one,Rat.cast_natCast,f,g] using And.intro ls hs

theorem factor_bounds_sound (u v : Word) (shape a b : QBounds)
    (hshape : shape.mem (denominatorRatio u)) (hs : 0 ≤ shape.lo)
    (ha : 0 ≤ a.lo) (hb : 0 ≤ b.lo) {x y : ℝ} (hx : a.mem x) (hy : b.mem y) :
    (factorBounds v shape a b).mem (Normalization.scale (u++v) y / Normalization.scale u x) := by
  have px : 0 ≤ x := (Rat.cast_nonneg.mpr ha).trans hx.1
  have py : 0 ≤ y := (Rat.cast_nonneg.mpr hb).trans hy.1
  have hhi : 0 ≤ shape.hi := hs.trans (Rat.cast_le.mp (hshape.1.trans hshape.2))
  have l := GraphCertificate.hull_left (ratioAt v shape.lo a b) (ratioAt v shape.hi a b)
    (ratioAt_sound v shape.lo a b hs ha hb hx hy)
  have r := GraphCertificate.hull_right (ratioAt v shape.lo a b) (ratioAt v shape.hi a b)
    (ratioAt_sound v shape.hi a b hhi ha hb hx hy)
  have Cv : (0 : ℝ) < (mobiusCoeffs v).C := by exact_mod_cast mobius_C_pos v
  have pos {z : ℝ} (h : 0 ≤ z) :
      0 < (mobiusCoeffs v).C + (mobiusCoeffs v).D*y +
        ((mobiusCoeffs v).A+(mobiusCoeffs v).B*y)*z := by positivity
  rw [factor_formula u v px py]
  unfold factorBounds at *
  simp only [mul_comm (denominatorRatio u) x,
    mul_comm (denominatorRatio u) ((mobiusCoeffs v).A+(mobiusCoeffs v).B*y)] 
  exact FractionalLinear.square_fractional_enclosure hshape
    (pos (Rat.cast_nonneg.mpr hs)) (pos (Rat.cast_nonneg.mpr hhi))
    (pos (denominatorRatio_mem_Icc u).1)
    (add_nonneg (by norm_num) (mul_nonneg px (Rat.cast_nonneg.mpr hs)))
    (add_nonneg (by norm_num) (mul_nonneg px (Rat.cast_nonneg.mpr hhi)))
    (by simpa only [QBounds.mem,Set.mem_Icc,mul_comm (shape.lo : ℝ) x,
      mul_comm (shape.lo : ℝ) ((mobiusCoeffs v).A+(mobiusCoeffs v).B*y)] using l)
    (by simpa only [QBounds.mem,Set.mem_Icc,mul_comm (shape.hi : ℝ) x,
      mul_comm (shape.hi : ℝ) ((mobiusCoeffs v).A+(mobiusCoeffs v).B*y)] using r)

#print axioms shape_step
#print axioms factor_anchored
#print axioms factor_bounds_sound
end Berstein.ActualShape
