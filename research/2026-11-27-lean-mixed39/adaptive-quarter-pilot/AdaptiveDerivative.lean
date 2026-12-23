import AdaptiveTailPrefix
import Berstein.FractionalLinear

namespace Berstein.AdaptiveQuarter
open Berstein QBounds FractionalLinear
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

structure DerivMove where
  a : Nat
  b : Nat
  c : Nat
  d : Nat
  child : PeriodDigits

def derivMove : Nat → Option DerivMove
  | 0 => some ⟨1, 0, 0, 1, { pre := [], period := [3, 1, 2, 1, 3, 1, 1, 1, 1, 1] }⟩
  | 1 => some ⟨0, 1, 1, 1, { pre := [], period := [1, 3, 1, 2, 1, 3, 1, 1, 1, 1] }⟩
  | 5 => some ⟨1, 2, 1, 3, { pre := [], period := [3, 1, 3, 2] }⟩
  | 6 => some ⟨1, 3, 1, 4, { pre := [], period := [3, 1, 3, 2] }⟩
  | 8 => some ⟨1, 2, 2, 5, { pre := [], period := [3, 1, 3, 2] }⟩
  | 9 => some ⟨1, 3, 2, 7, { pre := [], period := [3, 1, 3, 2] }⟩
  | 25 => some ⟨2, 3, 5, 7, { pre := [], period := [1, 3, 1, 2, 1, 3, 1, 1, 1, 1] }⟩
  | 58 => some ⟨4, 7, 5, 9, { pre := [], period := [3, 1, 2, 1, 3, 1, 1, 1, 1, 1] }⟩
  | _ => none

noncomputable def normalizedDerivative (m : DerivMove) (r x y : ℝ) : ℝ :=
  ((1+x*r)/(m.c*y+m.d+(m.a*y+m.b)*r))^2

def numBox (r : ℚ) (x : QBounds) : QBounds :=
  (point 1).add (x.mul (point r))

def denBox (m : DerivMove) (r : ℚ) (y : QBounds) : QBounds :=
  (((point m.c).mul y).add (point m.d)).add
    ((((point m.a).mul y).add (point m.b)).mul (point r))

def sqAt (m : DerivMove) (r : ℚ) (x y : QBounds) : QBounds :=
  let f := (numBox r x).divPos (denBox m r y)
  f.mul f

theorem sqAt_sound {m : DerivMove} {r : ℚ} {A Y : QBounds} {x y : ℝ}
    (hx : A.mem x) (hy : Y.mem y) (hp : 0 < (denBox m r Y).lo) :
    (sqAt m r A Y).mem (normalizedDerivative m r x y) := by
  have nr : (numBox r A).mem (1+x*r) :=
    add_sound _ _ _ _ (by simpa using point_sound 1) (mul_sound _ _ _ _ hx (point_sound r))
  have dr : (denBox m r Y).mem (m.c*y+m.d+(m.a*y+m.b)*r) := by
    unfold denBox
    apply add_sound
    · simpa using add_sound _ _ _ _
        (mul_sound _ _ _ _ (point_sound (m.c : ℚ)) hy) (point_sound (m.d : ℚ))
    · simpa using mul_sound _ _ _ _
        (add_sound _ _ _ _ (mul_sound _ _ _ _ (point_sound (m.a : ℚ)) hy)
          (point_sound (m.b : ℚ))) (point_sound r)
  have hv := divPos_sound _ _ _ _ nr dr hp
  simpa only [sqAt, normalizedDerivative, pow_two] using mul_sound _ _ _ _ hv hv

def derivativeCheck (m : DerivMove) (R A Y goal : QBounds) : Bool :=
  decide (0 ≤ R.lo ∧ 0 ≤ A.lo ∧ 0 ≤ Y.lo ∧ 0 < m.d ∧
    0 < (denBox m R.lo Y).lo ∧ 0 < (denBox m R.hi Y).lo ∧
    subBox (sqAt m R.lo A Y) goal ∧ subBox (sqAt m R.hi A Y) goal)

theorem derivativeCheck_sound {m : DerivMove} {R A Y goal : QBounds}
    (ck : derivativeCheck m R A Y goal = true) {r x y : ℝ}
    (hr : R.mem r) (hx : A.mem x) (hy : Y.mem y) :
    goal.mem (normalizedDerivative m r x y) := by
  obtain ⟨hr0, hx0, hy0, hd, hp, hq, hl, hh⟩ := of_decide_eq_true ck
  have hR : (0 : ℝ) ≤ R.lo := by exact_mod_cast hr0
  have hA : (0 : ℝ) ≤ A.lo := by exact_mod_cast hx0
  have hY : (0 : ℝ) ≤ Y.lo := by exact_mod_cast hy0
  have hD : (0 : ℝ) < m.d := by exact_mod_cast hd
  have h1 := subBox_sound hl (sqAt_sound hx hy hp)
  have h2 := subBox_sound hh (sqAt_sound hx hy hq)
  have ha : 0 ≤ x := hA.trans hx.1
  have hb : 0 ≤ y := hY.trans hy.1
  have c0 : 0 ≤ (m.c : ℝ) := Nat.cast_nonneg _
  have a0 : 0 ≤ (m.a : ℝ) := Nat.cast_nonneg _
  have b0 : 0 ≤ (m.b : ℝ) := Nat.cast_nonneg _
  have dd (t : ℝ) (ht : 0 ≤ t) : 0 < m.c*y+m.d+(m.a*y+m.b)*t :=
    add_pos_of_pos_of_nonneg (add_pos_of_nonneg_of_pos (mul_nonneg c0 hb) hD)
      (mul_nonneg (add_nonneg (mul_nonneg a0 hb) b0) ht)
  exact square_fractional_enclosure hr (dd _ hR) (dd _ (hR.trans (hr.1.trans hr.2)))
    (dd _ (hR.trans hr.1))
    (by nlinarith [mul_nonneg ha hR])
    (by nlinarith [mul_nonneg ha (hR.trans (hr.1.trans hr.2))]) h1 h2

def chartDerivativeCheck (i : Nat) (lo hi : ℤ) : Bool :=
  if i = 0 then decide (subBox (point 1) ⟨dy lo, dy hi⟩) else
  match derivMove i with
  | none => false
  | some m =>
    match prefixBounds (tailWord m.child) suffixBounds with
    | none => false
    | some b => derivativeCheck m (exactShapes 0) (sampleTails 0) b ⟨dy lo, dy hi⟩

def Hop.derivsChecked (h : Hop) : Bool :=
  chartDerivativeCheck h.lm h.xL h.xU && chartDerivativeCheck h.rm h.yL h.yU


theorem sample_derivs_checked : samples.all (fun p => p.hops.all Hop.derivsChecked) = true := by
  decide +kernel

noncomputable def movedDerivative (i : Nat) (r x : ℝ) (child : Nat → ℝ) : ℝ :=
  if i = 0 then 1 else
  match derivMove i with
  | none => 0
  | some m => normalizedDerivative m r x (child i)

def childConforms (i : Nat) (x : ℝ) : Prop :=
  match derivMove i with
  | none => False
  | some m => ∃ r, suffixBounds.mem r ∧ x = prefixValue (tailWord m.child) r

theorem chartDerivative_sound {i : Nat} {lo hi : ℤ}
    (ck : chartDerivativeCheck i lo hi = true)
    {r x : ℝ} {Y : Nat → ℝ} (hr : (exactShapes 0).mem r)
    (hx : (sampleTails 0).mem x) (hy : childConforms i (Y i)) :
    (⟨dy lo, dy hi⟩ : QBounds).mem (movedDerivative i r x Y) := by
  by_cases hi0 : i = 0
  · simp only [chartDerivativeCheck, hi0, if_pos] at ck
    simp only [movedDerivative, hi0, if_pos]
    exact subBox_sound (of_decide_eq_true ck) (by simpa using point_sound 1)
  cases hm : derivMove i with
  | none => simp [chartDerivativeCheck, hi0, hm] at ck
  | some m =>
    simp only [childConforms, hm] at hy
    obtain ⟨z, hz, heq⟩ := hy
    cases ht : prefixBounds (tailWord m.child) suffixBounds with
    | none => simp [chartDerivativeCheck, hi0, hm, ht] at ck
    | some b =>
      simp only [chartDerivativeCheck, hi0, hm, ht] at ck
      simp only [movedDerivative, hi0, hm, heq]
      exact derivativeCheck_sound ck hr hx (prefixBounds_sound hz ht)

theorem badDerivative_reject :
    chartDerivativeCheck 8 7956392234666 7956392234666 = false := by decide +kernel

#print axioms sample_derivs_checked
#print axioms chartDerivative_sound
#print axioms badDerivative_reject

end Berstein.AdaptiveQuarter
