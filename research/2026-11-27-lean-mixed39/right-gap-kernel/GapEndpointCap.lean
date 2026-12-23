import GapEndpointSplice

namespace Berstein.GapEndpointSplice
open GapWindows GapExclusion

def cap : ℚ := 4520781 / 10^6

variable (a : Bool)

noncomputable abbrev target := valueAt (endpoint a)

theorem cap_check :
    (List.range ((endpoint a).left.stem.length+16+(endpoint a).left.cycle.length)).all
      (fun n => decide ((bounds (near (endpoint a) (Int.negSucc n)) 16).hi ≤ cap)) = true ∧
    (List.range ((endpoint a).right.stem.length+16+(endpoint a).right.cycle.length)).all
      (fun n => decide ((bounds (near (endpoint a) (Int.ofNat (n+1))) 16).hi ≤ cap)) = true := by
  cases a <;> decide +kernel

theorem left_cap (n : ℕ) :
    (bounds (near (endpoint a) (Int.negSucc n)) 16).hi ≤ cap := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    have hp : (endpoint a).left.cycle.length = 12 := by cases a <;> decide +kernel
    by_cases hn : n < (endpoint a).left.stem.length+16+(endpoint a).left.cycle.length
    · exact of_decide_eq_true (List.all_eq_true.mp (cap_check a).1 n (List.mem_range.mpr hn))
    · let k := n-(endpoint a).left.cycle.length
      have hk : k+(endpoint a).left.cycle.length = n := by dsimp [k]; omega
      rw [← hk, near_left_period (endpoint a) k (by dsimp [k]; omega)]
      exact ih k (by dsimp [k]; omega)

theorem right_cap (n : ℕ) :
    (bounds (near (endpoint a) (Int.ofNat (n+1))) 16).hi ≤ cap := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    have hp : (endpoint a).right.cycle.length = 12 := by cases a <;> decide +kernel
    by_cases hn : n < (endpoint a).right.stem.length+16+(endpoint a).right.cycle.length
    · exact of_decide_eq_true (List.all_eq_true.mp (cap_check a).2 n (List.mem_range.mpr hn))
    · let k := n-(endpoint a).right.cycle.length
      have hk : k+(endpoint a).right.cycle.length = n := by dsimp [k]; omega
      rw [← hk, near_right_period (endpoint a) k (by dsimp [k]; omega)]
      exact ih k (by dsimp [k]; omega)

theorem offcenter_cap (z : ℤ) (hz : z ≠ 0) : localValue (B a) z ≤ (cap : ℝ) := by
  have h := (near_sound (endpoint_in a) z).2
  apply h.trans
  cases z with
  | negSucc n => exact_mod_cast left_cap a n
  | ofNat n =>
    cases n with
    | zero => exact False.elim (hz rfl)
    | succ n => exact_mod_cast right_cap a n

theorem cap_margin : (cap : ℝ) + 2/4^(20/2 : ℕ) < target a := by
  refine lt_of_lt_of_le ?_ (entryBounds_sound (checks_of_mem (endpoint_in a)).1
    (checks_of_mem (endpoint_in a)).2).1
  have h : cap + 2/4^(20/2 : ℕ) < (entryBounds (endpoint a)).lo := by cases a <;> decide +kernel
  have hR : ((cap + 2/4^(20/2 : ℕ) : ℚ) : ℝ) < (entryBounds (endpoint a)).lo := Rat.cast_lt.mpr h
  simpa only [Rat.cast_add, Rat.cast_div, Rat.cast_pow, Rat.cast_ofNat] using hR

#print axioms offcenter_cap
end Berstein.GapEndpointSplice
