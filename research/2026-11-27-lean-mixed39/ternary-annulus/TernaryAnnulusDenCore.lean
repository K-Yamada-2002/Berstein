import TernaryAnnulusDen
import ActualShape

namespace Berstein.TernaryAnnulus
open HallRay.ContinuedFraction Berstein.GuardTree

noncomputable def physicalDen (w : Word) (x : ℝ) : ℝ :=
  (mobiusCoeffs w).C+(mobiusCoeffs w).D*x

theorem physicalDen_pos (w : Word) (x : ℝ) (hx : 0 ≤ x) : 0 < physicalDen w x := by
  have pos : (0 : ℝ) < (mobiusCoeffs w).C := by exact_mod_cast mobius_C_pos w
  unfold physicalDen
  positivity

theorem physicalDen_append (u v : Word) (x : ℝ) (hx : 0 ≤ x) :
    physicalDen (u++v) x = physicalDen u (tailMap v x)*physicalDen v x := by
  have nz := (physicalDen_pos v x hx).ne'
  unfold physicalDen at nz ⊢
  rw [Berstein.ActualShape.appendAll,tailMap_eq_mobius _ _ hx]
  push_cast
  field_simp [nz]
  ring

def threes (n : ℕ) : Word := List.replicate (2*n) three
theorem threes_step (n : ℕ) : threes (n+1) = [three,three]++threes n := by
  unfold threes
  rw [show 2*(n+1) = 2+2*n by omega,List.replicate_add]
  rfl

theorem threes_value (x : ℝ) (hx : x ∈ Set.Icc 0 1) (n : ℕ) :
    tailMap (threes n) x = H^[n] x := by
  induction n with
  | zero => simp [threes]
  | succ n ih =>
    rw [threes_step,tailMap_append,ih,H_is_word_33 _ (repeat_cross x hx n).1.1,
      Function.iterate_succ_apply']

theorem threes_den (x : ℝ) (hx : x ∈ Set.Icc 0 1) (n : ℕ) :
    physicalDen (threes n) x = periodDen x n := by
  induction n with
  | zero => simp [threes,physicalDen,mobiusCoeffs,periodDen]
  | succ n ih =>
    rw [threes_step,physicalDen_append _ _ _ hx.1,threes_value _ hx,ih]
    unfold physicalDen
    rw [show periodDen x (n+1) = periodDen x n * (3*(H^[n] x)+10) by rfl]
    rw [show mobiusCoeffs [three,three] = ⟨3,1,10,3⟩ by decide +kernel]
    push_cast
    ring

theorem whole_den (base tail : Word) (u : ℝ) (hu : u ∈ Set.Icc 0 1) (n : ℕ) :
    let x := tailMap tail u
    let c : ℝ := (mobiusCoeffs base).D
    let d : ℝ := (mobiusCoeffs base).C
    physicalDen ((base++threes n)++tail) u / ev^n =
      (((c*p+d) + (rho^n * cross x)*(c*(p-q)-(c*p+d))) * (x-q)/(p-q)) *
        physicalDen tail u := by
  dsimp only
  let x := tailMap tail u
  have hx := tailMap_mem_Icc tail hu
  rw [physicalDen_append _ _ _ hu.1,physicalDen_append _ _ _ hx.1,
    threes_value _ hx,threes_den _ hx]
  rw [mul_div_right_comm]
  simpa [physicalDen,add_comm,mul_comm] using
    congrArg (fun z : ℝ => z*physicalDen tail u)
      (normalized_den x ((mobiusCoeffs base).D : ℝ) ((mobiusCoeffs base).C : ℝ) hx n)

#print axioms whole_den
end Berstein.TernaryAnnulus
