import AdaptiveWindowTape

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 16000000

/-- The left and right padding have independent phase functions and periods. -/
def periodicTape (w : List PartialQuotient) (L R : ℕ → PartialQuotient)
    (pL pR : ℕ) : BiSequence :=
  fun j => if j < 0 then L (j % (pL : ℤ)).toNat
    else w[j.toNat]?.getD (R (j % (pR : ℤ)).toNat)

theorem periodicTape_left (w : List PartialQuotient) (L R : ℕ → PartialQuotient)
    (pL pR : ℕ) (j : ℤ) (h : j < 0) :
    periodicTape w L R pL pR j = L (j % (pL : ℤ)).toNat := by
  simp [periodicTape, h]

theorem periodicTape_right (w : List PartialQuotient) (L R : ℕ → PartialQuotient)
    (pL pR : ℕ) (j : ℤ) (h : (w.length : ℤ) ≤ j) :
    periodicTape w L R pL pR j = R (j % (pR : ℤ)).toNat := by
  have hi : w.length ≤ j.toNat := by omega
  simp [periodicTape, (show ¬ j < 0 by omega), List.getElem?_eq_none hi]

theorem periodicTape_ternary (w : List PartialQuotient) (L R : ℕ → PartialQuotient)
    (pL pR : ℕ) (hw : ∀ x ∈ w, x.val ≤ 3)
    (hL : ∀ n, (L n).val ≤ 3) (hR : ∀ n, (R n).val ≤ 3) :
    ∀ j, (periodicTape w L R pL pR j).val ≤ 3 := by
  intro j
  by_cases hl : j < 0
  · rw [periodicTape_left _ _ _ _ _ _ hl]
    exact hL _
  by_cases hr : (w.length : ℤ) ≤ j
  · rw [periodicTape_right _ _ _ _ _ _ hr]
    exact hR _
  have hi : j.toNat < w.length := by omega
  simpa [periodicTape, hl, List.getElem?_eq_getElem hi] using hw _ (List.getElem_mem hi)

theorem phase_shift {x y p : ℤ} (h : x % p = y % p) (k : ℤ) :
    (x + k) % p = (y + k) % p := by
  rw [Int.add_emod x k p, Int.add_emod y k p, h]

theorem checkedPosition_eq_of_window {A : BiSequence} {j k : ℤ} {r : ℕ}
    {c : ℚ} (h : ∀ d : ℤ, -(r : ℤ) ≤ d → d ≤ (r : ℤ) →
      A (j + d) = A (k + d)) :
    checkedPosition A j r c = checkedPosition A k r c := by
  have hc : A j = A k := by simpa using h 0 (by omega) (by omega)
  have hL : ((List.range r).map (fun i => (leftDigits A j i).val)) =
      ((List.range r).map (fun i => (leftDigits A k i).val)) := by
    apply List.map_congr_left
    intro i hi
    have hir := List.mem_range.mp hi
    have e := h (-(i : ℤ)-1) (by omega) (by omega)
    simp only [leftDigits]
    rw [show j - (i : ℤ) - 1 = j + (-(i : ℤ) - 1) by omega,
      show k - (i : ℤ) - 1 = k + (-(i : ℤ) - 1) by omega, e]
  have hR : ((List.range r).map (fun i => (rightDigits A j i).val)) =
      ((List.range r).map (fun i => (rightDigits A k i).val)) := by
    apply List.map_congr_left
    intro i hi
    have hir := List.mem_range.mp hi
    have e := h ((i : ℤ)+1) (by omega) (by omega)
    simp only [rightDigits]
    rw [show j + (i : ℤ) + 1 = j + ((i : ℤ) + 1) by omega,
      show k + (i : ℤ) + 1 = k + ((i : ℤ) + 1) by omega, e]
  simp only [checkedPosition,hc,hL,hR]

/-- Fixed radius windows entirely within the same pad depend only on phase. -/
theorem checkedPeriodicFar (w : List PartialQuotient) (L R : ℕ → PartialQuotient)
    (pL pR r : ℕ) (c : ℚ) (j k : ℤ)
    (far : (j < -(r : ℤ) ∧ k < -(r : ℤ) ∧ j % (pL : ℤ) = k % (pL : ℤ)) ∨
      ((w.length : ℤ) + (r : ℤ) ≤ j ∧ (w.length : ℤ) + (r : ℤ) ≤ k ∧
        j % (pR : ℤ) = k % (pR : ℤ))) :
    checkedPosition (periodicTape w L R pL pR) j r c =
      checkedPosition (periodicTape w L R pL pR) k r c := by
  apply checkedPosition_eq_of_window
  intro d hd₁ hd₂
  rcases far with ⟨hj,hk,phase⟩ | ⟨hj,hk,phase⟩
  · rw [periodicTape_left _ _ _ _ _ _ (by omega),
        periodicTape_left _ _ _ _ _ _ (by omega), phase_shift phase d]
  · rw [periodicTape_right _ _ _ _ _ _ (by omega),
        periodicTape_right _ _ _ _ _ _ (by omega), phase_shift phase d]

/-- Test one representative per phase on each side and the entire strip of
    windows meeting the finite patch. The distinguished center must lie in the patch. -/
def checkPeriodicTape (w : List PartialQuotient) (L R : ℕ → PartialQuotient)
    (pL pR : ℕ) (center : ℤ) (r : ℕ) (c : ℚ) : Bool :=
  let A := periodicTape w L R pL pR
  decide (0 < pL ∧ 0 < pR ∧ 0 ≤ center ∧ center < (w.length : ℤ)) &&
    (List.range (w.length + 2*r + pL + pR)).all (fun n =>
      let j := (n : ℤ) - (r : ℤ) - (pL : ℤ)
      if j = center then true else checkedPosition A j r c)

theorem phaseRepresentative_mod (j a p : ℤ) :
    (a + (j-a) % p) % p = j % p := by
  calc
    _ = (a % p + ((j-a) % p) % p) % p := Int.add_emod _ _ _
    _ = (a % p + (j-a) % p) % p := by rw [Int.emod_emod]
    _ = (a + (j-a)) % p := (Int.add_emod _ _ _).symm
    _ = _ := by congr 1 <;> omega

theorem checkPeriodicTape_iff {w : List PartialQuotient} {L R : ℕ → PartialQuotient}
    {pL pR r : ℕ} {center : ℤ} {c : ℚ} :
    checkPeriodicTape w L R pL pR center r c = true ↔
      (0 < pL ∧ 0 < pR ∧ 0 ≤ center ∧ center < (w.length : ℤ)) ∧
      (∀ j, j ≠ center → checkedPosition (periodicTape w L R pL pR) j r c = true) := by
  simp only [checkPeriodicTape, Bool.and_eq_true_iff, decide_eq_true_eq]
  constructor
  · rintro ⟨valid, checked⟩
    refine ⟨valid, ?_⟩
    rcases valid with ⟨hpL,hpR,hc₀,hc₁⟩
    let lo : ℤ := -(r : ℤ) - (pL : ℤ)
    let hi : ℤ := (w.length : ℤ) + (r : ℤ) + (pR : ℤ)
    have inStrip : ∀ k : ℤ, lo ≤ k → k < hi → k ≠ center →
        checkedPosition (periodicTape w L R pL pR) k r c = true := by
      intro k hk₀ hk₁ hkc
      let n := (k-lo).toNat
      have hn : n < w.length + 2*r + pL + pR := by dsimp [n,lo,hi] at *; omega
      have eq : (n : ℤ) - (r : ℤ) - (pL : ℤ) = k := by dsimp [n,lo] at *; omega
      have h := List.all_eq_true.mp checked n (List.mem_range.mpr hn)
      simpa [eq,hkc] using h
    intro j hj
    by_cases hleft : j < -(r : ℤ)
    · let k := lo + (j-lo) % (pL : ℤ)
      have h₀ := Int.emod_nonneg (j-lo) (show (pL : ℤ) ≠ 0 by omega)
      have h₁ := Int.emod_lt_of_pos (j-lo) (show 0 < (pL : ℤ) by omega)
      have ks : lo ≤ k ∧ k < hi ∧ k < -(r : ℤ) := by dsimp [k,lo,hi] at *; omega
      rw [checkedPeriodicFar w L R pL pR r c j k
        (Or.inl ⟨hleft,ks.2.2,(phaseRepresentative_mod j lo pL).symm⟩)]
      exact inStrip k ks.1 ks.2.1 (by omega)
    by_cases hright : (w.length : ℤ) + (r : ℤ) ≤ j
    · let a : ℤ := (w.length : ℤ) + (r : ℤ)
      let k := a + (j-a) % (pR : ℤ)
      have h₀ := Int.emod_nonneg (j-a) (show (pR : ℤ) ≠ 0 by omega)
      have h₁ := Int.emod_lt_of_pos (j-a) (show 0 < (pR : ℤ) by omega)
      have ks : lo ≤ k ∧ k < hi ∧ (w.length : ℤ) + (r : ℤ) ≤ k := by
        dsimp [k,a,lo,hi] at *; omega
      rw [checkedPeriodicFar w L R pL pR r c j k
        (Or.inr ⟨hright,ks.2.2,(phaseRepresentative_mod j a pR).symm⟩)]
      exact inStrip k ks.1 ks.2.1 (by omega)
    · exact inStrip j (by dsimp [lo]; omega) (by dsimp [hi]; omega) hj
  · rintro ⟨valid, all⟩
    refine ⟨valid, List.all_eq_true.mpr ?_⟩
    intro n _
    split
    · rfl
    · rename_i ne
      exact all _ ne

theorem periodicTape_markov_of_checks {w : List PartialQuotient} {L R : ℕ → PartialQuotient}
    {pL pR r : ℕ} {center : ℤ} {c : ℚ}
    (hw : ∀ x ∈ w, x.val ≤ 3) (hL : ∀ n, (L n).val ≤ 3) (hR : ∀ n, (R n).val ≤ 3)
    (hc : checkPeriodicTape w L R pL pR center r c = true)
    (hl : checkedLower (periodicTape w L R pL pR) center r c = true) :
    localValue (periodicTape w L R pL pR) center ∈ markovSpectrum := by
  have ht := periodicTape_ternary w L R pL pR hw hL hR
  exact markedValue_mem_markov_of_windows _ _ _ ht (checkedLower_sound ht hl)
    (fun j hj => ⟨r, (checkPeriodicTape_iff.mp hc).2 j hj⟩)

/-- The R7 window with different periods at its two ends (2 and 3). -/
def r7LeftPad (n : ℕ) : PartialQuotient := ternaryDigit (if n % 2 = 0 then 1 else 2)
def r7RightPad (n : ℕ) : PartialQuotient := ternaryDigit (if n % 3 = 2 then 1 else 2)

theorem r7_periodic_ternary : ∀ j, (periodicTape crossingTape r7LeftPad r7RightPad 2 3 j).val ≤ 3 := by
  apply periodicTape_ternary _ _ _ _ _
  · intro x hx
    obtain ⟨n,_,rfl⟩ := List.mem_map.mp hx
    exact ternaryDigit_le n
  · intro n
    exact ternaryDigit_le _
  · intro n
    exact ternaryDigit_le _

theorem r7_periodic_markov :
    localValue (periodicTape crossingTape r7LeftPad r7RightPad 2 3) 18 ∈ markovSpectrum := by
  refine periodicTape_markov_of_checks (r:=20) (c:=437/100)
    (fun x hx => ?_) (fun _ => ternaryDigit_le _) (fun _ => ternaryDigit_le _)
    (by decide +kernel) (by decide +kernel)
  obtain ⟨n,_,rfl⟩ := List.mem_map.mp hx
  exact ternaryDigit_le n

theorem r7_periodic_range :
    (437359157703839/100000000000000 : ℝ) ≤
      localValue (periodicTape crossingTape r7LeftPad r7RightPad 2 3) 18 ∧
    localValue (periodicTape crossingTape r7LeftPad r7RightPad 2 3) 18 ≤
      (437359157703849/100000000000000 : ℝ) := by
  have lo := checkedLower_sound (radius:=20) (j:=18)
    (bound:=437359157703839/100000000000000) r7_periodic_ternary (by decide +kernel)
  have hi := checkedPosition_sound (radius:=20) (j:=18)
    (cap:=437359157703849/100000000000000) r7_periodic_ternary (by decide +kernel)
  norm_num at lo hi ⊢
  exact ⟨lo,hi⟩

/-- A high mark in the periodic pad, outside every radius-20
    window center in the patch strip [-20,44). -/
def r7BadPad (n : ℕ) : PartialQuotient :=
  ternaryDigit (if n = 53 ∨ n = 55 ∨ n = 57 then 3 else
    if n = 54 ∨ n = 56 then 1 else 2)

theorem r7_bad_pad_near_passes :
    (List.range 64).all (fun n =>
      let j := (n : ℤ) - 20
      if j = 18 then true
      else checkedPosition (periodicTape crossingTape (fun _ => crossingFill) r7BadPad 1 64)
        j 20 (437/100)) = true := by decide +kernel

theorem r7_bad_pad_rejected :
    checkPeriodicTape crossingTape (fun _ => crossingFill) r7BadPad 1 64 18 20 (437/100) =
      false := by decide +kernel

theorem r7_bad_pad_ternary : ∀ j,
    (periodicTape crossingTape (fun _ => crossingFill) r7BadPad 1 64 j).val ≤ 3 := by
  apply periodicTape_ternary _ _ _ _ _
  · intro x hx
    obtain ⟨n,_,rfl⟩ := List.mem_map.mp hx
    exact ternaryDigit_le n
  · intro _
    exact ternaryDigit_le _
  · intro _
    exact ternaryDigit_le _

theorem r7_bad_pad_higher_mark :
    (454/100 : ℝ) ≤
      localValue (periodicTape crossingTape (fun _ => crossingFill) r7BadPad 1 64) 55 := by
  have h := checkedLower_sound (radius:=20) (j:=55) (bound:=454/100)
    r7_bad_pad_ternary (by decide +kernel)
  norm_num at h ⊢
  exact h

theorem r7_bad_pad_center_not_maximum :
    localValue (periodicTape crossingTape (fun _ => crossingFill) r7BadPad 1 64) 18 <
      localValue (periodicTape crossingTape (fun _ => crossingFill) r7BadPad 1 64) 55 := by
  have hu := checkedPosition_sound (radius:=20) (j:=18) (cap:=438/100)
    r7_bad_pad_ternary (by decide +kernel)
  have hl := r7_bad_pad_higher_mark
  norm_num at hu hl
  linarith

#print axioms checkPeriodicTape_iff
#print axioms r7_periodic_markov
#print axioms r7_periodic_range
#print axioms r7_bad_pad_near_passes
#print axioms r7_bad_pad_rejected
#print axioms r7_bad_pad_higher_mark
#print axioms r7_bad_pad_center_not_maximum
#print axioms periodicTape_markov_of_checks
end Berstein.AdaptiveQuarter
