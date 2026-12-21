import AdaptiveHazelPeriodic
import GuardSplice20
import PerronClassical

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction Filter
set_option maxRecDepth 50000
set_option maxHeartbeats 16000000

private def patchStart : ℕ → ℕ
  | 0 => 0
  | k+1 => patchStart k + 68 + 4*k

private theorem start_mono {k l : ℕ} (h : k ≤ l) : patchStart k ≤ patchStart l := by
  induction l with
  | zero => simp [show k = 0 by omega]
  | succ l ih =>
    by_cases hk : k ≤ l
    · have hp := ih hk
      simp only [patchStart]
      omega
    · have : k = l+1 := by omega
      simp [this]

private theorem start_ge (k : ℕ) : k ≤ patchStart k := by
  induction k with
  | zero => omega
  | succ k ih => simp only [patchStart]; omega

private theorem start_phase (k : ℕ) : (patchStart k : ℤ) % 4 = 0 := by
  induction k with
  | zero => decide
  | succ k ih => simp only [patchStart]; omega

private def covers (j : ℤ) (k : ℕ) : Prop :=
  (patchStart k : ℤ) ≤ j ∧ j < (patchStart k : ℤ) + 19

private theorem patch_separation {k l : ℕ} (h : k < l) :
    (patchStart k : ℤ) + 68 + 4*(k:ℤ) ≤ (patchStart l : ℤ) := by
  have H := start_mono (show k+1 ≤ l by omega)
  simp only [patchStart] at H
  omega

private theorem covers_unique {j : ℤ} {k l : ℕ} (hk : covers j k) (hl : covers j l) :
    k = l := by
  unfold covers at hk hl
  rcases Nat.lt_trichotomy k l with h|h|h
  · have := patch_separation h; omega
  · exact h
  · have := patch_separation h; omega

private noncomputable def sparse (j : ℤ) : PartialQuotient := by
  classical
  exact if h : ∃ k, covers j k then hazelTape (j-(patchStart (Classical.choose h) : ℤ))
    else hazelPad (j%4).toNat

private theorem sparse_patch {j : ℤ} {k : ℕ} (hk : covers j k) :
    sparse j = hazelTape (j-(patchStart k : ℤ)) := by
  classical
  unfold sparse
  rw [dif_pos ⟨k,hk⟩]
  rw [covers_unique (Classical.choose_spec (show ∃ l, covers j l from ⟨k,hk⟩)) hk]

private theorem sparse_background {j : ℤ} (h : ¬∃ k, covers j k) :
    sparse j = hazelPad (j%4).toNat := by
  classical
  unfold sparse
  rw [dif_neg h]

private theorem tape_background {z : ℤ} (hz : z < 0 ∨ 19 ≤ z) :
    hazelTape z = hazelPad (z%4).toNat := by
  change periodicTape hazelWord hazelPad hazelPad 4 4 z = _
  rcases hz with h|h
  · rw [periodicTape_left _ _ _ _ _ _ h]
    rfl
  · rw [periodicTape_right _ _ _ _ _ _ (by change (19:ℤ) ≤ z; exact h)]
    rfl

private theorem sparse_agrees (j : ℤ) (k : ℕ)
    (h : ∀ l, covers j l → l = k) :
    sparse j = hazelTape (j-(patchStart k : ℤ)) := by
  by_cases hk : covers j k
  · exact sparse_patch hk
  · have hn : ¬ ∃ l, covers j l := by
      rintro ⟨l,hl⟩
      have he := h l hl
      subst l
      exact hk hl
    rw [sparse_background hn, tape_background (by unfold covers at hk; omega)]
    have hp := start_phase k
    rw [show (j-(patchStart k : ℤ))%4 = j%4 by omega]

private def mark (k : ℕ) : ℕ := patchStart k + 8

private theorem mark_mono : StrictMono mark := by
  intro k l h
  unfold mark
  have hh := patch_separation h
  omega

private theorem window_agrees (n : ℕ) (hm : ∀ k, n ≠ mark k) :
    ∃ z : ℤ, z ≠ 8 ∧
      ∀ j : ℤ, -24 ≤ j → j ≤ 24 → sparse ((n:ℤ)+j) = hazelTape (z+j) := by
  by_cases hit : ∃ (k : ℕ) (j : ℤ), -24 ≤ j ∧ j ≤ 24 ∧ covers ((n:ℤ)+j) k
  · obtain ⟨k,u,hu1,hu2,hku⟩ := hit
    refine ⟨(n:ℤ)-(patchStart k : ℤ), ?_, ?_⟩
    · intro eq
      apply hm k
      unfold mark
      omega
    · intro j hj1 hj2
      rw [show ((n:ℤ)-(patchStart k : ℤ))+j = ((n:ℤ)+j)-(patchStart k : ℤ) by omega]
      apply sparse_agrees
      intro l hl
      unfold covers at hku hl
      rcases Nat.lt_trichotomy l k with h|h|h
      · have := patch_separation h; omega
      · exact h
      · have := patch_separation h; omega
  · let z : ℤ := -28+(n:ℤ)%4
    refine ⟨z, by dsimp [z]; omega, ?_⟩
    intro j hj1 hj2
    rw [sparse_background (by rintro ⟨k,hk⟩; exact hit ⟨k,j,hj1,hj2,hk⟩),
      tape_background (Or.inl (by dsimp [z]; omega))]
    rw [show ((n:ℤ)+j)%4 = (z+j)%4 by dsimp [z]; omega]

private theorem mark_matches (k N : ℕ) (hk : N ≤ k) (j : ℤ)
    (hl : -(N:ℤ) ≤ j) (hr : j ≤ N) :
    sparse ((mark k : ℤ)+j) = hazelTape (8+j) := by
  have h0 : ((mark k : ℤ)+j)-(patchStart k : ℤ) = 8+j := by unfold mark; omega
  rw [← h0]
  apply sparse_agrees
  intro l hc
  unfold mark covers at hc
  rcases Nat.lt_trichotomy l k with h|h|h
  · have hk0 : 0 < k := by omega
    obtain ⟨t,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : k ≠ 0)
    have ht : l ≤ t := by omega
    have ho := start_mono ht
    simp only [patchStart] at hc
    omega
  · exact h
  · have hh := patch_separation h
    omega


private noncomputable def digits (n : ℕ) : PartialQuotient := sparse n
private noncomputable abbrev H := Splice20.oneSidedHeight digits

private theorem digits_bound (n : ℕ) : (digits n).val ≤ 3 := by
  classical
  unfold digits sparse
  split
  · exact hazel_tape_ternary _
  · apply ternaryDigit_le

private theorem height_compare (n N : ℕ) (z : ℤ) (hn : N ≤ n)
    (h : ∀ j : ℤ, -(N:ℤ) ≤ j → j ≤ N → sparse ((n:ℤ)+j) = hazelTape (z+j)) :
    |H n - localValue hazelTape z| ≤ (2:ℝ)/4^(N/2) := by
  have h0 : digits n = hazelTape z := by simpa [digits] using h 0 (by omega) (by omega)
  have hl : (List.range N).map (Splice20.backward digits n) =
      (List.range N).map (leftDigits hazelTape z) := by
    apply List.map_congr_left
    intro j hj
    have hj' := List.mem_range.mp hj
    have hh := h (-(j:ℤ)-1) (by omega) (by omega)
    simpa only [Splice20.backward, digits, leftDigits,
      show (n:ℤ)+(-(j:ℤ)-1) = ((n-1-j : ℕ):ℤ) by omega,
      show z+(-(j:ℤ)-1) = z-(j:ℤ)-1 by omega] using hh
  have hr : (List.range N).map (Splice20.forward digits n) =
      (List.range N).map (rightDigits hazelTape z) := by
    apply List.map_congr_left
    intro j hj
    have hj' := List.mem_range.mp hj
    have hh := h ((j:ℤ)+1) (by omega) (by omega)
    simpa only [Splice20.forward, digits, rightDigits,
      show (n:ℤ)+((j:ℤ)+1) = ((n+1+j : ℕ):ℤ) by omega,
      show z+((j:ℤ)+1) = z+(j:ℤ)+1 by omega] using hh
  exact Splice20.oneSidedHeight_cmp digits n N _ _ (hazelTape z) hn h0 hl hr

private noncomputable abbrev target := localValue hazelTape 8

private theorem target_lower : (431/100:ℝ) ≤ target := by
  have hc := checkedLower_sound (radius:=24) (j:=8) (bound:=431/100)
    hazel_tape_ternary (by decide +kernel)
  norm_num at hc ⊢
  exact hc

private theorem height_away (n : ℕ) (hn : 24 ≤ n) (hm : ∀ k, n ≠ mark k) :
    H n < target := by
  obtain ⟨z,hz,h⟩ := window_agrees n hm
  have hh := (abs_le.mp (height_compare n 24 z hn h)).2
  norm_num at hh
  linarith [hazel_noncentral_bound z hz, target_lower]

private theorem height_at_mark (k N : ℕ) (hk : N ≤ k) :
    |H (mark k) - target| ≤ (2:ℝ)/4^(N/2) := by
  have ht := start_ge k
  apply height_compare (mark k) N 8 (by unfold mark; omega)
  exact mark_matches k N hk

private theorem height_bounds (n : ℕ) : 1 ≤ H n ∧ H n ≤ 5 :=
  Splice20.oneSidedHeight_bounds digits digits_bound n

private theorem hazel_limsup : limsup H atTop = target := by
  have hbounded : atTop.IsBoundedUnder (· ≤ ·) H :=
    ⟨5, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall (fun n => (height_bounds n).2)⟩
  have hcobounded : atTop.IsCoboundedUnder (· ≤ ·) H :=
    Filter.IsBoundedUnder.isCoboundedUnder_le
      ⟨1, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall (fun n => (height_bounds n).1)⟩
  apply le_antisymm
  · refine (Filter.limsup_le_iff' hcobounded hbounded).2 ?_
    intro y hy
    obtain ⟨N, _, hN⟩ := Splice20.radius_error_small (y-target) (sub_pos.mpr hy)
    rw [Filter.eventually_atTop]
    refine ⟨max 24 (mark N), ?_⟩
    intro n hn
    by_cases hm : ∃ k, n = mark k
    · obtain ⟨k,rfl⟩ := hm
      have hk := mark_mono.le_iff_le.mp ((le_max_right 24 (mark N)).trans hn)
      have hh := (abs_le.mp (height_at_mark k N hk)).2
      linarith
    · exact ((height_away n ((le_max_left 24 (mark N)).trans hn)
        (fun k eqk => hm ⟨k,eqk⟩)).trans hy).le
  · refine (Filter.le_limsup_iff' hcobounded hbounded).2 ?_
    intro y hy
    obtain ⟨N, _, hN⟩ := Splice20.radius_error_small (target-y) (sub_pos.mpr hy)
    rw [Filter.frequently_atTop]
    intro n
    let k := max n N
    have hk : N ≤ k := le_max_right _ _
    have hg : n ≤ mark k := by have := start_ge k; unfold mark; dsimp [k] at *; omega
    refine ⟨mark k, hg, ?_⟩
    have hh := (abs_le.mp (height_at_mark k N hk)).1
    linarith

/-- The sparse witness uses only digits 1, 2, and 3. -/
theorem hazel_background_mem_ternaryPerron :
    (13369-452*Real.sqrt 10)/2769 ∈ Splice20.ternaryPerronSpectrum := by
  rw [← hazel_background_exact]
  exact ⟨digits, digits_bound, hazel_limsup⟩

/-- The named Hazel background belongs to the classical Lagrange spectrum.
This is one point, not acceptance of the Hazel interval certificate. -/
theorem hazel_background_mem_lagrange :
    (13369-452*Real.sqrt 10)/2769 ∈ Perron.classicalSpectrum := by
  rw [← hazel_background_exact]
  exact Perron.perron_classical digits 3 digits_bound target (by linarith [target_lower]) hazel_limsup

#print axioms hazel_background_mem_ternaryPerron
#print axioms hazel_background_mem_lagrange
end Berstein.AdaptiveQuarter
