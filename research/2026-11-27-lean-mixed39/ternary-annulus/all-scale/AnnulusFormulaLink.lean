import TernaryAnnulusActualWords
import TernaryAnnulusScaled
import TernaryAnnulusDenCore

namespace Berstein.TernaryAnnulus
deriving instance DecidableEq for ScaleExpr
namespace Bands
open HallRay.ContinuedFraction Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 10000

def seedArmAt (i : Nat) : RealSeedArm := realSeedArms[i/2]?.getD ⟨[],[],[],0⟩
def seedTailAt (i : Nat) : Word := (seedArmAt i).pre ++ (seedArmAt i).ending
def pp : ScaleExpr := .mul (.sub (.coeff 0) (.rat 3)) (.rat (1/2))
def qq : ScaleExpr := .mul (.sub (.rat 0) (.add (.coeff 0) (.rat 3))) (.rat (1/2))
def evExpr : ScaleExpr := .mul (.add (.rat 11) (.mul (.rat 3) (.coeff 0))) (.rat (1/2))
def bd (i : Nat) : ScaleExpr := .rat (mobiusCoeffs (seedArmAt i).base).D
def bc (i : Nat) : ScaleExpr := .rat (mobiusCoeffs (seedArmAt i).base).C
def tailDenExpr (i : Nat) : ScaleExpr :=
  let m := mobiusCoeffs (seedTailAt i)
  .add (.mul (.rat m.D) (.coeff (i+1))) (.rat m.C)
def tailExpr (i : Nat) : ScaleExpr :=
  let m := mobiusCoeffs (seedTailAt i)
  .div (.add (.mul (.rat m.B) (.coeff (i+1))) (.rat m.A)) (tailDenExpr i)
def crossExpr (i : Nat) : ScaleExpr :=
  .div (.sub (tailExpr i) pp) (.sub (tailExpr i) qq)
def leading (i : Nat) : ScaleExpr := .add (.mul (bd i) pp) (bc i)
def vExpr (i : Nat) : ScaleExpr :=
  .div (.mul (.sub pp qq) (crossExpr i)) (.mul (leading i) (leading i))
def zExpr (i : Nat) : ScaleExpr :=
  .mul (.sub (.div (.mul (bd i) (.sub pp qq)) (leading i)) (.rat 1)) (crossExpr i)
def dExpr (i : Nat) : ScaleExpr :=
  .mul (.mul (leading i) (tailDenExpr i)) (.div (.sub (tailExpr i) qq) (.sub pp qq))

def generatedFormula (j : Nat) : ScaleExpr :=
  if j = 0 then .div (.rat 1) (.mul evExpr evExpr)
  else
    let i := (j-1)/3
    let k := (j-1)%3
    if k = 0 then vExpr i else if k = 1 then zExpr i else dExpr i

/-- The coefficient producer cannot silently change which physical seed,
continuant coefficients or endpoint labels are used. -/
theorem formulaMatches :
    (List.range 229).all (fun j => decide (exprAt j = generatedFormula j)) = true := by
  decide +kernel

theorem expr_eq_generated (j : Nat) (h : j < 229) :
    exprAt j = generatedFormula j :=
  of_decide_eq_true (List.all_eq_true.mp formulaMatches j (List.mem_range.mpr h))

noncomputable def uAt (i : Nat) : ℝ := value 0 (chosenTail i)
noncomputable def xAt (i : Nat) : ℝ := tailMap (seedTailAt i) (uAt i)

theorem eval_pp : pp.value (coefficientInput chosenTail) 0 = p := by
  simp [pp,ScaleExpr.value,coefficientInput,p]
  ring
theorem eval_qq : qq.value (coefficientInput chosenTail) 0 = q := by
  simp [qq,ScaleExpr.value,coefficientInput,q]
  ring

theorem eval_tailDen (i : Nat) (hi : i < 76) :
    (tailDenExpr i).value (coefficientInput chosenTail) 0 = physicalDen (seedTailAt i) (uAt i) := by
  unfold tailDenExpr physicalDen uAt
  simp [ScaleExpr.value,coefficientInput,hi,add_comm]

theorem eval_tail (i : Nat) (hi : i < 76) (hu : 0 ≤ uAt i) :
    (tailExpr i).value (coefficientInput chosenTail) 0 = xAt i := by
  unfold tailExpr xAt
  rw [tailMap_eq_mobius _ _ hu]
  simp only [ScaleExpr.value, Rat.cast_natCast, eval_tailDen i hi]
  simp [coefficientInput,hi,uAt,physicalDen,add_comm]

theorem eval_cross (i : Nat) (hi : i < 76) (hu : 0 ≤ uAt i) :
    (crossExpr i).value (coefficientInput chosenTail) 0 = cross (xAt i) := by
  unfold crossExpr cross
  simp only [ScaleExpr.value,eval_pp,eval_qq,eval_tail i hi hu]

theorem eval_leading (i : Nat) :
    (leading i).value (coefficientInput chosenTail) 0 =
      (mobiusCoeffs (seedArmAt i).base).D * p + (mobiusCoeffs (seedArmAt i).base).C := by
  unfold leading bd bc
  simp only [ScaleExpr.value,eval_pp,Rat.cast_natCast]

theorem generated_v (i : Nat) : generatedFormula (3*i+1) = vExpr i := by
  unfold generatedFormula
  rw [if_neg (by omega : 3*i+1 ≠ 0)]
  have e : (3*i+1-1)/3 = i := by omega
  have f : (3*i+1-1)%3 = 0 := by omega
  simp [e,f] <;> congr 1 <;> omega

theorem generated_z (i : Nat) : generatedFormula (3*i+2) = zExpr i := by
  unfold generatedFormula
  rw [if_neg (by omega : 3*i+2 ≠ 0)]
  have e : (3*i+2-1)/3 = i := by omega
  have f : (3*i+2-1)%3 = 1 := by omega
  simp [e,f] <;> congr 1 <;> omega

theorem generated_d (i : Nat) : generatedFormula (3*i+3) = dExpr i := by
  unfold generatedFormula
  rw [if_neg (by omega : 3*i+3 ≠ 0)]
  have e : (3*i+3-1)/3 = i := by omega
  have f : (3*i+3-1)%3 = 2 := by omega
  simp [e,f] <;> congr 1 <;> omega

theorem coefficient_v (i : Nat) (hi : i < 76) (hu : 0 ≤ uAt i) :
    coefficient (coefficientInput chosenTail) (3*i+1) =
      armV (mobiusCoeffs (seedArmAt i).base).D (mobiusCoeffs (seedArmAt i).base).C (xAt i) := by
  unfold coefficient
  rw [expr_eq_generated _ (by omega), generated_v]
  unfold vExpr armV
  simp only [ScaleExpr.value,eval_leading,eval_pp,eval_qq,eval_cross i hi hu]
  ring

theorem coefficient_z (i : Nat) (hi : i < 76) (hu : 0 ≤ uAt i) :
    coefficient (coefficientInput chosenTail) (3*i+2) =
      armZ (mobiusCoeffs (seedArmAt i).base).D (mobiusCoeffs (seedArmAt i).base).C (xAt i) := by
  unfold coefficient
  rw [expr_eq_generated _ (by omega), generated_z]
  unfold zExpr armZ bd
  simp [ScaleExpr.value, eval_leading,eval_pp,eval_qq,eval_cross i hi hu]

theorem coefficient_d (i : Nat) (hi : i < 76) (hu : 0 ≤ uAt i) :
    coefficient (coefficientInput chosenTail) (3*i+3) =
      ((mobiusCoeffs (seedArmAt i).base).D * p + (mobiusCoeffs (seedArmAt i).base).C) *
      physicalDen (seedTailAt i) (uAt i) * ((xAt i-q)/(p-q)) := by
  unfold coefficient
  rw [expr_eq_generated _ (by omega), generated_d]
  unfold dExpr
  simp only [ScaleExpr.value,eval_leading,eval_pp,eval_qq,eval_tailDen i hi,eval_tail i hi hu]

/-- This is precisely the right hand side of whole_den. No rounding or
sampling of the insertion scale is involved. -/
theorem denominator_linear (c d x t e : ℝ) (hD : c*p+d ≠ 0) :
    ((c*p+d)*e*((x-q)/(p-q))) * (1+t*armZ c d x) =
      (((c*p+d)+(t*cross x)*(c*(p-q)-(c*p+d)))*(x-q)/(p-q))*e := by
  have h :
      (c*p+d)*(1+t*armZ c d x) =
        (c*p+d)+(t*cross x)*(c*(p-q)-(c*p+d)) := by
    unfold armZ
    field_simp [hD]
    <;> ring
  calc
    _ = ((c*p+d)*(1+t*armZ c d x))*((x-q)/(p-q))*e := by ring
    _ = _ := by rw [h]; ring

theorem linked_denominator (i : Nat) (hi : i < 76) (hu : 0 ≤ uAt i) (t : ℝ)
    (hD : (mobiusCoeffs (seedArmAt i).base).D * p +
        (mobiusCoeffs (seedArmAt i).base).C ≠ 0) :
    let x := xAt i
    let c : ℝ := (mobiusCoeffs (seedArmAt i).base).D
    let d : ℝ := (mobiusCoeffs (seedArmAt i).base).C
    let v := coefficient (coefficientInput chosenTail)
    v (3*i+3) * (1+t*v (3*i+2)) =
      (((c*p+d)+(t*cross x)*(c*(p-q)-(c*p+d)))*(x-q)/(p-q)) *
        physicalDen (seedTailAt i) (uAt i) := by
  dsimp only
  rw [coefficient_d i hi hu, coefficient_z i hi hu]
  exact denominator_linear _ _ _ _ _ hD

#print axioms linked_denominator
#print axioms formulaMatches
#print axioms coefficient_v
#print axioms coefficient_z
#print axioms coefficient_d
end Bands
end Berstein.TernaryAnnulus
