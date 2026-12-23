import AnnulusScaleMath
import AnnulusPhysicalEndpoints

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.AnnulusAddresses
set_option maxHeartbeats 0
set_option maxRecDepth 4000
deriving instance DecidableEq for RealSeedArm, Address

def addressAt (r : Nat) : Address := addresses[r]?.getD default
def wordAt (i n : Nat) : Word := seedWord (seedArmAt i).base (seedTailAt i) n
noncomputable def height : ℝ := 3 + (tailMap [one,two,one,two] p + tailMap [one,three,one,one] p)
noncomputable def normalized (r k : Nat) (t : ℝ) := (rowVal r k .time).value cfCoef t
noncomputable def pointAt (r k n : Nat) := height + rho^n * normalized r k (rho^n)

theorem table_alignment (r : Nat) (hr : r < 19) :
    addressAt r ∈ addresses ∧ (addressAt r).exp = binAt r ∧
    (seedRows[r]?.getD default).geometry = (addressAt r).left*30+(addressAt r).right ∧
    (seedArmAt (4*r)).state = (addressAt r).left ∧
    (seedArmAt (4*r+1)) = (seedArmAt (4*r)) ∧
    (seedArmAt (4*r+2)).state = (addressAt r).right ∧
    (seedArmAt (4*r+3)) = (seedArmAt (4*r+2)) := by
  interval_cases r <;> decide +kernel

theorem seed_data (r k : Nat) (hr : r < 19) (hk : k < 4) :
    let s := seedArmAt (4*r+k)
    s ∈ realSeedArms ∧
    s.base = (if k < 2 then [one,two,one,two] else [one,three,one,one]) := by
  interval_cases k <;> interval_cases r <;> decide +kernel

theorem seed_det_of_arm (i : Nat) (hi : i < 76) :
    ((mobiusCoeffs (seedArmAt i).base).B : ℝ)*(mobiusCoeffs (seedArmAt i).base).C -
      ((mobiusCoeffs (seedArmAt i).base).A : ℝ)*(mobiusCoeffs (seedArmAt i).base).D = 1 := by
  have h := (seed_data (i/4) (i%4) (by omega) (by omega)).2
  rw [show 4*(i/4)+i%4 = i by omega] at h
  rw [h]
  split <;> norm_num [mobiusCoeffs,show one.val = 1 by decide,show two.val = 2 by decide,show three.val = 3 by decide]

theorem uAt_unit (i : Nat) : uAt i ∈ Set.Icc 0 1 := value_zero_mem_Icc (chosenTail i)

theorem arm_disp (i n : Nat) (hi : i < 76) :
    tailMap (wordAt i n) (uAt i) =
      tailMap (seedArmAt i).base p + rho^n * disp i (rho^n) := by
  unfold wordAt disp cfCoef
  rw [coefficient_v i hi (uAt_unit i).1, coefficient_z i hi (uAt_unit i).1]
  exact seed_value_formula _ _ _ (uAt_unit i) (seed_det_of_arm i hi) n

theorem arm_den (r k n : Nat) (hr : r < 19) (hk : k < 4) :
    physicalDen (wordAt (4*r+k) n) (uAt (4*r+k)) / ev^n = denV r k (rho^n) := by
  let i := 4*r+k
  have hi : i < 76 := by dsimp [i]; omega
  have nz : (mobiusCoeffs (seedArmAt i).base).D * p +
      (mobiusCoeffs (seedArmAt i).base).C ≠ 0 := by
    have hh := physicalDen_pos (seedArmAt i).base p p_bounds.1
    exact (by simpa [physicalDen,add_comm,mul_comm] using hh : 0 <
      (mobiusCoeffs (seedArmAt i).base).D * p + (mobiusCoeffs (seedArmAt i).base).C).ne'
  rw [denV_eq]
  exact (whole_den _ _ _ (uAt_unit i) n).trans (linked_denominator i hi (uAt_unit i).1 _ nz).symm

def endpointID (I : Input) (z : Address) (k : Nat) : Nat :=
  let s := if k < 2 then z.left else z.right
  if k%2 = 0 then (move I s 0).lowerId else (move I s 0).upperId

theorem actual_label {I : Input} {D : Atlas} (G : Good I D Guard.profile)
    (hdim : I.states = 30) (hlab : atlasLabelsOK I D = true)
    (r k : Nat) (hr : r < 19) (hk : k < 4) :
    G.model.raw (if k < 2 then (addressAt r).left else (addressAt r).right)
        (endpointID I (addressAt r) k) = uAt (4*r+k) := by
  have H := atlasLabel_value hlab (4*r+k) (by omega)
  have hrow : (4*r+k)/4 = r := by omega
  have hrem : (4*r+k)%4 = k := by omega
  have hpar : (4*r+k)%2 = k%2 := by omega
  have hgeom := (table_alignment r hr).2.2.1
  have hl : (seedRows[r]?.getD default).geometry / I.states = (addressAt r).left := by
    have b : (addressAt r).right < 30 := by interval_cases r <;> decide +kernel
    rw [hdim,hgeom]
    omega
  have hm : (seedRows[r]?.getD default).geometry % I.states = (addressAt r).right := by
    have b : (addressAt r).right < 30 := by interval_cases r <;> decide +kernel
    rw [hdim,hgeom]
    omega
  simpa [Good.model,seedAtlasLabel,endpointID,uAt,hrow,hrem,hpar,hl,hm] using H

theorem actual_ok {I : Input} {D : Atlas} (G : Good I D Guard.profile)
    (harms : seedArmsCheck I D = true) (r k n : Nat) (hr : r < 19) (hk : k < 4) :
    G.model.ok (if k < 2 then (addressAt r).left else (addressAt r).right)
      (wordAt (4*r+k) n) := by
  have H := all_seed_words_sound G harms _ (seed_data r k hr hk).1 n
  have al := (table_alignment r hr).2.2.2
  interval_cases k
  · exact al.1 ▸ H
  · exact ((congrArg RealSeedArm.state al.2.1).trans al.1) ▸ H
  · exact al.2.2.1 ▸ H
  · exact ((congrArg RealSeedArm.state al.2.2.2).trans al.2.2.1) ▸ H

theorem normalized_eq (r k : Nat) (t : ℝ) :
    normalized r k t =
      Berstein.DirectChart.mix (((k : ℚ)/32 : ℚ) : ℝ) (disp (4*r) t) (disp (4*r+1) t) +
      Berstein.DirectChart.mix (((k : ℚ)/32 : ℚ) : ℝ) (disp (4*r+2) t) (disp (4*r+3) t) := by
  unfold normalized rowVal disp Berstein.DirectChart.mix
  simp only [ScaleExpr.value,Rat.cast_div,Rat.cast_sub,Rat.cast_ofNat]
  have e10 : 1+12*r+3*0 = 3*(4*r)+1 := by omega
  have e20 : 2+12*r+3*0 = 3*(4*r)+2 := by omega
  have e1 (a : Nat) : 1+12*r+3*a = 3*(4*r+a)+1 := by omega
  have e2 (a : Nat) : 2+12*r+3*a = 3*(4*r+a)+2 := by omega
  simp only [e10,e20,e1,e2]
  ring

#print axioms actual_label
#print axioms normalized_eq
end Berstein.TernaryAnnulus.Bands
