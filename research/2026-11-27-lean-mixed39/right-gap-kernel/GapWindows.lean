import Berstein.Markov
import Berstein.CFPrefixBounds

namespace Berstein.GapWindows
open HallRay.ContinuedFraction CFPrefixBounds

def terminal : QBounds := ⟨1/5, 5/6⟩

theorem terminal_sound (u : ℕ → PartialQuotient) (hu : ∀ n, (u n).val ≤ 4) :
    terminal.mem (value 0 u) := by
  have eqOne (v : ℕ → PartialQuotient) :
      value 0 v = 1 / ((v 0).val + value 0 (fun k => v (1+k))) := by
    rw [value_zero_eq_tailMap_prefix v 1]
    rfl
  have minTail (v : ℕ → PartialQuotient) (hv : (v 0).val ≤ 4) : (1/5 : ℝ) ≤ value 0 v := by
    rw [eqOne]
    apply one_div_le_one_div_of_le
    · linarith [one_le_partialQuotient (v 0),
        (value_zero_mem_Icc (fun k => v (1+k))).1]
    · have hv' : ((v 0).val : ℝ) ≤ 4 := by exact_mod_cast hv
      linarith [(value_zero_mem_Icc (fun k => v (1+k))).2]
  constructor
  · change ((1/5 : ℚ) : ℝ) ≤ _
    norm_num
    exact minTail u (hu 0)
  · change _ ≤ ((5/6 : ℚ) : ℝ)
    norm_num
    rw [eqOne, show (5/6 : ℝ) = 1 / (6/5) by norm_num]
    apply one_div_le_one_div_of_le (by norm_num)
    linarith [one_le_partialQuotient (u 0), minTail (fun k => u (1+k)) (hu 1)]

def bounds (w : Word) (i : ℕ) : QBounds :=
  ((QBounds.point ((w[i]?.getD ⟨1, by decide⟩).val : ℚ)).add
    (enclose (w.take i).reverse terminal)).add (enclose (w.drop (i+1)) terminal)

def Matches (A : BiSequence) (start : ℤ) (w : Word) : Prop :=
  ∀ (i : ℕ) (hi : i < w.length), A (start + (i : ℤ)) = w[i]

theorem bounds_sound {A : BiSequence} (ha : ∀ j, (A j).val ≤ 4)
    {start : ℤ} {w : Word} (hm : Matches A start w) {i : ℕ} (hi : i < w.length) :
    (bounds w i).mem (localValue A (start + i)) := by
  let n := start + (i : ℤ)
  have hl : (List.range i).map (leftDigits A n) = (w.take i).reverse := by
    apply List.ext_getElem (by simp [List.length_take, Nat.min_eq_left hi.le])
    intro j h1 h2
    simp only [List.length_map, List.length_range] at h1
    simp only [List.getElem_map, List.getElem_range, List.getElem_reverse, List.length_take,
      Nat.min_eq_left hi.le, List.getElem_take, leftDigits, n]
    convert hm (i - 1 - j) (by omega) using 2
    push_cast [Nat.cast_sub (show 1 ≤ i by omega), Nat.cast_sub (show j ≤ i-1 by omega)]
    ring
  have hr : (List.range (w.length - (i+1))).map (rightDigits A n) = w.drop (i+1) := by
    apply List.ext_getElem (by simp)
    intro j h1 h2
    simp only [List.length_map, List.length_range] at h1
    simp only [List.getElem_map, List.getElem_range, List.getElem_drop, rightDigits, n]
    convert hm (i+1+j) (by omega) using 2
    push_cast
    ring
  have hll := value_sound (leftDigits A n) i terminal (by norm_num [terminal])
    (terminal_sound _ (fun k => ha _))
  have hrr := value_sound (rightDigits A n) (w.length-(i+1)) terminal (by norm_num [terminal])
    (terminal_sound _ (fun k => ha _))
  rw [hl] at hll
  rw [hr] at hrr
  have hdig : (w[i]?.getD ⟨1, by decide⟩) = A n := by
    rw [List.getElem?_eq_getElem hi]; exact (hm i hi).symm
  unfold bounds
  rw [hdig]
  dsimp only [localValue]
  simpa only [Rat.cast_natCast] using QBounds.add_sound _ _ _ _
    (QBounds.add_sound _ _ _ _ (QBounds.point_sound ((A n).val : ℚ)) hll) hrr

def band : QBounds := ⟨452079422589195 / 10^14, 452079422597049 / 10^14⟩

def survive (w : Word) (i : ℕ) : Bool :=
  let c := bounds w i
  decide (c.lo ≤ band.hi ∧ band.lo ≤ c.hi) &&
  (List.range w.length).all fun j =>
    if j = i ∨ (w[j]?.getD ⟨1, by decide⟩).val < 3 then true
    else decide ((bounds w j).lo ≤ min c.hi band.hi)

theorem survive_sound {A : BiSequence} (ha : ∀ j, (A j).val ≤ 4)
    {start : ℤ} {w : Word} (hm : Matches A start w) {i : ℕ} (hi : i < w.length)
    (ht : band.mem (localValue A (start + i)))
    (hc : ∀ j, localValue A j ≤ localValue A (start + i)) :
    survive w i = true := by
  have hb := bounds_sound ha hm hi
  simp only [survive, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true]
  constructor
  · exact ⟨by exact_mod_cast hb.1.trans ht.2, by exact_mod_cast ht.1.trans hb.2⟩
  · intro j hj
    split
    · rfl
    · simp only [decide_eq_true_eq, le_min_iff]
      have h := (bounds_sound ha hm (List.mem_range.mp hj)).1.trans (hc _)
      exact ⟨by exact_mod_cast h.trans hb.2, by exact_mod_cast h.trans ht.2⟩

def rejects (w : Word) : Bool :=
  (List.range w.length).any fun i => decide (band.hi < (bounds w i).lo)

theorem rejects_sound {A : BiSequence} (ha : ∀ j, (A j).val ≤ 4)
    {start : ℤ} {w : Word} (hm : Matches A start w) (hr : rejects w = true) :
    ∃ i, (band.hi : ℝ) < localValue A i := by
  obtain ⟨i, hi, hr⟩ := List.any_eq_true.mp hr
  refine ⟨start + (i : ℤ), ?_⟩
  exact lt_of_lt_of_le (by exact_mod_cast of_decide_eq_true hr)
    (bounds_sound ha hm (List.mem_range.mp hi)).1

end Berstein.GapWindows
