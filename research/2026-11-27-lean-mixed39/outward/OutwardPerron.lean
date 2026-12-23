import OutwardSpliceGeom
import PerronClassical

namespace Berstein.OutwardSplice
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.Pad20
open Berstein.OutwardGuard Berstein.Splice20 Filter

theorem chronological_avoids_direction (u v : ℕ → PartialQuotient)
    (hu : ∀ k, Avoids profile (natPrefix u k))
    (hv : ∀ k, Avoids profile (natPrefix v k))
    (n : ℕ) (hn : 41 ≤ n)
    (hfar : ¬ ∃ k, n ≤ mark k+20 ∧ mark k ≤ n+20) :
    let w := chronological (spliceDigits u v) (n-20) 41
    Avoids profile w ∨ Avoids (reversed profile) w := by
  dsimp only
  obtain ⟨k,hl,hr⟩ := find_between n hn hfar
  have h := chronological_infix u v n k hl hr
  rw [between_map] at h
  apply mixed_window _ _ _ (hv _) (hu _) _ h
  simp [chronological]

theorem bulk_of_one_sided_window (p : Profile) (s : ℕ → PartialQuotient)
    (hs : ∀ n, (s n).val ≤ 3) (n : ℕ) (hn : 20 ≤ n) (hc : (s n).val = 3)
    (ne : ∀ b ∈ p.bans, b ≠ []) (ok : Avoids p (chronological s (n-20) 41))
    (enc : String) (h : checked p 20 none enc = true) :
    oneSidedHeight s n ≤ (p.cap : ℝ) + 2 / 4^(n/2) := by
  have W : wordOf (pref (backward s n) 20) (pref (forward s n) 20) =
      chronological s (n-20) 41 := by
    rw [← chronological_window s n hn,hc]
    rfl
  have hvalue := checked_sound p 20 none enc h (backward s n) (forward s n)
    (fun _ => hs _) (fun _ => hs _) ?_
  · have cmp := (abs_le.mp (oneSidedHeight_cmp s n n (backward s n) (forward s n)
      (s n) le_rfl rfl rfl rfl)).2
    rw [hc] at cmp
    linarith
  · intro i hi j hj
    change hasBan p (wordOf (pref (backward s n) i) (pref (forward s n) j)) = false
    apply (noBan_iff _ _).2
    apply (avoids_iff_infix p _ ne).2
    intro b hb hbad
    have hsmall := wordOf_prefix_infix (backward s n) (forward s n) i j 20 hi hj
    rw [W] at hsmall
    exact (avoids_iff_infix p _ ne).1 ok b hb (hbad.trans hsmall)

theorem away_bound (u v : ℕ → PartialQuotient)
    (hud : ∀ k, (u k).val ≤ 3) (hvd : ∀ k, (v k).val ≤ 3)
    (hu : ∀ k, Avoids profile (natPrefix u k))
    (hv : ∀ k, Avoids profile (natPrefix v k))
    (n : ℕ) (hn : 41 ≤ n)
    (hfar : ¬ ∃ k, n ≤ mark k+20 ∧ mark k ≤ n+20) :
    oneSidedHeight (spliceDigits u v) n ≤ (profile.cap : ℝ) + 2 / 4^(n/2) := by
  let s := spliceDigits u v
  have hs : ∀ k, (s k).val ≤ 3 := fun k => spliceDigits_le u v k hud hvd
  by_cases hc : (s n).val = 3
  · have ne : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]
    rcases chronological_avoids_direction u v hu hv n hn hfar with pos|neg
    · exact bulk_of_one_sided_window profile s hs n (by omega) hc ne pos _ case_plusBulk
    · exact bulk_of_one_sided_window (reversed profile) s hs n (by omega) hc
        (reverse_ne _ ne) neg _ case_minusBulk
  · have hsmall : (s n).val ≤ 2 := by have := hs n; omega
    have hsmallR : ((s n).val : ℝ) ≤ 2 := by exact_mod_cast hsmall
    have hL := (Berstein.UnrestrictedTail.ternaryTail_mem (backward s n) (fun _ => hs _)).2
    have hR := (Berstein.UnrestrictedTail.ternaryTail_mem (forward s n) (fun _ => hs _)).2
    have cmp := (abs_le.mp (oneSidedHeight_cmp s n n (backward s n) (forward s n)
      (s n) le_rfl rfl rfl rfl)).2
    have hcap : (18/5 : ℝ) ≤ profile.cap := by norm_num [profile]
    change oneSidedHeight s n ≤ _
    linarith

/-- One-sided realization for the oriented language, from an actual rooted
two-sided witness. Mixed windows across both directions are never assumed
to avoid the outward word globally. -/
theorem perron_of_outward_rooted (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z => (s z).val))
    (hu : ∀ k, Avoids profile (natPrefix (outwardLeft s 0) k))
    (hv : ∀ k, Avoids profile (natPrefix (outwardRight s 0) k))
    (t : ℝ) (hcenter : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t)
    (ht : (profile.cap : ℝ) ≤ t) :
    t ∈ ternaryPerronSpectrum := by
  let u := outwardLeft s 0
  let v := outwardRight s 0
  let z := spliceDigits u v
  have h0 : s 0 = pq 3 := Subtype.ext (fixed 0 3 (by simp [rootAt]))
  have hud : ∀ k, (u k).val ≤ 3 := fun _ => hs _
  have hvd : ∀ k, (v k).val ≤ 3 := fun _ => hs _
  have hz : ∀ k, (z k).val ≤ 3 := fun k => spliceDigits_le u v k hud hvd
  have bounded : atTop.IsBoundedUnder (· ≤ ·) (oneSidedHeight z) :=
    ⟨5, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall (fun k => (oneSidedHeight_bounds z hz k).2)⟩
  have cobounded : atTop.IsCoboundedUnder (· ≤ ·) (oneSidedHeight z) :=
    Filter.IsBoundedUnder.isCoboundedUnder_le
      ⟨1, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall (fun k => (oneSidedHeight_bounds z hz k).1)⟩
  refine ⟨z,hz,le_antisymm ?_ ?_⟩
  · refine (Filter.limsup_le_iff' cobounded bounded).2 ?_
    intro y hy
    obtain ⟨M,_,hM⟩ := radius_error_small (y-t) (sub_pos.mpr hy)
    let N := max 20 M
    have hN20 : 20 ≤ N := le_max_left _ _
    have hNE : (2 : ℝ)/4^(N/2) < y-t :=
      (error_antitone (le_max_right _ _)).trans_lt hM
    refine Filter.eventually_atTop.2 ⟨max 41 (start N+N),?_⟩
    intro n hn
    have hnS : start N+N ≤ n := (le_max_right _ _).trans hn
    have hnN : N ≤ n := by omega
    have hn41 : 41 ≤ n := (le_max_left _ _).trans hn
    by_cases hm : ∃ k, n ≤ mark k+N ∧ mark k ≤ n+N
    · obtain ⟨k,hl,hr⟩ := hm
      rcases splice_matches_near_mark u v n N k hnS hl hr with mid | left | right
      · have H := (abs_le.mp (oneSidedHeight_cmp z n N u v (pq 3) hnN
          mid.2.1 mid.2.2.1 mid.2.2.2)).2
        change oneSidedHeight z n - ((3 : ℝ) + value 0 u + value 0 v) ≤ _ at H
        rw [hcenter] at H
        linarith
      · obtain ⟨j,_,hm⟩ := left
        have H := (abs_le.mp (oneSidedHeight_cmp z n N (fun l => u (j+1+l))
          (toward u v j) (u j) hnN hm.1 hm.2.1 hm.2.2)).2
        have hd : u j = s (-((j : ℤ)+1)) := by
          dsimp [u,outwardLeft]
          congr 1
        rw [show (fun l => u (j+1+l)) = outwardLeft s (-((j : ℤ)+1)) by
          exact stream_left_far s j,
          show toward u v j = outwardRight s (-((j : ℤ)+1)) by
            exact stream_toward_left s (by exact h0) j, hd] at H
        have Q := noncentral_bound s hs fixed bans (-((j : ℤ)+1)) (by omega)
        linarith
      · obtain ⟨j,_,hm⟩ := right
        have H := (abs_le.mp (oneSidedHeight_cmp z n N (toward v u j)
          (fun l => v (j+1+l)) (v j) hnN hm.1 hm.2.1 hm.2.2)).2
        have hd : v j = s ((j : ℤ)+1) := by
          dsimp [v,outwardRight]
          congr 1
          omega
        rw [show (fun l => v (j+1+l)) = outwardRight s ((j : ℤ)+1) by
          exact stream_right_far s j,
          show toward v u j = outwardLeft s ((j : ℤ)+1) by
            exact stream_toward_right s (by exact h0) j, hd] at H
        have Q := noncentral_bound s hs fixed bans ((j : ℤ)+1) (by omega)
        linarith
    · have far : ¬ ∃ k, n ≤ mark k+20 ∧ mark k ≤ n+20 := by
        rintro ⟨k,a,b⟩
        exact hm ⟨k,by omega,by omega⟩
      have hw := away_bound u v hud hvd hu hv n hn41 far
      change oneSidedHeight z n ≤ _ at hw
      linarith [error_antitone hnN]
  · refine (Filter.le_limsup_iff' cobounded bounded).2 ?_
    intro y hy
    obtain ⟨N,_,hN⟩ := radius_error_small (t-y) (sub_pos.mpr hy)
    rw [Filter.frequently_atTop]
    intro n
    let k := max n N
    have hkn : n ≤ k := le_max_left _ _
    have hkN : N ≤ k := le_max_right _ _
    have hrad : N ≤ radius k := by unfold radius; omega
    obtain ⟨a,b,c⟩ := splice_matches_mark u v k N hrad
    have hmk := mark_ge k
    have H := (abs_le.mp (oneSidedHeight_cmp z (mark k) N u v (pq 3)
      (hkN.trans hmk) a b c)).1
    change _ ≤ oneSidedHeight z (mark k) - ((3 : ℝ) + value 0 u + value 0 v) at H
    rw [hcenter] at H
    exact ⟨mark k,hkn.trans hmk,by linarith⟩

#print axioms chronological_avoids_direction
#print axioms away_bound
#print axioms perron_of_outward_rooted
end Berstein.OutwardSplice
