import AdaptiveLiteralSteps

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 16000000

/-- Arithmetic guard for two observed prefixes. No restrictions are imposed
    on the residual tails beyond having digits 1, 2 or 3. -/
def finitePerronCheck (d : Nat) (l r : List Nat) (upper : ℚ) : Bool :=
  match prefixBounds l suffixBounds, prefixBounds r suffixBounds with
  | some a, some b => decide ((d : ℚ) + a.hi + b.hi ≤ upper)
  | _, _ => false

theorem observed_prefix_bounds {u : Nat → PartialQuotient} {w : List Nat}
    {out : QBounds} (hu : ∀ i, (u i).val ≤ 3)
    (hw : (List.range w.length).map (fun i => (u i).val) = w)
    (h : prefixBounds w suffixBounds = some out) : out.mem (value 0 u) := by
  rw [value_nat_prefix u w.length,hw]
  exact prefixBounds_sound (ternary_value_mem _ (fun n => hu (w.length+n))) h

theorem finitePerronCheck_sound {u v : Nat → PartialQuotient}
    {d : Nat} {l r : List Nat} {upper : ℚ}
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (hl : (List.range l.length).map (fun i => (u i).val) = l)
    (hr : (List.range r.length).map (fun i => (v i).val) = r)
    (h : finitePerronCheck d l r upper = true) :
    (d : ℝ) + value 0 u + value 0 v ≤ (upper : ℝ) := by
  cases hL : prefixBounds l suffixBounds with
  | none => simp [finitePerronCheck,hL] at h
  | some a =>
    cases hR : prefixBounds r suffixBounds with
    | none => simp [finitePerronCheck,hL,hR] at h
    | some b =>
      have hc : (d : ℚ) + a.hi + b.hi ≤ upper := by simpa [finitePerronCheck,hL,hR] using h
      have hc' : (d : ℝ) + (a.hi : ℝ) + (b.hi : ℝ) ≤ (upper : ℝ) := by exact_mod_cast hc
      have hA := (observed_prefix_bounds hu hl hL).2
      have hB := (observed_prefix_bounds hv hr hR).2
      linarith

def r7CounterPre : List Nat := List.replicate 12 2 ++ [3,3,1,1,1,3,1,2,1,3] ++ List.replicate 12 2
def r7Crossing : PeriodDigits := ⟨r7CounterPre,[2]⟩
def oldR7Upper : ℚ := 5098977320386654699534/12310020203299183845997

/-- Strict failure of the old upper on the real tail from the noncentral
    three at offset −18, without adding axioms about digit admissibility. -/
theorem r7_old_bound_refuted : (oldR7Upper : ℝ) < periodValue r7Crossing := by
  have h := periodBracket_sound (p := r7Crossing)
    (l := 22021019306719/53163443477014) (h := 415/1000) (by decide +kernel)
  apply lt_of_lt_of_le _ h.1
  norm_num [oldR7Upper]

theorem r7_old_window_reject :
    (match prefixBounds (r7CounterPre.take 16) suffixBounds with
      | none => false
      | some a => decide (a.hi ≤ oldR7Upper)) = false := by decide +kernel

theorem r7_corrected_window_accept :
    finitePerronCheck 3 (List.replicate 20 2) (r7CounterPre.take 20) (437/100) = true :=
  by decide +kernel

theorem r7_corrected_actual_point :
    (3:ℝ) + periodValue ⟨[],[2]⟩ + periodValue r7Crossing ≤ 437/100 := by
  simpa [periodValue] using finitePerronCheck_sound
    (u := periodStream ⟨[],[2]⟩) (v := periodStream r7Crossing)
    (d := 3) (l := List.replicate 20 2) (r := r7CounterPre.take 20) (upper := 437/100)
    (fun _ => ternaryDigit_le _) (fun _ => ternaryDigit_le _)
    (by decide +kernel) (by decide +kernel) r7_corrected_window_accept

#print axioms finitePerronCheck_sound
#print axioms r7_old_bound_refuted
#print axioms r7_old_window_reject
#print axioms r7_corrected_actual_point
end Berstein.AdaptiveQuarter
