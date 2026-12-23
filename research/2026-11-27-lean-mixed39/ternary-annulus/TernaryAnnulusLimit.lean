import TernaryAnnulusGlue
import PeriodicLabels

namespace Berstein.TernaryAnnulus
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.PeriodicLabels

theorem all_three_value : HallRay.ContinuedFraction.value 0 (fun _ => three) = p := by
  set y := HallRay.ContinuedFraction.value 0 (fun _ => three) with e
  have hy := value_zero_mem_Icc (fun _ => three)
  have nonnegative : 0 ≤ y := by rw [e]; exact hy.1
  have recurrence : y = 1 / (3+y) := by
    rw [e]
    have H := value_zero_eq_tailMap_prefix (fun _ => three) 1
    simpa [List.range_succ,List.range_zero,tailMap,show ((three.val : ℕ) : ℝ) = 3 by norm_num [show three.val = 3 by decide]] using H
  have yroot : y^2+3*y=1 := by
    have h := (eq_div_iff (by linarith : 3+y ≠ 0)).mp recurrence
    nlinarith only [h]
  have fact : (y-p)*(y+p+3)=0 := by nlinarith only [yroot,root_p]
  rcases mul_eq_zero.mp fact with h | h
  · exact sub_eq_zero.mp h
  · linarith [p_bounds.1]

def allThree : Label := ⟨[],[three]⟩
theorem allThree_val : val allThree = p := by
  unfold val
  have e : digit allThree = fun _ => three := by
    funext n
    simp [digit,allThree,Nat.mod_one]
  rw [e]
  exact all_three_value

def leftLimit : Label := prepend [one,two,one,two] allThree
def rightLimit : Label := prepend [one,three,one,one] allThree

/-- Actual ternary arms attain the algebraic central limit value.
The all-position upper bound is a separate obligation. -/
theorem fixed_height_realized :
    3 + val leftLimit + val rightLimit = (9812-53*Real.sqrt 13)/2133 := by
  rw [leftLimit,rightLimit,val_prepend,val_prepend,allThree_val]
  exact bridge_fixed_height

#print axioms fixed_height_realized
end Berstein.TernaryAnnulus
