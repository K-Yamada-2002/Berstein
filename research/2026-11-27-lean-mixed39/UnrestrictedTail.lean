import Berstein.CFInvariant
import Berstein.CFPrefixBounds

/-! A finite guard needs no language assumption beyond the observed window.
The unrestricted enclosure below is a one-state invariant, applied to the
existing convergent-limit definition of a continued fraction.

This is a local soundness lemma and an R7 regression, not an all-position
enumerator, language/seam proof, successor closure, or spectral inclusion.
The released guard uses the wider box [1/4,4/5]; the tighter interval
[5/19,19/24] is a separate enclosure, not a change to the released replay.

Reproduce against the pinned upstream Lean project (3d149dc34f94,
Lean 4.32.1, Mathlib 520045ab14e2): build Berstein.CFInvariant and
Berstein.CFPrefixBounds; then run lake env lean -DautoImplicit=false
on this file. The narrow-import overlay from verify-semantic.sh also works
when the same two upstream modules and their dependencies are built there.
-/
namespace Berstein.UnrestrictedTail
open HallRay.ContinuedFraction

theorem ternaryTail_mem (digits : ℕ → PartialQuotient)
    (hd : ∀ i, (digits i).val ≤ 3) :
    value 0 digits ∈ Set.Icc (5 / 19 : ℝ) (19 / 24) := by
  refine CFInvariant.value_mem (State := Unit) (fun _ ↦ 5 / 19) (fun _ ↦ 19 / 24)
    (fun _ a _ ↦ a.val ≤ 3) (by intro; norm_num) (by intro; norm_num)
    (by intro; norm_num) ?_ (fun _ ↦ ()) digits (fun n ↦ hd n)
  intro s a t ha x hx
  have ha₁ := one_le_partialQuotient a
  have ha₃ : (a.val : ℝ) ≤ 3 := by exact_mod_cast ha
  have hx₁ : 5 / 19 ≤ x := hx.1
  have hx₂ : x ≤ 19 / 24 := hx.2
  have hp : 0 < (a.val : ℝ) + x := by linarith
  constructor
  · apply (le_div_iff₀ hp).2
    linarith
  · apply (div_le_iff₀ hp).2
    linarith

theorem observedWindow_mem (digits : ℕ → PartialQuotient)
    (hd : ∀ i, (digits i).val ≤ 3) (n : ℕ) :
    let w := (List.range n).map digits
    value 0 digits ∈ Set.uIcc (tailMap w (5 / 19)) (tailMap w (19 / 24)) := by
  dsimp only
  rw [value_zero_eq_tailMap_prefix digits n]
  apply tailMap_mem_uIcc (by norm_num) (by norm_num) (by norm_num)
  exact ternaryTail_mem (fun k ↦ digits (n + k)) (fun k ↦ hd (n + k))

theorem twoObservedWindows_le (left right : ℕ → PartialQuotient)
    (hl : ∀ i, (left i).val ≤ 3) (hr : ∀ i, (right i).val ≤ 3)
    (nl nr : ℕ) (center cap : ℝ)
    (hcheck :
      let L := (List.range nl).map left
      let R := (List.range nr).map right
      center + max (tailMap L (5 / 19)) (tailMap L (19 / 24)) +
        max (tailMap R (5 / 19)) (tailMap R (19 / 24)) ≤ cap) :
    center + value 0 left + value 0 right ≤ cap := by
  have hL := (observedWindow_mem left hl nl).2
  have hR := (observedWindow_mem right hr nr).2
  exact (add_le_add (add_le_add_right hL _) hR).trans hcheck

/-- The literal radius-20 replay uses this wider enclosure. -/
theorem observedWindow_release_mem (digits : ℕ → PartialQuotient)
    (hd : ∀ i, (digits i).val ≤ 3) (n : ℕ) :
    let w := (List.range n).map digits
    value 0 digits ∈ Set.uIcc (tailMap w (1 / 4)) (tailMap w (4 / 5)) := by
  dsimp only
  rw [value_zero_eq_tailMap_prefix digits n]
  apply tailMap_mem_uIcc (by norm_num) (by norm_num) (by norm_num)
  have h := ternaryTail_mem (fun k ↦ digits (n + k)) (fun k ↦ hd (n + k))
  exact ⟨(by norm_num : (1 / 4 : ℝ) ≤ 5 / 19).trans h.1,
    h.2.trans (by norm_num)⟩

def releaseBox : QBounds := ⟨1 / 4, 4 / 5⟩

theorem release_enclose_sound (digits : ℕ → PartialQuotient)
    (hd : ∀ i, (digits i).val ≤ 3) (n : ℕ) :
    (CFPrefixBounds.enclose ((List.range n).map digits) releaseBox).mem (value 0 digits) := by
  apply CFPrefixBounds.value_sound digits n releaseBox (by norm_num [releaseBox])
  have h := ternaryTail_mem (fun k ↦ digits (n + k)) (fun k ↦ hd (n + k))
  exact ⟨(by norm_num [releaseBox] : (releaseBox.lo : ℝ) ≤ 5 / 19).trans h.1,
    h.2.trans (by norm_num [releaseBox])⟩

def checkBox (left right : Word) (center cap : ℚ) : Bool :=
  decide (center + (CFPrefixBounds.enclose left releaseBox).hi +
    (CFPrefixBounds.enclose right releaseBox).hi ≤ cap)

theorem checkBox_sound (left right : ℕ → PartialQuotient)
    (hl : ∀ i, (left i).val ≤ 3) (hr : ∀ i, (right i).val ≤ 3)
    (nl nr : ℕ) (center cap : ℚ)
    (h : checkBox ((List.range nl).map left) ((List.range nr).map right) center cap = true) :
    (center : ℝ) + value 0 left + value 0 right ≤ (cap : ℝ) := by
  have hL := (release_enclose_sound left hl nl).2
  have hR := (release_enclose_sound right hr nr).2
  simp only [checkBox, decide_eq_true_eq] at h
  have h' : ((center + (CFPrefixBounds.enclose ((List.range nl).map left) releaseBox).hi +
    (CFPrefixBounds.enclose ((List.range nr).map right) releaseBox).hi : ℚ) : ℝ) ≤ (cap : ℝ) := by
      exact_mod_cast h
  push_cast at h'
  exact (add_le_add (add_le_add_right hL _) hR).trans h'

private def d1 : PartialQuotient := ⟨1, by decide⟩
private def d2 : PartialQuotient := ⟨2, by decide⟩
private def d3 : PartialQuotient := ⟨3, by decide⟩
private theorem castD1 : (d1.val : ℝ) = 1 := by change ((1 : ℕ) : ℝ) = 1; norm_num
private theorem castD2 : (d2.val : ℝ) = 2 := by change ((2 : ℕ) : ℝ) = 2; norm_num
private theorem castD3 : (d3.val : ℝ) = 3 := by change ((3 : ℕ) : ℝ) = 3; norm_num
private def crossingPrefix : Word :=
  List.replicate 12 d2 ++ [d3, d3, d1, d1, d1, d3, d1, d2, d1, d3] ++
  List.replicate 12 d2

/-- The old R7 forever-legal upper bound is already too small for this
crossing prefix with *any* residual fractional tail in [0,1].
This checks the arithmetic counterexample, not admissibility of glued arms. -/
theorem r7_crossing_exceeds_old {x : ℝ} (hx : x ∈ Set.Icc 0 1) :
    (5098977320386654699534 / 12310020203299183845997 : ℝ) <
      tailMap crossingPrefix x := by
  have h := (tailMap_mem_uIcc (w := crossingPrefix) (by norm_num)
    (by norm_num : (0 : ℝ) ≤ 1) (by norm_num) hx).1
  apply lt_of_lt_of_le _ h
  apply lt_min
  all_goals norm_num [crossingPrefix, castD1, castD2, castD3, List.replicate_succ]

private def r7Left20 : Word := List.replicate 20 d2
private def r7Right20 : Word :=
  List.replicate 12 d2 ++ [d3, d3, d1, d1, d1, d3, d1, d2]

/-- A concrete radius-20 window from the crossing example passes the corrected
rational local check. This is one window, not a replay of the full R7 guard. -/
theorem r7_example_checked : checkBox r7Left20 r7Right20 3 (4373476835167 / 10^12) = true := by
  decide +kernel

theorem r7_example_rejects_too_low :
    checkBox r7Left20 r7Right20 3 (19 / 5) = false := by
  decide +kernel

#print axioms Berstein.UnrestrictedTail.checkBox_sound
#print axioms Berstein.UnrestrictedTail.r7_example_checked
#print axioms Berstein.UnrestrictedTail.r7_example_rejects_too_low
#print axioms Berstein.UnrestrictedTail.twoObservedWindows_le
#print axioms Berstein.UnrestrictedTail.observedWindow_release_mem
#print axioms Berstein.UnrestrictedTail.r7_crossing_exceeds_old
end Berstein.UnrestrictedTail
