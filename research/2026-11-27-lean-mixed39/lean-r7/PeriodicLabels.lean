import DirectChart
import Berstein.CFInvariant
import UnrestrictedTail

/-! Language-independent finite witnesses for eventually periodic anchor
labels. A label denotes an actual continued fraction, not the center of its
rational enclosure. Equality of labels can be checked as equality of digit
streams without comparing rounded values. -/
namespace Berstein.PeriodicLabels
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.CFPrefixBounds
open Berstein.UnrestrictedTail

structure Label where
  pre : Word
  per : Word
  deriving Inhabited

def digit (a : Label) (n : ℕ) : PartialQuotient :=
  if n < a.pre.length then a.pre[n]?.getD one
  else a.per[(n-a.pre.length)%a.per.length]?.getD one

noncomputable def val (a : Label) : ℝ := value 0 (digit a)

theorem val_unit (a : Label) : val a ∈ Set.Icc (0 : ℝ) 1 :=
  value_zero_mem_Icc _

theorem digit_ternary (a : Label)
    (ha : ∀ d ∈ a.pre, d.val ≤ 3) (hb : ∀ d ∈ a.per, d.val ≤ 3) (k : ℕ) :
    (digit a k).val ≤ 3 := by
  unfold digit
  split <;> rename_i h
  · rw [List.getElem?_eq_getElem h]
    simpa using ha a.pre[k] (List.getElem_mem h)
  · by_cases hk : (k-a.pre.length)%a.per.length < a.per.length
    · rw [List.getElem?_eq_getElem hk]
      simpa using hb _ (List.getElem_mem hk)
    · rw [List.getElem?_eq_none (Nat.le_of_not_gt hk)]
      decide

def prepend (w : Word) (a : Label) : Label := ⟨w ++ a.pre,a.per⟩

theorem prepend_take (w : Word) (a : Label) :
    pref (digit (prepend w a)) w.length = w := by
  apply List.ext_getElem (by simp)
  intro i hi h
  have hu : i < w.length + a.pre.length := by omega
  simp [pref,digit,prepend,hu,List.getElem_append_left h]

theorem prepend_shift (w : Word) (a : Label) (n : ℕ) :
    digit (prepend w a) (w.length+n) = digit a n := by
  by_cases h : n < a.pre.length
  · simp [digit, prepend,h]
  · have e : w.length + n - (w.length+a.pre.length) = n-a.pre.length := by omega
    simp [digit,prepend,h,e]

theorem val_prepend (w : Word) (a : Label) : val (prepend w a) = tailMap w (val a) := by
  unfold val
  rw [value_zero_eq_tailMap_prefix _ w.length]
  change tailMap (pref _ _) (value 0 _) = _
  rw [prepend_take]
  have eq : (fun n => digit (prepend w a) (w.length+n)) = digit a := by
    funext n; exact prepend_shift w a n
  rw [eq]

def compareN (a b : Label) : Nat := max a.pre.length b.pre.length

def comparePeriod (a b : Label) : Nat := a.per.length*b.per.length

def equalDigits (a b : Label) : Bool :=
  decide (0 < comparePeriod a b) &&
  (List.range (compareN a b+comparePeriod a b)).all (fun i => digit a i == digit b i)

theorem eventualDigit (a : Label) (k s period : Nat)
    (h : a.pre.length ≤ s) (hk : s ≤ k)
    (hp : a.per.length ∣ period) :
    digit a k = digit a (s + (k-s)%period) := by
  have hn : ¬ k < a.pre.length := by omega
  have hh : ¬ s + (k-s)%period < a.pre.length := by omega
  have q : k - a.pre.length = (s-a.pre.length)+(k-s) := by omega
  have r : s + (k-s)%period - a.pre.length = (s-a.pre.length)+(k-s)%period := by omega
  simp only [digit,hn,hh,if_false,q,r]
  have hm : ((k-s)%period)%a.per.length = (k-s)%a.per.length := Nat.mod_mod_of_dvd _ hp
  rw [Nat.add_mod (s-a.pre.length) (k-s), Nat.add_mod (s-a.pre.length) ((k-s)%period),hm]

theorem equalDigits_sound (a b : Label) (h : equalDigits a b = true) :
    digit a = digit b := by
  obtain ⟨hp,hd⟩ := Bool.and_eq_true_iff.mp h
  have hp' : 0 < comparePeriod a b := of_decide_eq_true hp
  funext i
  by_cases hi : i < compareN a b + comparePeriod a b
  · exact beq_iff_eq.mp (List.all_eq_true.mp hd i (List.mem_range.mpr hi))
  · have hs : compareN a b ≤ i := by omega
    rw [eventualDigit a i (compareN a b) (comparePeriod a b) (le_max_left _ _) hs
          (Nat.dvd_mul_right _ _),
      eventualDigit b i (compareN a b) (comparePeriod a b) (le_max_right _ _) hs
          (Nat.dvd_mul_left _ _)]
    exact beq_iff_eq.mp (List.all_eq_true.mp hd _ (List.mem_range.mpr
      (Nat.add_lt_add_left (Nat.mod_lt _ hp') _)))

theorem equalValues (a b : Label) (h : equalDigits a b = true) : val a = val b := by
  unfold val
  rw [equalDigits_sound _ _ h]

theorem release_tailBox (u : ℕ → PartialQuotient) (hu : ∀ k, (u k).val ≤ 3) :
    (⟨2637/10000,7914/10000⟩ : Berstein.QBounds).mem (value 0 u) := by
  have identity (s : ℕ → PartialQuotient) :
      value 0 s = 1/((s 0).val + value 0 (fun n => s (n+1))) := by
    have h := value_zero_eq_tailMap_prefix s 1
    simpa [List.range_succ,List.range_zero,tailMap, Nat.add_comm] using h
  have lo (s : ℕ → PartialQuotient) (hs : ∀ k, (s k).val ≤ 3) :
      (24/91 : ℝ) ≤ value 0 s := by
    rw [identity]
    have h3 : ((s 0).val : ℝ) ≤ 3 := by exact_mod_cast hs 0
    have h1 : (1 : ℝ) ≤ (s 0).val := one_le_partialQuotient _
    have ⟨e,h⟩ := ternaryTail_mem (fun n => s (n+1)) (fun n => hs (n+1))
    apply (le_div_iff₀ (by linarith : 0 < ((s 0).val : ℝ) + value 0 (fun n => s (n+1)))).2
    linarith
  have hi : value 0 u ≤ (91/115 : ℝ) := by
    rw [identity]
    have h1 : (1 : ℝ) ≤ (u 0).val := one_le_partialQuotient _
    have h2 := lo (fun n => u (n+1)) (fun n => hu (n+1))
    apply (div_le_iff₀ (by linarith : 0 < ((u 0).val : ℝ) + value 0 (fun n => u (n+1)))).2
    linarith
  exact ⟨(by norm_num : (((2637/10000 : ℚ) : ℝ)) ≤ 24/91).trans (lo _ hu),
    hi.trans (by norm_num)⟩

def encloseLabel (a : Label) (n : Nat) : Berstein.QBounds :=
  enclose (pref (digit a) n) ⟨2637/10000,7914/10000⟩

theorem encloseLabel_sound (a : Label) (n : Nat)
    (ha : ∀ d ∈ a.pre, d.val ≤ 3) (hb : ∀ d ∈ a.per, d.val ≤ 3) :
    (encloseLabel a n).mem (val a) :=
  value_sound _ _ _ (by norm_num) (release_tailBox _ (fun i => digit_ternary a ha hb (n+i)))

#print axioms equalValues
#print axioms release_tailBox
#print axioms encloseLabel_sound
end Berstein.PeriodicLabels
