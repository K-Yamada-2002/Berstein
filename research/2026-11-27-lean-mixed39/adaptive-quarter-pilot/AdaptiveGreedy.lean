import AdaptiveInfiniteTails

namespace Berstein.AdaptiveQuarter
open Berstein QBounds HallRay.ContinuedFraction

def shiftStream (u : ℕ → PartialQuotient) : ℕ → PartialQuotient := fun i => u (i+1)

theorem ternary_one_step (u : ℕ → PartialQuotient) :
    value 0 u = 1 / (value 0 (shiftStream u) + (u 0).val) := by
  have h := value_nat_prefix u 1
  change value 0 u = 1 / (value 0 (fun k => u (k+1)) + (u 0).val)
  simpa [Nat.add_comm, prefixValue] using h

theorem value_lt_digit_reversed {u v : ℕ → PartialQuotient}
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (h : (v 0).val < (u 0).val) :
    value 0 u < value 0 v := by
  rw [ternary_one_step u, ternary_one_step v]
  have ha := ternary_value_mem (shiftStream u) (fun _ => hu _)
  have hb := ternary_value_mem (shiftStream v) (fun _ => hv _)
  have hd : (v 0).val + 1 ≤ (u 0).val := h
  have hk : (↑(v 0).val : ℝ) + 1 ≤ (↑(u 0).val : ℝ) := by exact_mod_cast hd
  have hp : (1 : ℝ) ≤ (v 0).val := by exact_mod_cast (v 0).property
  have ha₁ : (1/4 : ℝ) ≤ value 0 (shiftStream u) := by simpa [suffixBounds] using ha.1
  have hb₂ : value 0 (shiftStream v) ≤ (4/5 : ℝ) := by simpa [suffixBounds] using hb.2
  have hb₁ : (1/4 : ℝ) ≤ value 0 (shiftStream v) := by simpa [suffixBounds] using hb.1
  exact one_div_lt_one_div_of_lt (by linarith) (by linarith)

structure GreedyPath (step : ℕ → ℕ → Option ℕ) (start : ℕ) (low : Bool)
    (u : ℕ → PartialQuotient) where
  state : ℕ → ℕ
  first : state 0 = start
  legal : ∀ i, step (state i) (u i).val = some (state (i+1))
  ternary : ∀ i, (u i).val ≤ 3
  greedy : ∀ i d t, 1 ≤ d → d ≤ 3 → step (state i) d = some t →
      if low == (i % 2 == 0) then d ≤ (u i).val else (u i).val ≤ d

theorem greedy_prefix_state {step : ℕ → ℕ → Option ℕ}
    {u v : ℕ → PartialQuotient} {s t : ℕ → ℕ}
    (hs : ∀ i, step (s i) (u i).val = some (s (i+1)))
    (ht : ∀ i, step (t i) (v i).val = some (t (i+1)))
    {n : ℕ} (h0 : s 0 = t 0) (hn : ∀ i < n, u i = v i) : s n = t n := by
  induction n with
  | zero => exact h0
  | succ n ih =>
    have h := hs n
    rw [ih (fun i hi => hn i (by omega)), hn n (by omega), ht n] at h
    exact (Option.some.inj h).symm

/-- At the first different digit, an even number of inverse-affine maps
    preserves order and an odd number reverses it. -/
theorem first_difference_lt {u v : ℕ → PartialQuotient}
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    {n : ℕ} (hp : ∀ i < n, u i = v i)
    (h : if n % 2 = 0 then (v n).val < (u n).val else (u n).val < (v n).val) :
    value 0 u < value 0 v := by
  induction n generalizing u v with
  | zero =>
    exact value_lt_digit_reversed hu hv (by simpa using h)
  | succ n ih =>
    have he : u 0 = v 0 := hp 0 (by omega)
    have hh : value 0 (shiftStream v) < value 0 (shiftStream u) := by
      apply ih (fun i => hv (i+1)) (fun i => hu (i+1))
      · intro i hi
        exact (hp (i+1) (by omega)).symm
      · change (if n % 2 = 0 then (u (n+1)).val < (v (n+1)).val else
          (v (n+1)).val < (u (n+1)).val)
        split <;> split at h <;> try omega <;> exact h
    rw [ternary_one_step u, ternary_one_step v, he]
    have hpos := (value_zero_mem_Icc (shiftStream v)).1
    have hplus : (0 : ℝ) < (v 0).val := by exact_mod_cast (v 0).property
    exact one_div_lt_one_div_of_lt (by linarith) (by linarith)

theorem greedy_is_extreme {step : ℕ → ℕ → Option ℕ}
    {start : ℕ} {low : Bool} {u : ℕ → PartialQuotient}
    (g : GreedyPath step start low u) (v : ℕ → PartialQuotient)
    (s : ℕ → ℕ) (h0 : s 0 = start)
    (hv : ∀ i, step (s i) (v i).val = some (s (i+1)))
    (h3 : ∀ i, (v i).val ≤ 3) :
    if low then value 0 u ≤ value 0 v else value 0 v ≤ value 0 u := by
  classical
  by_cases he : u = v
  · subst v
    cases low <;> simp
  have ex : ∃ n, u n ≠ v n := by
    by_contra! h
    exact he (funext h)
  let n := Nat.find ex
  have hn : u n ≠ v n := Nat.find_spec ex
  have hp : ∀ i < n, u i = v i := fun i hi => not_ne_iff.mp (Nat.find_min ex hi)
  have hd : g.state n = s n := greedy_prefix_state g.legal hv (g.first.trans h0.symm) hp
  have hg := g.greedy n (v n).val _ (v n).property (h3 n) (by rw [hd]; exact hv n)
  have hvne : (u n).val ≠ (v n).val := fun h => hn (Subtype.ext h)
  cases low with
  | false =>
    simp only [Bool.false_eq_true, if_false]
    apply le_of_lt (first_difference_lt h3 g.ternary (fun i hi => (hp i hi).symm) ?_)
    by_cases he : n % 2 = 0
    · have hcond : (false == (n % 2 == 0)) = false := by simp [he]
      simp only [hcond, Bool.false_eq_true, if_false] at hg
      simpa [he] using lt_of_le_of_ne hg hvne
    · have hcond : (false == (n % 2 == 0)) = true := by simp [he]
      simp only [hcond, if_true] at hg
      simpa [he] using lt_of_le_of_ne hg (Ne.symm hvne)
  | true =>
    simp only [if_true]
    apply le_of_lt (first_difference_lt g.ternary h3 hp ?_)
    by_cases he : n % 2 = 0
    · have hcond : (true == (n % 2 == 0)) = true := by simp [he]
      simp only [hcond, if_true] at hg
      simpa [he] using lt_of_le_of_ne hg (Ne.symm hvne)
    · have hcond : (true == (n % 2 == 0)) = false := by simp [he]
      simp only [hcond, Bool.false_eq_true, if_false] at hg
      simpa [he] using lt_of_le_of_ne hg hvne

#print axioms first_difference_lt
#print axioms greedy_is_extreme
end Berstein.AdaptiveQuarter
