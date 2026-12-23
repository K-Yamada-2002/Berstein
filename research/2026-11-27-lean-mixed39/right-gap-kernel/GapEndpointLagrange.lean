import GapEndpointCap
import PerronClassical

namespace Berstein.GapEndpointSplice
open HallRay.ContinuedFraction GapExclusion Filter

variable (a : Bool)
noncomputable abbrev H := Splice20.oneSidedHeight (digits a)

theorem height_compare (n N : ℕ) (z : ℤ) (hn : N ≤ n)
    (h : ∀ j : ℤ, -(N:ℤ) ≤ j → j ≤ N → (digits a) ((n+j).toNat) = (B a) (z+j)) :
    |(H a) n - localValue (B a) z| ≤ (2:ℝ)/4^(N/2) := by
  have h0 : (digits a) n = (B a) z := by simpa using h 0 (by omega) (by omega)
  have hl : (List.range N).map (Splice20.backward (digits a) n) =
      (List.range N).map (leftDigits (B a) z) := by
    apply List.map_congr_left
    intro j hj
    have hj' := List.mem_range.mp hj
    have hh := h (-(j:ℤ)-1) (by omega) (by omega)
    simpa only [Splice20.backward, leftDigits,
      show ((n:ℤ)+(-(j:ℤ)-1)).toNat = n-1-j by omega,
      show z+(-(j:ℤ)-1) = z-(j:ℤ)-1 by omega] using hh
  have hr : (List.range N).map (Splice20.forward (digits a) n) =
      (List.range N).map (rightDigits (B a) z) := by
    apply List.map_congr_left
    intro j hj
    have hj' := List.mem_range.mp hj
    have hh := h ((j:ℤ)+1) (by omega) (by omega)
    simpa only [Splice20.forward, rightDigits,
      show ((n:ℤ)+((j:ℤ)+1)).toNat = n+1+j by omega,
      show z+((j:ℤ)+1) = z+(j:ℤ)+1 by omega] using hh
  exact Splice20.oneSidedHeight_cmp (digits a) n N _ _ ((B a) z) hn h0 hl hr

theorem height_at_mark (k N : ℕ) (hL : N ≤ (leftCount a) k) (hR : N ≤ rightCount k) :
    |(H a) ((mark a) k) - (target a)| ≤ (2:ℝ)/4^(N/2) := by
  have h := (height_compare a) ((mark a) k) N 0 (by unfold mark; omega) (by
    intro j hl hr
    simpa only [zero_add] using (marked_matches a) k N hL hR j ⟨hl, hr⟩)
  rwa [centerWord_value] at h

theorem height_away (n : ℕ) (hn : 20 ≤ n) (hmark : ∀ k, n ≠ (mark a) k) : (H a) n < (target a) := by
  obtain ⟨k, hk⟩ := (window_agrees a) n hn
  let z := (n:ℤ)-((mark a) k:ℤ)
  have hz : z ≠ 0 := by intro hh; exact hmark k (by dsimp [z] at hh; omega)
  have hh := (height_compare a) n 20 z hn (by
    intro j hl hr
    let j' := (j+20).toNat
    have h0 : (j':ℤ) = j+20 := by dsimp [j']; omega
    have hj : j' < 41 := by omega
    have Hlocal := hk j' hj
    change (digits a) _ = (B a) (z-20+(j':ℤ)) at Hlocal
    rw [h0, show z-20+(j+20)=z+j by omega] at Hlocal
    rw [show ((n:ℤ)+j).toNat = n-20+j' by omega]
    exact Hlocal)
  have hmax := (offcenter_cap a) z hz
  have hmargin := (cap_margin a)
  linarith [(abs_le.mp hh).2]

theorem height_bounds_four (n : ℕ) : 1 ≤ (H a) n ∧ (H a) n ≤ 6 := by
  have ha := one_le_partialQuotient ((digits a) n)
  have b : (((digits a) n).val : ℝ) ≤ 4 := by exact_mod_cast (digits_bound a) n
  have c := tailMap_mem_Icc ((List.range n).map (Splice20.backward (digits a) n))
    (by norm_num : (0:ℝ) ∈ Set.Icc 0 1)
  have d := value_zero_mem_Icc (Splice20.forward (digits a) n)
  simp only [Splice20.oneSidedHeight, Splice20.exposedFold]
  exact ⟨by linarith [c.1,d.1], by linarith [c.2,d.2]⟩

theorem endpoint_limsup : limsup (H a) atTop = (target a) := by
  have hbounded : atTop.IsBoundedUnder (· ≤ ·) (H a) :=
    ⟨6, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall (fun n => ((height_bounds_four a) n).2)⟩
  have hcobounded : atTop.IsCoboundedUnder (· ≤ ·) (H a) :=
    Filter.IsBoundedUnder.isCoboundedUnder_le
      ⟨1, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall (fun n => ((height_bounds_four a) n).1)⟩
  apply le_antisymm
  · refine (Filter.limsup_le_iff' hcobounded hbounded).2 ?_
    intro y hy
    obtain ⟨N, _, hN⟩ := Splice20.radius_error_small (y-(target a)) (sub_pos.mpr hy)
    rw [Filter.eventually_atTop]
    refine ⟨max 20 ((mark a) N), ?_⟩
    intro n hn
    by_cases hm : ∃ k, n = (mark a) k
    · obtain ⟨k,rfl⟩ := hm
      have hs : StrictMono (mark a) := by
        apply strictMono_nat_of_lt_succ
        intro j; unfold mark; rw [start_succ a]; unfold leftCount rightCount; omega
      have hk := hs.le_iff_le.mp ((le_max_right 20 ((mark a) N)).trans hn)
      have hh := (abs_le.mp ((height_at_mark a) k N (by unfold leftCount; omega)
        (by unfold rightCount; omega))).2
      linarith
    · exact (((height_away a) n ((le_max_left 20 ((mark a) N)).trans hn)
        (fun k eqk => hm ⟨k,eqk⟩)).trans hy).le
  · refine (Filter.le_limsup_iff' hcobounded hbounded).2 ?_
    intro y hy
    obtain ⟨N, _, hN⟩ := Splice20.radius_error_small ((target a)-y) (sub_pos.mpr hy)
    rw [Filter.frequently_atTop]
    intro n
    let k := max n N
    have hk : N ≤ k := le_max_right _ _
    refine ⟨(mark a) k, (le_max_left _ _).trans ((mark_ge a) k), ?_⟩
    have hh := (abs_le.mp ((height_at_mark a) k N (by unfold leftCount; omega)
      (by unfold rightCount; omega))).1
    linarith

theorem endpoint_member_classical : (target a) ∈ Perron.classicalSpectrum :=
  Perron.perron_classical (digits a) 4 (digits_bound a) (target a)
    ((by norm_num [GapWindows.band] : (2:ℝ) < (GapWindows.band.lo:ℝ)).trans
      (by cases a
          · exact gapOrder.1.trans gapOrder.2.1
          · exact gapOrder.1)) (endpoint_limsup a)

#print axioms endpoint_member_classical
theorem alpha_member_classical : alpha ∈ Perron.classicalSpectrum := endpoint_member_classical true
theorem beta_member_classical : beta ∈ Perron.classicalSpectrum := endpoint_member_classical false

#print axioms alpha_member_classical
#print axioms beta_member_classical
end Berstein.GapEndpointSplice
