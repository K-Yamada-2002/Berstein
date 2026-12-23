import OutwardGrowingMatch
import R46GrowingArms
import PerronClassical

/-! Growing pads let an arbitrary late fixed-radius window be compared
to one rooted (not globally symmetrized) two-sided witness. Thus the
noncentral guard from the radius-32 rational check, applies in
the one-sided construction without a global ban across the joins. -/
namespace Berstein.R46Splice
open Berstein.GrowingSplice
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.OutwardGuard Berstein.PrefixPath Berstein.Splice20 Filter
set_option maxHeartbeats 600000

theorem bound_rooted_reference (u v : ℕ → PartialQuotient)
    (hud : ∀ i, (u i).val ≤ 3) (hvd : ∀ i, (v i).val ≤ 3)
    (ul : (pref u Berstein.R46Guard.profile.leftRoot.length).map Subtype.val = Berstein.R46Guard.profile.leftRoot)
    (vr : (pref v Berstein.R46Guard.profile.rightRoot.length).map Subtype.val = Berstein.R46Guard.profile.rightRoot)
    (hu : ∀ n, Avoids Berstein.R46Guard.profile ((pref u n).map Subtype.val))
    (hv : ∀ n, Avoids Berstein.R46Guard.profile ((pref v n).map Subtype.val))
    (c : ℤ) (hc : c ≠ 0) :
    (((rooted u v c).val : ℝ) + value 0 (outwardLeft (rooted u v) c) +
      value 0 (outwardRight (rooted u v) c)) ≤ (Berstein.R46Guard.profile.cap : ℝ) :=
  Berstein.R46Guard.noncentral _ (root_ternary u v hud hvd) (root_fixed Berstein.R46Guard.profile u v ul vr)
    (rooted_windows Berstein.R46Guard.profile u v Berstein.R46Guard.ne hu hv) c hc

theorem compare_far (u v : ℕ → PartialQuotient)
    (hud : ∀ i, (u i).val ≤ 3) (hvd : ∀ i, (v i).val ≤ 3)
    (ul : (pref u Berstein.R46Guard.profile.leftRoot.length).map Subtype.val = Berstein.R46Guard.profile.leftRoot)
    (vr : (pref v Berstein.R46Guard.profile.rightRoot.length).map Subtype.val = Berstein.R46Guard.profile.rightRoot)
    (hu : ∀ n, Avoids Berstein.R46Guard.profile ((pref u n).map Subtype.val))
    (hv : ∀ n, Avoids Berstein.R46Guard.profile ((pref v n).map Subtype.val))
    (n R k : ℕ) (hR : R ≤ n) (hk : R ≤ k)
    (hl : Berstein.GrowingSplice.mark k < n-R) (hr : n+R < Berstein.GrowingSplice.mark (k+1)) :
    oneSidedHeight (Berstein.GrowingSplice.spliceDigits u v) n ≤ (Berstein.R46Guard.profile.cap : ℝ) + 2/4^(R/2) := by
  by_cases h : n+R < Berstein.GrowingSplice.start (k+1)
  · let c : ℤ := (n : ℤ)-Berstein.GrowingSplice.mark k
    let a := rooted u (padded v k)
    have hm : Matches (Berstein.GrowingSplice.spliceDigits u v) n R (a c)
        (outwardLeft a c) (outwardRight a c) := by
      apply matches_of_int_window _ _ n R hR c
      intro j jl jr
      let q := ((n : ℤ)+j).toNat
      have qeq : (q : ℤ) = (n : ℤ)+j := Int.toNat_of_nonneg (by omega)
      have H := right_reference u v k q (by omega) (by omega)
      change Berstein.GrowingSplice.spliceDigits u v q = a (c+j)
      rw [H]
      simp only [a,c,qeq]
      congr 1
      omega
    have H := (abs_le.mp (oneSidedHeight_cmp _ n R _ _ _ hR hm.1 hm.2.1 hm.2.2)).2
    have vv : (pref (padded v k) Berstein.R46Guard.profile.rightRoot.length).map Subtype.val = Berstein.R46Guard.profile.rightRoot := by
      rw [padded_pref v k _ (by unfold Berstein.GrowingSplice.radius; norm_num [Berstein.R46Guard.profile]; omega),vr]
    have B := bound_rooted_reference u (padded v k) hud (padded_le _ _ hvd)
      ul vv hu (padded_legal v k hv) c (by dsimp [c]; omega)
    linarith
  · let c : ℤ := (n : ℤ)-Berstein.GrowingSplice.mark (k+1)
    let a := rooted (padded u (k+1)) v
    have hm : Matches (Berstein.GrowingSplice.spliceDigits u v) n R (a c)
        (outwardLeft a c) (outwardRight a c) := by
      apply matches_of_int_window _ _ n R hR c
      intro j jl jr
      let q := ((n : ℤ)+j).toNat
      have qeq : (q : ℤ) = (n : ℤ)+j := Int.toNat_of_nonneg (by omega)
      have qlo : sepStart k ≤ q := by
        have e := sep_end k
        have enough : 2*R ≤ sepLen k := by unfold sepLen; omega
        omega
      have H := left_reference u v k q qlo (by omega)
      change Berstein.GrowingSplice.spliceDigits u v q = a (c+j)
      rw [H]
      simp only [a,c,qeq]
      congr 1
      omega
    have H := (abs_le.mp (oneSidedHeight_cmp _ n R _ _ _ hR hm.1 hm.2.1 hm.2.2)).2
    have uu : (pref (padded u (k+1)) Berstein.R46Guard.profile.leftRoot.length).map Subtype.val = Berstein.R46Guard.profile.leftRoot := by
      rw [padded_pref u (k+1) _ (by unfold Berstein.GrowingSplice.radius; norm_num [Berstein.R46Guard.profile]; omega),ul]
    have B := bound_rooted_reference (padded u (k+1)) v (padded_le _ _ hud) hvd
      uu vr (padded_legal u (k+1) hu) hv c (by dsimp [c]; omega)
    linarith

theorem perron_of_arms (u v : ℕ → PartialQuotient)
    (hud : ∀ i, (u i).val ≤ 3) (hvd : ∀ i, (v i).val ≤ 3)
    (ul : (pref u Berstein.R46Guard.profile.leftRoot.length).map Subtype.val = Berstein.R46Guard.profile.leftRoot)
    (vr : (pref v Berstein.R46Guard.profile.rightRoot.length).map Subtype.val = Berstein.R46Guard.profile.rightRoot)
    (hu : ∀ n, Avoids Berstein.R46Guard.profile ((pref u n).map Subtype.val))
    (hv : ∀ n, Avoids Berstein.R46Guard.profile ((pref v n).map Subtype.val))
    (t : ℝ) (ht : (Berstein.R46Guard.profile.cap : ℝ) ≤ t)
    (hcenter : (3 : ℝ) + value 0 u + value 0 v = t) :
    t ∈ ternaryPerronSpectrum := by
  let s := rooted u v
  let z := Berstein.GrowingSplice.spliceDigits u v
  have h0 : s 0 = Berstein.Splice20.pq 3 := by
    change rooted u v 0 = _
    rw [root_center]
    rfl
  have hs := root_ternary u v hud hvd
  have fixed := root_fixed Berstein.R46Guard.profile u v ul vr
  have bans := rooted_windows Berstein.R46Guard.profile u v Berstein.R46Guard.ne hu hv
  have zn : ∀ k, (z k).val ≤ 3 := fun k => Berstein.GrowingSplice.spliceDigits_le u v k hud hvd
  have hL : outwardLeft s 0 = u := root_left u v
  have hR : outwardRight s 0 = v := root_right u v
  have bounded : atTop.IsBoundedUnder (· ≤ ·) (oneSidedHeight z) :=
    ⟨5, by
      rw [Filter.eventually_map]
      exact Filter.Eventually.of_forall (fun k => (oneSidedHeight_bounds z zn k).2)⟩
  have cobounded : atTop.IsCoboundedUnder (· ≤ ·) (oneSidedHeight z) :=
    Filter.IsBoundedUnder.isCoboundedUnder_le
      ⟨1, by
        rw [Filter.eventually_map]
        exact Filter.Eventually.of_forall (fun k => (oneSidedHeight_bounds z zn k).1)⟩
  refine ⟨z,zn,le_antisymm ?_ ?_⟩
  · refine (Filter.limsup_le_iff' cobounded bounded).2 ?_
    intro y hy
    obtain ⟨N,_,hNE⟩ := radius_error_small (y-t) (sub_pos.mpr hy)
    refine Filter.eventually_atTop.2 ⟨Berstein.GrowingSplice.start (N+1) + N + 21,?_⟩
    intro n hn
    have hsN : Berstein.GrowingSplice.start N + N ≤ n := by
      have p : Berstein.GrowingSplice.start N ≤ Berstein.GrowingSplice.start (N+1) := Berstein.GrowingSplice.strict_start.monotone (Nat.le_succ N)
      omega
    have hnN : N ≤ n := by omega
    by_cases m : ∃ k, n ≤ Berstein.GrowingSplice.mark k+N ∧ Berstein.GrowingSplice.mark k ≤ n+N
    · obtain ⟨k,l,r⟩ := m
      rcases Berstein.GrowingSplice.splice_matches_near_mark u v n N k hsN l r with mid | left | right
      · have H := (abs_le.mp (oneSidedHeight_cmp z n N u v (Berstein.GrowingSplice.pq 3) hnN
          mid.2.1 mid.2.2.1 mid.2.2.2)).2
        change oneSidedHeight z n - ((3 : ℝ) + value 0 u + value 0 v) ≤ _ at H
        rw [hcenter] at H
        linarith
      · obtain ⟨j,_,hm⟩ := left
        have H := (abs_le.mp (oneSidedHeight_cmp z n N (fun l => u (j+1+l))
          (Berstein.GrowingSplice.toward u v j) (u j) hnN hm.1 hm.2.1 hm.2.2)).2
        have eL := stream_left_far s j
        have eR := stream_toward_left s h0 j
        rw [hL] at eL eR
        rw [hR] at eR
        have e : u j = s (-((j : ℤ)+1)) := by
          rw [← hL]
          simp [outwardLeft]
        change Berstein.GrowingSplice.toward u v j = outwardRight s (-((j : ℤ)+1)) at eR
        rw [eL,eR,e] at H
        have B := Berstein.R46Guard.noncentral s hs fixed bans (-((j : ℤ)+1)) (by omega)
        linarith
      · obtain ⟨j,_,hm⟩ := right
        have H := (abs_le.mp (oneSidedHeight_cmp z n N (Berstein.GrowingSplice.toward v u j)
          (fun l => v (j+1+l)) (v j) hnN hm.1 hm.2.1 hm.2.2)).2
        have eL := stream_toward_right s h0 j
        have eR := stream_right_far s j
        rw [hR] at eL eR
        rw [hL] at eL
        have e : v j = s ((j : ℤ)+1) := by
          rw [← hR]
          simp [outwardRight]
        change Berstein.GrowingSplice.toward v u j = outwardLeft s ((j : ℤ)+1) at eL
        rw [eL,eR,e] at H
        have B := Berstein.R46Guard.noncentral s hs fixed bans ((j : ℤ)+1) (by omega)
        linarith
    · obtain ⟨k,l,r⟩ := between_radius n N (by omega) m
      have hk : N ≤ k := by
        by_contra! hk
        have a : Berstein.GrowingSplice.mark (k+1) < Berstein.GrowingSplice.start (k+2) := (Berstein.GrowingSplice.mark_in_block (k+1)).2
        have b : Berstein.GrowingSplice.start (k+2) ≤ Berstein.GrowingSplice.start (N+1) := Berstein.GrowingSplice.strict_start.monotone (by omega)
        omega
      have H := compare_far u v hud hvd ul vr hu hv n N k hnN hk l r
      change oneSidedHeight z n ≤ _ at H
      linarith
  · refine (Filter.le_limsup_iff' cobounded bounded).2 ?_
    intro y hy
    obtain ⟨N,_,hN⟩ := radius_error_small (t-y) (sub_pos.mpr hy)
    rw [Filter.frequently_atTop]
    intro n
    let k := max n N
    have hkn : n ≤ k := le_max_left _ _
    have hkN : N ≤ k := le_max_right _ _
    obtain ⟨a,b,c⟩ := Berstein.GrowingSplice.splice_matches_mark u v k N (by unfold Berstein.GrowingSplice.radius; omega)
    have hmk := Berstein.GrowingSplice.mark_ge k
    have H := (abs_le.mp (oneSidedHeight_cmp z (Berstein.GrowingSplice.mark k) N u v (Berstein.GrowingSplice.pq 3)
      (hkN.trans hmk) a b c)).1
    change _ ≤ oneSidedHeight z (Berstein.GrowingSplice.mark k) - ((3 : ℝ) + value 0 u + value 0 v) at H
    rw [hcenter] at H
    exact ⟨Berstein.GrowingSplice.mark k,hkn.trans hmk,by linarith⟩

#print axioms compare_far
#print axioms perron_of_arms
end Berstein.R46Splice
