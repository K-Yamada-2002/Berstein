import PeriodicMobius
import PeriodicLabels
import Mathlib.Analysis.Real.Sqrt

namespace Berstein.RightAnnulus
open Berstein.CFPrefixBounds
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.PeriodicLabels

/-- The actual outward period from the archived alpha construction. -/
def period : Word := [three,one,one,one,three,one,three,one,two,one,three,one]
noncomputable def mP : Mobius := ⟨949,1203,3456,4381⟩
noncomputable def pP : ℝ := (-143+Real.sqrt 49321)/288
noncomputable def qP : ℝ := (-143-Real.sqrt 49321)/288

theorem period_coeff : mobiusCoeffs period = ⟨1203,949,4381,3456⟩ := by decide +kernel
theorem period_map (x : ℝ) (hx : 0 ≤ x) : tailMap period x = mP.eval x := by
  rw [tailMap_eq_mobius _ _ hx,period_coeff]
  norm_num [mP,Mobius.eval]
  ring

theorem period_bounds : pP ∈ Set.Icc (0 : ℝ) 1 ∧ qP < 0 := by
  have H := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 49321)
  have E := Real.sqrt_nonneg (49321 : ℝ)
  have low : (222 : ℝ) ≤ Real.sqrt 49321 := by
    by_contra! z
    have e := mul_pos (sub_pos.mpr z) (show 0 < (222 : ℝ)+Real.sqrt 49321 by positivity)
    nlinarith only [e,H]
  have high : Real.sqrt 49321 ≤ (223 : ℝ) := by
    by_contra! z
    have e := mul_pos (sub_pos.mpr z) (show 0 < Real.sqrt 49321+(223 : ℝ) by positivity)
    nlinarith only [e,H]
  unfold pP qP
  exact ⟨⟨by linarith,by linarith⟩,by linarith⟩

theorem pP_fixed : mP.Fixed pP := by
  have H := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 49321)
  unfold Mobius.Fixed mP pP
  nlinarith only [H]

theorem qP_fixed : mP.Fixed qP := by
  have H := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 49321)
  unfold Mobius.Fixed mP qP
  nlinarith only [H]

theorem lambda_period : growth mP pP = 2665+12*Real.sqrt 49321 := by
  unfold growth mP pP
  ring

theorem period_cross (x : ℝ) (hx : x ∈ Set.Icc 0 1) (n : Nat) :
    cross pP qP ((tailMap period)^[n] x) = (scale mP pP)^n*cross pP qP x := by
  have maps : Set.MapsTo mP.eval (Set.Icc 0 1) (Set.Icc 0 1) := by
    intro y hy
    rw [←period_map y hy.1]
    exact tailMap_mem_Icc _ hy
  have np (y : ℝ) (hy : y ∈ Set.Icc 0 1) : y ≠ qP ∧ mP.c*y+mP.d ≠ 0 :=
    ⟨ne_of_gt (period_bounds.2.trans_le hy.1),by unfold mP; simpa using
      (show (3456 : ℝ)*y+4381 ≠ 0 from (show 0 < (3456 : ℝ)*y+4381 by linarith [hy.1]).ne')⟩
  have compare : ∀ k, ((tailMap period)^[k] x) = mP.eval^[k] x := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      simp only [Function.iterate_succ_apply',ih]
      exact period_map _ ((maps.iterate k hx).1)
  rw [compare n]
  exact cross_iterate mP _ pP_fixed qP_fixed
    (ne_of_gt (period_bounds.2.trans_le period_bounds.1.1))
    (by norm_num [mP]) maps np hx n

def repeated : Label := ⟨[],period⟩

theorem repeated_value : val repeated = pP := by
  let y := val repeated
  have hy := val_unit repeated
  have e : val (prepend period repeated) = val repeated :=
    equalValues _ _ (by decide +kernel)
  rw [val_prepend,period_map _ hy.1] at e
  have nz : (3456 : ℝ)*y+4381 ≠ 0 :=
    (show (0 : ℝ) < 3456*y+4381 by linarith [hy.1]).ne'
  change (949*y+1203)/(3456*y+4381) = y at e
  have E := (div_eq_iff nz).mp e
  have hS := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 49321)
  have mul : (y-pP)*(y-qP)=0 := by
    unfold pP qP
    nlinarith only [E,hS]
  have h := (mul_eq_zero.mp mul).resolve_right
    (sub_ne_zero.mpr (ne_of_gt (period_bounds.2.trans_le hy.1)))
  exact sub_eq_zero.mp h

def leftAlphaWord : Word := [one,two,one,two,one,three,three,two,one,three,one,two,one,three,one]
def rightAlphaWord : Word := [one,three,one,two,one,two,three,three,one,three,one,two,one,three,one]

/-- The arithmetic value of the previously archived arms. This does not
assert the remaining positive coverage or the right-hand exclusion. -/
theorem alpha_mark_value :
    3 + val (prepend leftAlphaWord repeated) + val (prepend rightAlphaWord repeated) =
      3 + tailMap leftAlphaWord pP + tailMap rightAlphaWord pP := by
  rw [val_prepend,val_prepend,repeated_value]

def pBox : Berstein.QBounds :=
  ⟨((222083317698561050652923331/10^24)-143)/288,
   ((222083317698561050652923332/10^24)-143)/288⟩

theorem p_box : pBox.mem pP := by
  let lo : ℝ := 222083317698561050652923331/10^24
  let hi : ℝ := 222083317698561050652923332/10^24
  have sq := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 49321)
  have pos := Real.sqrt_nonneg (49321 : ℝ)
  have l : lo ≤ Real.sqrt 49321 := by
    by_contra! h
    have e := mul_pos (sub_pos.mpr h) (show 0 < lo+Real.sqrt 49321 by unfold lo; positivity)
    dsimp [lo] at e
    nlinarith only [e,sq]
  have r : Real.sqrt 49321 ≤ hi := by
    by_contra! h
    have e := mul_pos (sub_pos.mpr h) (show 0 < Real.sqrt 49321+hi by unfold hi; positivity)
    dsimp [hi] at e
    nlinarith only [e,sq]
  simp only [Berstein.QBounds.mem,pBox,pP,Rat.cast_div,Rat.cast_sub,Rat.cast_pow,Rat.cast_ofNat]
  dsimp [lo,hi] at l r
  constructor <;> linarith [l,r]

theorem alpha_mark_bracket :
    let a := 3 + val (prepend leftAlphaWord repeated) + val (prepend rightAlphaWord repeated)
    (452079422589200137769698475050/10^29 : ℝ) < a ∧
      a < (452079422589200137769698475051/10^29 : ℝ) := by
  dsimp only
  rw [alpha_mark_value]
  have l := enclose_sound leftAlphaWord pBox (by decide +kernel) p_box
  have r := enclose_sound rightAlphaWord pBox (by decide +kernel) p_box
  have c₁ : (452079422589200137769698475050/10^29 : ℚ) <
      3 + (enclose leftAlphaWord pBox).lo + (enclose rightAlphaWord pBox).lo := by decide +kernel
  have c₂ : (3 : ℚ) + (enclose leftAlphaWord pBox).hi + (enclose rightAlphaWord pBox).hi <
      452079422589200137769698475051/10^29 := by decide +kernel
  have h₁ := (Rat.cast_lt (K := ℝ)).mpr c₁
  have h₂ := (Rat.cast_lt (K := ℝ)).mpr c₂
  push_cast at h₁ h₂
  exact ⟨by linarith only [h₁,l.1,r.1],by linarith only [h₂,l.2,r.2]⟩

#print axioms alpha_mark_bracket
#print axioms repeated_value
#print axioms alpha_mark_value
#print axioms period_cross
#print axioms lambda_period
end Berstein.RightAnnulus
