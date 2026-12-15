import AdaptiveChartLabels

namespace Berstein.AdaptiveQuarter
open Berstein QBounds

set_option maxRecDepth 40000
set_option maxHeartbeats 8000000

/-- Interval evaluator for physical fractional continued fractions. No
    positivity is assumed for an arbitrary donated certificate. -/
def prefixBounds : List Nat → QBounds → Option QBounds
  | [], b => some b
  | d :: ds, b => do
    let rest ← prefixBounds ds b
    if 0 < rest.lo + (d : ℚ) then
      some (shapeImage d rest)
    else none

noncomputable def prefixValue : List Nat → ℝ → ℝ
  | [], x => x
  | d :: ds, x => 1 / (prefixValue ds x + d)

theorem prefixBounds_sound {ds : List Nat} {b out : QBounds} {x : ℝ}
    (hb : b.mem x) (h : prefixBounds ds b = some out) :
    out.mem (prefixValue ds x) := by
  induction ds generalizing out with
  | nil =>
    injection h with he
    simpa only [prefixValue, ← he] using hb
  | cons d ds ih =>
    cases hh : prefixBounds ds b with
    | none =>
      simp [prefixBounds, hh] at h
    | some rest =>
      by_cases hp : 0 < rest.lo + (d : ℚ)
      · have he : shapeImage d rest = out := by simpa [prefixBounds, hh, hp] using h
        rw [← he, prefixValue]
        exact shapeImage_sound (ih hh) hp
      · simp [prefixBounds, hh, hp] at h

structure PeriodDigits where
  pre : List Nat
  period : List Nat
  deriving Repr

def tailDigits : Nat → Option PeriodDigits
  | 0 => some { pre := [], period := [3, 1, 2, 1, 3, 1, 1, 1, 1, 1] }
  | 1 => some { pre := [], period := [1, 3, 1, 2, 1, 3, 1, 1, 1, 1] }
  | 2 => some { pre := [], period := [1, 1, 3, 1, 2, 1, 3, 1, 1, 1] }
  | 4 => some { pre := [], period := [2, 3, 1, 3] }
  | 7 => some { pre := [1], period := [2, 3, 1, 3] }
  | 8 => some { pre := [], period := [1, 2, 1, 3, 1, 1, 1, 1, 1, 3] }
  | 9 => some { pre := [1, 3], period := [3, 1, 3, 2] }
  | 11 => some { pre := [2], period := [2, 3, 1, 3] }
  | 12 => some { pre := [2, 2, 1, 3, 1, 1, 1, 3, 1, 2], period := [2, 3, 1, 3] }
  | 13 => some { pre := [2, 3], period := [3, 1, 3, 2] }
  | 26 => some { pre := [1, 3], period := [1, 1, 3, 1, 2, 1, 3, 1, 1, 1] }
  | 34 => some { pre := [2, 2], period := [1, 1, 3, 1, 2, 1, 3, 1, 1, 1] }
  | 76 => some { pre := [1, 3, 1, 1, 1, 3, 1, 2], period := [2, 3, 1, 3] }
  | _ => none

def tailWord (p : PeriodDigits) : List Nat :=
  (p.pre ++ (List.replicate 52 p.period).flatten).take 52

def suffixBounds : QBounds := ⟨1 / 4, 4 / 5⟩

def tailCheck (i : Nat) : Bool :=
  match tailDigits i with
  | none => decide (subBox ⟨0, 1⟩ (sampleTails i))
  | some p =>
      match prefixBounds (tailWord p) suffixBounds with
      | none => false
      | some out => decide (subBox out (sampleTails i))

theorem tailChecks : ∀ i, tailCheck i = true
  | 0 => by decide +kernel
  | 1 => by decide +kernel
  | 2 => by decide +kernel
  | 4 => by decide +kernel
  | 7 => by decide +kernel
  | 8 => by decide +kernel
  | 9 => by decide +kernel
  | 11 => by decide +kernel
  | 12 => by decide +kernel
  | 13 => by decide +kernel
  | 26 => by decide +kernel
  | 34 => by decide +kernel
  | 76 => by decide +kernel
  | i + 77 => rfl
  | 3 => by decide +kernel
  | 5 => by decide +kernel
  | 6 => by decide +kernel
  | 10 => by decide +kernel
  | 14 => by decide +kernel
  | 15 => by decide +kernel
  | 16 => by decide +kernel
  | 17 => by decide +kernel
  | 18 => by decide +kernel
  | 19 => by decide +kernel
  | 20 => by decide +kernel
  | 21 => by decide +kernel
  | 22 => by decide +kernel
  | 23 => by decide +kernel
  | 24 => by decide +kernel
  | 25 => by decide +kernel
  | 27 => by decide +kernel
  | 28 => by decide +kernel
  | 29 => by decide +kernel
  | 30 => by decide +kernel
  | 31 => by decide +kernel
  | 32 => by decide +kernel
  | 33 => by decide +kernel
  | 35 => by decide +kernel
  | 36 => by decide +kernel
  | 37 => by decide +kernel
  | 38 => by decide +kernel
  | 39 => by decide +kernel
  | 40 => by decide +kernel
  | 41 => by decide +kernel
  | 42 => by decide +kernel
  | 43 => by decide +kernel
  | 44 => by decide +kernel
  | 45 => by decide +kernel
  | 46 => by decide +kernel
  | 47 => by decide +kernel
  | 48 => by decide +kernel
  | 49 => by decide +kernel
  | 50 => by decide +kernel
  | 51 => by decide +kernel
  | 52 => by decide +kernel
  | 53 => by decide +kernel
  | 54 => by decide +kernel
  | 55 => by decide +kernel
  | 56 => by decide +kernel
  | 57 => by decide +kernel
  | 58 => by decide +kernel
  | 59 => by decide +kernel
  | 60 => by decide +kernel
  | 61 => by decide +kernel
  | 62 => by decide +kernel
  | 63 => by decide +kernel
  | 64 => by decide +kernel
  | 65 => by decide +kernel
  | 66 => by decide +kernel
  | 67 => by decide +kernel
  | 68 => by decide +kernel
  | 69 => by decide +kernel
  | 70 => by decide +kernel
  | 71 => by decide +kernel
  | 72 => by decide +kernel
  | 73 => by decide +kernel
  | 74 => by decide +kernel
  | 75 => by decide +kernel

def tailConforms (i : Nat) (x : ℝ) : Prop :=
  match tailDigits i with
  | none => (⟨0, 1⟩ : QBounds).mem x
  | some p => ∃ r, suffixBounds.mem r ∧ x = prefixValue (tailWord p) r

theorem sample_tail_of_prefix {i : Nat} {x : ℝ} (h : tailConforms i x) :
    (sampleTails i).mem x := by
  have ck := tailChecks i
  cases hp : tailDigits i with
  | none =>
    simp only [tailConforms, hp] at h
    simp only [tailCheck, hp] at ck
    exact subBox_sound (of_decide_eq_true ck) h
  | some p =>
    simp only [tailConforms, hp] at h
    obtain ⟨r, hr, rfl⟩ := h
    cases he : prefixBounds (tailWord p) suffixBounds with
    | none => simp [tailCheck, hp, he] at ck
    | some out =>
      simp only [tailCheck, hp, he] at ck
      exact subBox_sound (of_decide_eq_true ck) (prefixBounds_sound hr he)

-- Shift the first digit of one of the 13 positive cases; reject the old bound.
theorem wrong_period_reject :
    (match prefixBounds (3 :: (tailWord ⟨[], [3,1,2,1,3,1,1,1,1,1]⟩).drop 2)
      suffixBounds with
     | none => false
     | some out => decide (subBox out (sampleTails 0))) = false := by
  decide +kernel

#print axioms sample_tail_of_prefix
#print axioms wrong_period_reject

theorem sample_state0_with_chart_tails {ratio z leftShape rightShape : ℝ}
    (hr : ratio ∈ Set.Icc (rho ^ (-408 : ℤ)) (rho ^ (-404 : ℤ)))
    {ls rs : Nat} {lx rx : ℝ}
    (hl0 : (exactShapes ls).mem lx) (hr0 : (exactShapes rs).mem rx)
    (hl : ChartPath shapeEdges ls lx 0 leftShape)
    (hh : ChartPath shapeEdges rs rx 0 rightShape)
    {X Y : Nat → ℝ}
    (hX : ∀ i, tailConforms i (X i))
    (hY : ∀ i, tailConforms i (Y i))
    (dx dy' : Hop → ℝ)
    (hd : ∀ p ∈ samples, ∀ h ∈ p.hops,
      dx h ∈ Set.Icc (dy h.xL : ℝ) (dy h.xU : ℝ) ∧
      dy' h ∈ Set.Icc (dy h.yL : ℝ) (dy h.yU : ℝ))
    (hz : z ∈ Set.Icc
      (evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y) 0 0 28)
      (evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y) 0 0 29)) :
    let eval := evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y)
    ∃ p ∈ samples, ∃ h ∈ p.hops,
      z ∈ Set.Icc (eval h.lm h.rm h.first) (eval h.lm h.rm h.stop) ∧
      ∃ i : ℕ, ∃ hi : i < h.masks.length,
        ratio * (dy' h / dx h) ∈
          Set.Icc (rho ^ (4*(h.a+i))) (rho ^ (4*(h.a+i+1))) ∧
        ∀ j : ℕ, h.first ≤ j → j < h.stop →
          (h.masks.get ⟨i, hi⟩).testBit j = true := by
  exact sample_state0 hr (exact_chart_state0 hl0 hl) (exact_chart_state0 hr0 hh)
    (fun i => sample_tail_of_prefix (hX i)) (fun i => sample_tail_of_prefix (hY i))
    dx dy' hd hz
 
#print axioms sample_state0_with_chart_tails

end Berstein.AdaptiveQuarter
