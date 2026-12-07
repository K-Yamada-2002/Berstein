import TernaryAnnulusWords
import TernaryAnnulusDen

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree

theorem iterate66 (x : ℝ) (hx : x ∈ Set.Icc 0 1) (n : ℕ) :
    tailMap (inserted n) x = H^[n] x := by
  induction n with
  | zero => simp [inserted]
  | succ n ih =>
    have e : inserted (n+1) = [three,three] ++ inserted n := by
      unfold inserted
      rw [show 2*(n+1) = 2+2*n by omega,List.replicate_add]
      rfl
    rw [e,tailMap_append,ih,H_is_word_33 _ (repeat_cross x hx n).1.1,
      Function.iterate_succ_apply']

noncomputable def armV (c d x : ℝ) := (p-q)*cross x/(c*p+d)^2
noncomputable def armZ (c d x : ℝ) := (c*(p-q)/(c*p+d)-1)*cross x

/-- Matches the normalization from the exact real Möbius action, not
merely an interval arithmetic enclosure. -/
theorem armGain (x a b c d : ℝ) (hx : x ∈ Set.Icc 0 1)
    (hc : 0 ≤ c) (hd : 0 < d) (det : a*d-b*c = 1) (n : ℕ) :
    let t := rho^n
    (a*(H^[n] x)+b)/(c*(H^[n] x)+d) =
      (a*p+b)/(c*p+d) + t*(armV c d x/(1+t*armZ c d x)) := by
  dsimp only
  let t := rho^n
  let D := c*p+d
  let E := c*(p-q)-D
  let k := cross x
  have Dp : 0 < D := add_pos_of_nonneg_of_pos (mul_nonneg hc p_bounds.1) hd
  have zform : armZ c d x = E*k/D := by
    unfold armZ
    change (c*(p-q)/D-1)*k = E*k/D
    unfold E
    field_simp [Dp.ne']
  have form : 1+t*armZ c d x = (D+t*k*E)/D := by
    rw [zform]
    field_simp [Dp.ne']
  have e := all_scale_displacement x a b c d hx hc hd det n
  dsimp only at e
  apply sub_eq_iff_eq_add'.mp
  rw [e,form]
  unfold armV
  change t*k*(p-q)/(D*(D+t*k*E)) = t*((p-q)*k/D^2/((D+t*k*E)/D))
  by_cases H : D+t*k*E = 0
  · simp [H]
  · field_simp [Dp.ne',H]

theorem seed_value_formula (base tail : Word) (u : ℝ) (hu : u ∈ Set.Icc 0 1)
    (det : ((mobiusCoeffs base).B : ℝ)*(mobiusCoeffs base).C -
      ((mobiusCoeffs base).A : ℝ)*(mobiusCoeffs base).D = 1) (n : ℕ) :
    let x := tailMap tail u
    let c : ℝ := (mobiusCoeffs base).D
    let d : ℝ := (mobiusCoeffs base).C
    tailMap (seedWord base tail n) u =
      tailMap base p + rho^n*(armV c d x/(1+rho^n*armZ c d x)) := by
  dsimp only
  let x := tailMap tail u
  have hx := tailMap_mem_Icc tail hu
  rw [seedWord,tailMap_append,tailMap_append,iterate66 _ hx,
    tailMap_eq_mobius _ _ (repeat_cross x hx n).1.1,
    tailMap_eq_mobius _ _ p_bounds.1]
  simpa only [add_comm,mul_comm] using
    armGain x ((mobiusCoeffs base).B : ℝ) ((mobiusCoeffs base).A : ℝ)
      ((mobiusCoeffs base).D : ℝ) ((mobiusCoeffs base).C : ℝ) hx
      (by positivity) (by exact_mod_cast mobius_C_pos base) det n

#print axioms seed_value_formula
end Berstein.TernaryAnnulus.Bands
