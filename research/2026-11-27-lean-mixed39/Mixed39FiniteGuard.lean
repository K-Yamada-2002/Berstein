import Mixed39Guard

namespace Berstein.Mixed39.Guard
open HallRay.ContinuedFraction
open Berstein.Mixed39.Cell4 (box pq)
set_option maxRecDepth 2048

theorem digit_step_box (d : PartialQuotient) (hd : d.val ≤ 3) {x : ℝ}
    (hx : box.mem x) : box.mem (1 / ((d.val : ℝ) + x)) := by
  have h1 : (1 : ℝ) ≤ d.val := by exact_mod_cast d.property
  have h3 : (d.val : ℝ) ≤ 3 := by exact_mod_cast hd
  change (↑box.lo : ℝ) ≤ x ∧ x ≤ (↑box.hi : ℝ) at hx
  norm_num [box] at hx
  change (↑box.lo : ℝ) ≤ 1 / ((d.val : ℝ) + x) ∧ 1 / ((d.val : ℝ) + x) ≤ (↑box.hi : ℝ)
  rw [show (↑box.lo : ℝ) = 1/4 by norm_num [box],
      show (↑box.hi : ℝ) = 4/5 by norm_num [box]]
  exact ⟨one_div_le_one_div_of_le (by linarith [hx.1]) (by linarith [hx.2]),
    (one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 5/4)
      (by linarith [hx.1])).trans (by norm_num)⟩

theorem finite_fold_box (w : Word) (hw : ∀ d ∈ w, d.val ≤ 3) {x : ℝ}
    (hx : box.mem x) : box.mem (tailMap w x) := by
  induction w with
  | nil => exact hx
  | cons d w ih =>
    rw [tailMap_cons]
    exact digit_step_box d (hw d (by simp)) (ih (by intro e he; exact hw e (by simp [he])))

theorem finite_backward_box (w : Word) (hw : ∀ d ∈ w, d.val ≤ 3)
    (hlen : 2 ≤ w.length) : box.mem (tailMap w 0) := by
  induction w with
  | nil => simp at hlen
  | cons d w ih =>
    cases w with
    | nil => simp at hlen
    | cons e w =>
      by_cases h : 2 ≤ (e :: w).length
      · rw [tailMap_cons]
        exact digit_step_box d (hw d (by simp)) (ih (by intro f hf; exact hw f (by simp [hf])) h)
      · have hw0 : w = [] := by
          have h' : w.length = 0 := by
            simp only [List.length_cons] at h
            omega
          exact List.length_eq_zero_iff.mp h'
        subst w
        have h1 : (1 : ℝ) ≤ d.val := by exact_mod_cast d.property
        have h3 : (d.val : ℝ) ≤ 3 := by exact_mod_cast (hw d (by simp))
        have he1 : (1 : ℝ) ≤ e.val := by exact_mod_cast e.property
        have he3 : (e.val : ℝ) ≤ 3 := by exact_mod_cast (hw e (by simp))
        have hlo : (1/4 : ℝ) ≤ 1 / (e.val : ℝ) :=
          one_div_le_one_div_of_le (by linarith) (by linarith)
        have hhi : 1 / (e.val : ℝ) ≤ 1 := by
          simpa using one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 1) he1
        change (↑box.lo : ℝ) ≤ tailMap [d,e] 0 ∧ tailMap [d,e] 0 ≤ (↑box.hi : ℝ)
        simp only [tailMap_cons, tailMap_nil, add_zero]
        rw [show (↑box.lo : ℝ) = 1/4 by norm_num [box],
            show (↑box.hi : ℝ) = 4/5 by norm_num [box]]
        exact ⟨one_div_le_one_div_of_le (by linarith) (by linarith),
          (one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 5/4)
            (by linarith)).trans (by norm_num)⟩

noncomputable def exposedFold (u : Nat → PartialQuotient) (i : Nat) (x : ℝ) : ℝ :=
  tailMap ((List.range i).map u) x

theorem exposed_split (u : Nat → PartialQuotient) (i j : Nat) (x : ℝ) :
    exposedFold u (i+j) x = exposedFold u i (exposedFold (fun k => u (i+k)) j x) := by
  simp [exposedFold, List.range_add, List.map_map, Function.comp_def, tailMap_append]

theorem exposed_box (u : Nat → PartialQuotient) (h : ∀ n, (u n).val ≤ 3)
    (i : Nat) {x : ℝ} (hx : box.mem x) : box.mem (exposedFold u i x) := by
  apply finite_fold_box _ _ hx
  intro d hd
  obtain ⟨k, hk, rfl⟩ := List.mem_map.mp hd
  exact h k

theorem residualUpper (u : Nat → PartialQuotient) (hu : ∀ n, (u n).val ≤ 3)
    (i : Nat) (hi : i ≤ 6) {x : ℝ} (hx : box.mem x) :
    exposedFold u 6 x ≤ (upper (natPrefix u i) : ℝ) := by
  have hd : ∀ d : PartialQuotient, pq d.val = d := by
    intro d
    apply Subtype.ext
    exact max_eq_left d.property
  have hrem := exposed_box (fun k => u (i+k)) (fun k => hu _) (6-i) hx
  have h := (CFPrefixBounds.enclose_sound ((List.range i).map u) box
    (by decide +kernel) hrem).2
  rw [show 6 = i+(6-i) by omega, exposed_split]
  simpa [exposedFold, upper, natPrefix, List.map_map, Function.comp_def, hd] using h

theorem bgCheck_residual_sound (u v : Nat → PartialQuotient) (x y : ℝ)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3)
    (hx : box.mem x) (hy : box.mem y)
    (legal : ∀ i ≤ 6, ∀ j ≤ 6, hasBan ((natPrefix u i).reverse ++ 3 :: natPrefix v j) = false) :
    ∀ fuel i j, i ≤ 6 → j ≤ 6 → bgCheck fuel (natPrefix u i) (natPrefix v j) = true →
      3 + exposedFold u 6 x + exposedFold v 6 y ≤ (cutoff : ℝ) := by
  have leaf : ∀ i ≤ 6, ∀ j ≤ 6, 3 + upper (natPrefix u i) + upper (natPrefix v j) ≤ cutoff →
      3 + exposedFold u 6 x + exposedFold v 6 y ≤ (cutoff : ℝ) := by
    intro i hi j hj h
    have h' : (↑(3 + upper (natPrefix u i) + upper (natPrefix v j) : ℚ) : ℝ) ≤ ↑cutoff := by
      exact_mod_cast h
    push_cast at h'
    linarith [residualUpper u hu i hi hx, residualUpper v hv j hj hy]
  intro fuel
  induction fuel with
  | zero =>
      intro i j hi hj h
      simp [bgCheck, legal i hi j hj] at h
      exact leaf i hi j hj h
  | succ fuel ih =>
      intro i j hi hj h
      simp only [bgCheck, legal i hi j hj, Bool.false_or, Bool.or_eq_true, decide_eq_true_eq] at h
      rcases h with h | h
      · exact leaf i hi j hj h
      · split at h
        · have h' := Bool.and_eq_true_iff.mp h
          have hi' : i+1 ≤ 6 := by simpa [natPrefix] using h'.1
          apply ih (i+1) j hi' hj
          rw [prefix_succ]
          exact List.all_eq_true.mp h'.2 _ (digit_mem (u i) (hu i))
        · have h' := Bool.and_eq_true_iff.mp h
          have hj' : j+1 ≤ 6 := by simpa [natPrefix] using h'.1
          apply ih i (j+1) hi hj'
          rw [prefix_succ]
          exact List.all_eq_true.mp h'.2 _ (digit_mem (v j) (hv j))

/-- The six exposed digits control height equally for finite or infinite
tails once their two residual values are in the universal ternary box. -/
theorem residual_window_height (u v : Nat → PartialQuotient) (d : PartialQuotient) (x y : ℝ)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3) (hd : d.val ≤ 3)
    (hx : box.mem x) (hy : box.mem y)
    (legal : hasBan ((natPrefix u 6).reverse ++ d.val :: natPrefix v 6) = false) :
    (d.val : ℝ) + exposedFold u 6 x + exposedFold v 6 y ≤ (cutoff : ℝ) := by
  by_cases h3 : d.val = 3
  · simp only [h3, Nat.cast_ofNat] at legal ⊢
    refine bgCheck_residual_sound u v x y hu hv hx hy ?_ 12 0 0 (by decide) (by decide)
      background_radius_six_checks
    intro i hi j hj
    cases hb : hasBan ((natPrefix u i).reverse ++ 3 :: natPrefix v j) with
    | false => rfl
    | true =>
      rw [hasBan_mono (window_nested u v 3 i j hi hj) hb] at legal
      contradiction
  · have h2 : (d.val : ℝ) ≤ 2 := by exact_mod_cast (by omega : d.val ≤ 2)
    have hU := (exposed_box u hu 6 hx).2
    have hV := (exposed_box v hv 6 hy).2
    norm_num [box, cutoff] at hU hV ⊢
    linarith

end Berstein.Mixed39.Guard
#print axioms Berstein.Mixed39.Guard.finite_backward_box
#print axioms Berstein.Mixed39.Guard.residual_window_height
