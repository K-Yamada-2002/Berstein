import AdaptiveWindowMarkov

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 16000000

def tape (word : List PartialQuotient) (outside : PartialQuotient) : BiSequence :=
  fun j => if 0 ≤ j then word[j.toNat]?.getD outside else outside

theorem tape_outside (w : List PartialQuotient) (d : PartialQuotient) (j : ℤ)
    (h : j < 0 ∨ (w.length : ℤ) ≤ j) : tape w d j = d := by
  rcases h with h | h
  · simp [tape, (show ¬ (0 : ℤ) ≤ j by omega)]
  · have hj : (0:ℤ) ≤ j := by omega
    have hi : w.length ≤ j.toNat := by omega
    simp [tape, hj, List.getElem?_eq_none hi]

theorem tape_ternary (w : List PartialQuotient) (d : PartialQuotient)
    (hw : ∀ x ∈ w, x.val ≤ 3) (hd : d.val ≤ 3) : ∀ j, (tape w d j).val ≤ 3 := by
  intro j
  by_cases h : j < 0 ∨ (w.length : ℤ) ≤ j
  · simpa [tape_outside w d j h] using hd
  · have hj : (0:ℤ) ≤ j := by omega
    have hi : j.toNat < w.length := by omega
    simpa [tape, hj, List.getElem?_eq_getElem hi] using hw _ (List.getElem_mem hi)

def constantWindow (d : PartialQuotient) (radius : Nat) (cap : ℚ) : Bool :=
  finitePerronCheck d.val (List.replicate radius d.val) (List.replicate radius d.val) cap

/-- A single constant word represents all radius windows wholly outside
    the finite tape, not just the positions sampled in the receipt. -/
theorem checkedPosition_far (w : List PartialQuotient) (d : PartialQuotient)
    (j : ℤ) (r : Nat) (cap : ℚ)
    (h : j < -(r : ℤ) ∨ (w.length : ℤ) + (r : ℤ) ≤ j) :
    checkedPosition (tape w d) j r cap = constantWindow d r cap := by
  have h0 : tape w d j = d := tape_outside w d j (by omega)
  have hL : ((List.range r).map (fun i => (leftDigits (tape w d) j i).val)) =
      List.replicate r d.val := by
    apply List.ext_getElem
    · simp
    · intro n hn hn'
      have hnr : n < r := by simpa using hn
      have he := tape_outside w d (j - (n : ℤ) - 1) (by omega)
      simp [leftDigits, he]
  have hR : ((List.range r).map (fun i => (rightDigits (tape w d) j i).val)) =
      List.replicate r d.val := by
    apply List.ext_getElem
    · simp
    · intro n hn hn'
      have hnr : n < r := by simpa using hn
      have he := tape_outside w d (j + (n : ℤ) + 1) (by omega)
      simp [rightDigits, he]
  simp only [checkedPosition, constantWindow, h0, hL, hR]

def checkTape (w : List PartialQuotient) (d : PartialQuotient)
    (center : ℤ) (radius : Nat) (cap : ℚ) : Bool :=
  constantWindow d radius cap &&
    (List.range (w.length + 2*radius)).all (fun n =>
      if (n : ℤ) - (radius : ℤ) = center then true
      else checkedPosition (tape w d) ((n : ℤ) - (radius : ℤ)) radius cap)

theorem checkTape_positions {w : List PartialQuotient} {d : PartialQuotient}
    {center : ℤ} {radius : Nat} {cap : ℚ}
    (h : checkTape w d center radius cap = true) :
    ∀ j, j ≠ center → checkedPosition (tape w d) j radius cap = true := by
  intro j hj
  have parts := Bool.and_eq_true_iff.mp h
  by_cases far : j < -(radius : ℤ) ∨ (w.length : ℤ) + (radius : ℤ) ≤ j
  · simpa only [checkedPosition_far w d j radius cap far] using parts.1
  · let n := (j + (radius : ℤ)).toNat
    have hn : n < w.length + 2*radius := by dsimp [n]; omega
    have eq : (n : ℤ) - (radius : ℤ) = j := by dsimp [n]; omega
    have ok := List.all_eq_true.mp parts.2 n (List.mem_range.mpr hn)
    simpa [eq, hj] using ok

/-- Exact finite reduction of the Boolean obligation, not an assertion
    that this numerical upper bound is necessary for center dominance. -/
theorem checkTape_iff_positions {w : List PartialQuotient} {d : PartialQuotient}
    {center : ℤ} {radius : Nat} {cap : ℚ} :
    checkTape w d center radius cap = true ↔
      ∀ j, j ≠ center → checkedPosition (tape w d) j radius cap = true := by
  refine ⟨checkTape_positions, ?_⟩
  intro all
  let j := min center (-(radius : ℤ)) - 1
  have h₁ : j < center := by dsimp [j]; omega
  have h₂ : j < -(radius : ℤ) := by dsimp [j]; omega
  have outside := all j (by omega)
  rw [checkedPosition_far w d j radius cap (Or.inl h₂)] at outside
  apply Bool.and_eq_true_iff.mpr
  refine ⟨outside, List.all_eq_true.mpr ?_⟩
  intro n _
  split
  · rfl
  · rename_i ne
    exact all _ ne

def checkedLower (A : BiSequence) (j : ℤ) (radius : Nat) (bound : ℚ) : Bool :=
  let l := (List.range radius).map (fun n => (leftDigits A j n).val)
  let r := (List.range radius).map (fun n => (rightDigits A j n).val)
  match prefixBounds l suffixBounds, prefixBounds r suffixBounds with
  | some a, some b => decide (bound ≤ (A j).val + a.lo + b.lo)
  | _, _ => false

theorem checkedLower_sound {A : BiSequence} {j : ℤ} {radius : Nat} {bound : ℚ}
    (ht : ∀ j, (A j).val ≤ 3) (h : checkedLower A j radius bound = true) :
    (bound : ℝ) ≤ localValue A j := by
  let l := (List.range radius).map (fun n => (leftDigits A j n).val)
  let r := (List.range radius).map (fun n => (rightDigits A j n).val)
  change (match prefixBounds l suffixBounds, prefixBounds r suffixBounds with
     | some a, some b => decide (bound ≤ (A j).val + a.lo + b.lo)
     | _, _ => false) = true at h
  cases hL : prefixBounds l suffixBounds with
  | none => simp [hL] at h
  | some a =>
    cases hR : prefixBounds r suffixBounds with
    | none => simp [hL,hR] at h
    | some b =>
      have hc : bound ≤ (A j).val + a.lo + b.lo := by simpa [hL,hR] using h
      have hc' : (bound : ℝ) ≤ (A j).val + (a.lo : ℝ) + (b.lo : ℝ) := by exact_mod_cast hc
      have ha := (observed_prefix_bounds
        (u := leftDigits A j) (fun i => ht (j-(i:ℤ)-1)) (by simp [l]) hL).1
      have hb := (observed_prefix_bounds
        (u := rightDigits A j) (fun i => ht (j+(i:ℤ)+1)) (by simp [r]) hR).1
      change (bound : ℝ) ≤ (A j).val + value 0 (leftDigits A j) +
        value 0 (rightDigits A j)
      linarith

/-- End-to-end verifier for an actually given finite patch, with
    exponent-free rational checks and no premises about omitted positions. -/
theorem tape_markov_of_checks {w : List PartialQuotient} {d : PartialQuotient}
    {center : ℤ} {radius : Nat} {cap : ℚ}
    (hw : ∀ x ∈ w, x.val ≤ 3) (hd : d.val ≤ 3)
    (hc : checkTape w d center radius cap = true)
    (hl : checkedLower (tape w d) center radius cap = true) :
    localValue (tape w d) center ∈ markovSpectrum := by
  have ht := tape_ternary w d hw hd
  exact markedValue_mem_markov_of_windows _ _ _ ht (checkedLower_sound ht hl)
    (fun j hj => ⟨radius, checkTape_positions hc j hj⟩)

def crossingTape : List PartialQuotient :=
  ([3] ++ List.replicate 12 2 ++ [3,3,1,1,1,3,1,2,1,3,2]).map ternaryDigit

def crossingFill : PartialQuotient := ternaryDigit 2

theorem crossing_checked : checkTape crossingTape crossingFill 18 20 (437/100) = true :=
  by decide +kernel

theorem crossing_ternary : ∀ j, (tape crossingTape crossingFill j).val ≤ 3 := by
  apply tape_ternary _ _ _ (ternaryDigit_le _)
  intro x hx
  obtain ⟨n,_,rfl⟩ := List.mem_map.mp hx
  exact ternaryDigit_le n

theorem crossing_center_range :
    (437359635014343/100000000000000 : ℝ) ≤ localValue (tape crossingTape crossingFill) 18 ∧
    localValue (tape crossingTape crossingFill) 18 ≤ (437359635014345/100000000000000 : ℝ) := by
  have hl := checkedLower_sound (radius:=20) (j:=18)
    (bound:=437359635014343/100000000000000) crossing_ternary (by decide +kernel)
  have hu := checkedPosition_sound (radius:=20) (j:=18)
    (cap:=437359635014345/100000000000000) crossing_ternary (by decide +kernel)
  constructor <;> norm_num at * <;> assumption

theorem crossing_noncentral :
    ∀ j, j ≠ 18 → localValue (tape crossingTape crossingFill) j ≤ (415/100 : ℝ) := by
  intro j hj
  have h : checkTape crossingTape crossingFill 18 20 (415/100) = true := by decide +kernel
  have v := checkedPosition_sound crossing_ternary (checkTape_positions h j hj)
  norm_num at v ⊢
  exact v

theorem crossing_markov :
    localValue (tape crossingTape crossingFill) 18 ∈ markovSpectrum := by
  refine tape_markov_of_checks
    (fun x hx => ?_) (ternaryDigit_le _) crossing_checked (by decide +kernel)
  obtain ⟨n,_,rfl⟩ := List.mem_map.mp hx
  exact ternaryDigit_le n

theorem crossing_wrong_center_rejected :
    checkTape crossingTape crossingFill 22 20 (437/100) = false := by decide +kernel

/-- Inject a second high mark beyond the protected center. This modifies a
    noncentral finite window in the tape, rather than modifying the cap. -/
theorem crossing_corrupt_tail_rejected :
    checkTape (crossingTape ++ [ternaryDigit 1, ternaryDigit 3, ternaryDigit 1, ternaryDigit 2])
      crossingFill 18 20 (437/100) = false := by decide +kernel

#print axioms checkTape_iff_positions
#print axioms tape_markov_of_checks
#print axioms crossing_markov
#print axioms crossing_center_range
#print axioms crossing_noncentral
#print axioms crossing_wrong_center_rejected
#print axioms crossing_corrupt_tail_rejected
end Berstein.AdaptiveQuarter
