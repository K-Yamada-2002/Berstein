import GapExclusion

namespace Berstein.GapExclusion
open HallRay.ContinuedFraction GapWindows GapOrder GapFinite GapGreedy

theorem avoids_right {A : BiSequence} (h : ∀ w ∈ bans, ∀ s, ¬ Matches A s w) :
    Avoids (rightDigits A 0) := by
  intro w hw s hb
  apply h w hw ((s : ℤ)+1)
  intro j hj
  simpa [rightDigits, Nat.cast_add, add_assoc, add_comm, add_left_comm] using hb j hj

theorem avoids_left {A : BiSequence} (h : ∀ w ∈ bans, ∀ s, ¬ Matches A s w) :
    Avoids (leftDigits A 0) := by
  intro w hw s hb
  have hw' := of_decide_eq_true (List.all_eq_true.mp reversalCheck w hw)
  apply h w.reverse hw' (-((s : ℤ) + w.length))
  intro j hj
  have hj' : j < w.length := by simpa using hj
  rw [List.getElem_reverse]
  have hh := hb (w.length-1-j) (by omega)
  rw [← hh]
  unfold leftDigits
  congr 1
  push_cast [Nat.cast_sub (show 1 ≤ w.length by omega),
    Nat.cast_sub (show j ≤ w.length-1 by omega)]
  omega

theorem prefix_length (u : ℕ → PartialQuotient) (n : ℕ) : (pref u n).length = n := by
  simp [pref]

theorem word_forms (e : Entry) :
    word e = (pref (stream e.left) 19).reverse ++ ⟨3, by decide⟩ ::
      pref (stream e.right) 19 := rfl

theorem word_reverse (e : Entry) :
    (word e).reverse = (pref (stream e.right) 19).reverse ++ ⟨3, by decide⟩ ::
      pref (stream e.left) 19 := by
  simp [word_forms, List.reverse_append, List.append_assoc]

theorem match_arms {A : BiSequence} {l r : ℕ → PartialQuotient}
    (h : Matches A (-19) ((pref l 19).reverse ++ ⟨3, by decide⟩ :: pref r 19)) :
    A 0 = ⟨3, by decide⟩ ∧ (∀ j < 19, leftDigits A 0 j = l j) ∧
      ∀ j < 19, rightDigits A 0 j = r j := by
  constructor
  · have hh := h 19 (by simp [prefix_length])
    rw [List.getElem_append_right (by simp [prefix_length])] at hh
    simp only [List.length_reverse, prefix_length, Nat.sub_self, List.getElem_cons_zero] at hh
    norm_num at hh
    exact hh
  · constructor
    · intro j hj
      let i := 18-j
      have hi' : i < 19 := by dsimp [i]; omega
      have hh := h i (by simp [prefix_length]; omega)
      rw [List.getElem_append_left (by simpa [prefix_length] using hi'), List.getElem_reverse] at hh
      simp only [prefix_length] at hh
      have hidx : 19-1-i = j := by dsimp [i]; omega
      simp only [hidx, pref, List.getElem_map, List.getElem_range] at hh
      rw [← hh]
      unfold leftDigits
      congr 1
      dsimp [i]
      rw [Nat.cast_sub (show j ≤ 18 by omega)]
      omega
    · intro j hj
      have hh := h (20+j) (by simp [prefix_length]; omega)
      rw [List.getElem_append_right (by simp [prefix_length]; omega)] at hh
      simp only [List.length_reverse, prefix_length, show 20+j-19=j+1 by omega,
        List.getElem_cons_succ] at hh
      simp only [pref, List.getElem_map, List.getElem_range] at hh
      rw [← hh]
      unfold rightDigits
      congr 1
      push_cast
      omega

theorem entries_case {A : BiSequence} (h : window A 19 ∈ symmetricRoots) :
    ∃ e ∈ entries, (Matches A (-19) (word e) ∨ Matches A (-19) (word e).reverse) := by
  rw [orientationCheck, List.mem_append] at h
  have hm : Matches A (-19) (window A 19) := window_matches A 19
  rcases h with h | h
  · obtain ⟨e,he,heq⟩ := List.mem_map.mp h
    exact ⟨e,he,Or.inl (heq ▸ hm)⟩
  · obtain ⟨w,hw,heq⟩ := List.mem_map.mp h
    obtain ⟨e,he,heq'⟩ := List.mem_map.mp hw
    have hh : (word e).reverse = window A 19 := by rw [heq', heq]
    exact ⟨e,he,Or.inr (hh ▸ hm)⟩

theorem one_or_other {A : BiSequence} (hd : ∀ j, (A j).val ≤ 4)
    (hban : ∀ w ∈ bans, ∀ s, ¬ Matches A s w) (hw : window A 19 ∈ symmetricRoots) :
    localValue A 0 ≤ alpha ∨ beta ≤ localValue A 0 := by
  obtain ⟨e, he, hc⟩ := entries_case hw
  have tests := checks_of_mem he
  have hvals := classify he
  have finish (h : if e.maximize then localValue A 0 ≤ valueAt e
      else valueAt e ≤ localValue A 0) : localValue A 0 ≤ alpha ∨ beta ≤ localValue A 0 := by
    cases hh : e.maximize
    · exact Or.inr ((by simpa only [hh, Bool.false_eq_true, ↓reduceIte] using hvals :
        beta ≤ valueAt e).trans (by simpa only [hh, Bool.false_eq_true, ↓reduceIte] using h))
    · exact Or.inl (le_trans (by simpa only [hh, ↓reduceIte] using h)
        (le_of_eq (by simpa only [hh, ↓reduceIte] using hvals)))
  apply finish
  rcases hc with hh | hh
  · rw [word_forms] at hh
    obtain ⟨hc,hl,hr⟩ := match_arms hh
    have hL := path_sound tests.1 (avoids_left hban) hl (fun j => hd _)
    have hR := path_sound tests.2 (avoids_right hban) hr (fun j => hd _)
    have h0 : localValue A 0 = 3 + cf (leftDigits A 0) + cf (rightDigits A 0) := by
      rw [localValue, hc]; rfl
    rw [h0]
    unfold valueAt
    cases hm : e.maximize <;> simp [hm] at hL hR ⊢ <;> linarith
  · rw [word_reverse] at hh
    obtain ⟨hc,hl,hr⟩ := match_arms hh
    have hL := path_sound tests.2 (avoids_left hban) hl (fun j => hd _)
    have hR := path_sound tests.1 (avoids_right hban) hr (fun j => hd _)
    have h0 : localValue A 0 = 3 + cf (leftDigits A 0) + cf (rightDigits A 0) := by
      rw [localValue, hc]; rfl
    rw [h0]
    unfold valueAt
    cases hm : e.maximize <;> simp [hm] at hL hR ⊢ <;> linarith

theorem interval_brackets :
    band.lo < (entryBounds alphaEntry).lo ∧
    (entryBounds alphaEntry).hi < (entryBounds betaEntry).lo ∧
    (entryBounds betaEntry).hi < band.hi := by decide +kernel

theorem gapOrder : (band.lo : ℝ) < alpha ∧ alpha < beta ∧ beta < (band.hi : ℝ) := by
  have a := entryBounds_sound (checks_of_mem alpha_in_entries).1 (checks_of_mem alpha_in_entries).2
  have b := entryBounds_sound (checks_of_mem beta_in_entries).1 (checks_of_mem beta_in_entries).2
  exact ⟨lt_of_lt_of_le (by exact_mod_cast interval_brackets.1) a.1,
    lt_of_le_of_lt a.2 ((by exact_mod_cast interval_brackets.2.1 :
      ((entryBounds alphaEntry).hi : ℝ) < ((entryBounds betaEntry).lo : ℝ)).trans_le b.1),
    lt_of_le_of_lt b.2 (by exact_mod_cast interval_brackets.2.2)⟩

/-- Exact Perron values are used as endpoints; no rounding is part of the claim. -/
theorem open_gap_markov : Disjoint (Set.Ioo alpha beta) markovSpectrum := by
  rw [Set.disjoint_left]
  intro t h ht
  obtain ⟨A, hd, _, h0, hw, hban⟩ := spectral_windows ht
    ⟨gapOrder.1.le.trans h.1.le, h.2.le.trans gapOrder.2.2.le⟩
  rcases one_or_other hd hban hw with ha | hb
  · exact h.1.not_ge (h0 ▸ ha)
  · exact h.2.not_ge (h0 ▸ hb)

#print axioms open_gap_markov
end Berstein.GapExclusion
