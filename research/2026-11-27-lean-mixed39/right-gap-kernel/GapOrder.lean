import GapWindows

namespace Berstein.GapOrder
open HallRay.ContinuedFraction GapWindows

def drop (n : ℕ) (u : ℕ → PartialQuotient) : ℕ → PartialQuotient := fun k => u (n+k)
noncomputable def cf := value 0

theorem cf_succ (u : ℕ → PartialQuotient) :
    cf u = 1 / ((u 0).val + cf (drop 1 u)) := by
  unfold cf
  rw [value_zero_eq_tailMap_prefix u 1]
  rfl

theorem head_lt {u v : ℕ → PartialQuotient}
    (hu : ∀ j, (u j).val ≤ 4) (hv : ∀ j, (v j).val ≤ 4)
    (h : (u 0).val < (v 0).val) : cf v < cf u := by
  have h₁ : ((u 0).val : ℝ) + 1 ≤ (v 0).val := by
    exact_mod_cast (Nat.succ_le_iff.mpr h)
  have h₂ := (terminal_sound (drop 1 u) (fun j => hu _)).2
  have h₃ := (terminal_sound (drop 1 v) (fun j => hv _)).1
  norm_num [terminal] at h₂ h₃
  rw [cf_succ u, cf_succ v]
  apply one_div_lt_one_div_of_lt
  · have hh := (value_zero_mem_Icc (drop 1 u)).1
    unfold cf
    linarith [one_le_partialQuotient (u 0)]
  · unfold cf
    linarith

theorem prepend_lt {u v : ℕ → PartialQuotient} (h : u 0 = v 0)
    (h' : cf (drop 1 u) < cf (drop 1 v)) : cf v < cf u := by
  rw [cf_succ u, cf_succ v, h]
  apply one_div_lt_one_div_of_lt
  · have hh := (value_zero_mem_Icc (drop 1 u)).1
    unfold cf
    linarith [one_le_partialQuotient (v 0)]
  · exact add_lt_add_right h' _

/-- Alternating lexicographic order for digit streams from 1 through 4. -/
theorem firstDiff_lt {u v : ℕ → PartialQuotient}
    (hu : ∀ j, (u j).val ≤ 4) (hv : ∀ j, (v j).val ≤ 4) (i : ℕ)
    (hprev : ∀ j < i, u j = v j)
    (h : if i % 2 = 0 then (v i).val < (u i).val else (u i).val < (v i).val) :
    cf u < cf v := by
  induction i generalizing u v with
  | zero => exact head_lt hv hu (by simpa using h)
  | succ i ih =>
    have h' : if i % 2 = 0 then (drop 1 u i).val < (drop 1 v i).val
      else (drop 1 v i).val < (drop 1 u i).val := by
      by_cases he : i % 2 = 0
      · have hs : (i+1) % 2 ≠ 0 := by omega
        simpa [he, hs, drop, Nat.add_comm] using h
      · have hs : (i+1) % 2 = 0 := by omega
        simpa [he, hs, drop, Nat.add_comm] using h
    exact prepend_lt (hprev 0 (by omega)).symm (ih (fun j => hv _) (fun j => hu _)
      (fun j hj => (hprev (1+j) (by omega)).symm) h')

/-- The candidate would improve the objective at the indicated digit. -/
def better (maximize : Bool) (i : ℕ) (candidate chosen : PartialQuotient) : Bool :=
  if (i % 2 == 0) == maximize then decide (candidate.val < chosen.val)
  else decide (chosen.val < candidate.val)

theorem extremal_of_no_better {u v : ℕ → PartialQuotient} (maximize : Bool)
    (hu : ∀ j, (u j).val ≤ 4) (hv : ∀ j, (v j).val ≤ 4)
    (hstop : ∀ i, (∀ j < i, u j = v j) → better maximize i (u i) (v i) = false) :
    if maximize then cf u ≤ cf v else cf v ≤ cf u := by
  classical
  by_cases h : u = v
  · subst v; cases maximize <;> simp
  have hex : ∃ i, u i ≠ v i := by
    by_contra! he
    exact h (funext he)
  let i := Nat.find hex
  have hp (j : ℕ) (hj : j < i) : u j = v j := by
    by_contra h'
    exact Nat.find_min hex hj h'
  have hn : (u i).val ≠ (v i).val := fun he => Nat.find_spec hex (Subtype.ext he)
  have hh := hstop i hp
  cases maximize
  · apply le_of_lt
    apply firstDiff_lt hv hu i (fun j hj => (hp j hj).symm)
    by_cases he : i%2 = 0
    · have be : (i%2 == 0) = true := by simp [he]
      rw [better, be] at hh
      change decide ((v i).val < (u i).val) = false at hh
      have nh := of_decide_eq_false hh
      rw [if_pos he]
      omega
    · have be : (i%2 == 0) = false := by simp [he]
      rw [better, be] at hh
      change decide ((u i).val < (v i).val) = false at hh
      have nh := of_decide_eq_false hh
      rw [if_neg he]
      omega
  · apply le_of_lt
    apply firstDiff_lt hu hv i hp
    by_cases he : i%2 = 0
    · have be : (i%2 == 0) = true := by simp [he]
      rw [better, be] at hh
      change decide ((u i).val < (v i).val) = false at hh
      have nh := of_decide_eq_false hh
      rw [if_pos he]
      omega
    · have be : (i%2 == 0) = false := by simp [he]
      rw [better, be] at hh
      change decide ((v i).val < (u i).val) = false at hh
      have nh := of_decide_eq_false hh
      rw [if_neg he]
      omega

#print axioms extremal_of_no_better
end Berstein.GapOrder
