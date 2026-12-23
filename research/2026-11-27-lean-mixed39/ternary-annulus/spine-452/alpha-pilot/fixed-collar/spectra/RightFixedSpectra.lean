import RightSpliceGeometry
import PerronClassical
import Berstein.Markov

namespace Berstein.RightProtectedSplice
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.ProtectedRightGuard Berstein.Splice20 Filter

private theorem unchanged_head (w : Nat → PartialQuotient) (n N : Nat) (h : n ≤ N) :
    pref (padAt w N) n = pref w n := by
  apply List.map_congr_left
  intro i hi
  exact if_pos ((List.mem_range.mp hi).trans_le h)

private theorem center_eq (u v : Nat → PartialQuotient) :
    ((Berstein.ProtectedRightGuard.rooted u v 0).val : ℝ) = 3 := by rfl

/-- A fixed-collar witness has a real ternary two-sided maximum and a
constructive one-sided Perron limsup at the same value. The splice uses
larger copied blocks, not an unproved equivalence of interiors. -/
def CollarBound (l r : List Nat) (c : ℚ) : Prop :=
  ∀ u v : Nat → PartialQuotient,
    (∀ i, (u i).val ≤ 3) → (∀ i, (v i).val ≤ 3) →
    (pref u l.length).map Subtype.val = l → (pref v r.length).map Subtype.val = r →
    (∀ k, Avoids (mkProfile l r c) (((pref u k).map Subtype.val).drop (l.length-4))) →
    (∀ k, Avoids (mkProfile l r c) (((pref v k).map Subtype.val).drop (r.length-4))) →
    ∀ j : Int, j ≠ 0 →
      (((rooted u v j).val : ℝ) + value 0 (outwardLeft (rooted u v) j) +
        value 0 (outwardRight (rooted u v) j)) ≤ (c : ℝ)

theorem both_of_padding (C : Nat) (u v : Nat → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    {t : ℝ} (ht : 2 < t)
    (center : (3 : ℝ) + value 0 u + value 0 v = t)
    (peak : ∀ j : Int, j ≠ 0 →
      ((rooted u v j).val : ℝ) + value 0 (outwardLeft (rooted u v) j) +
        value 0 (outwardRight (rooted u v) j) ≤ t)
    (refPeak : ∀ k : Nat, let N := radius C k; ∀ j : Int, j ≠ 0 →
      ((rooted (padAt u N) (padAt v N) j).val : ℝ) +
        value 0 (outwardLeft (rooted (padAt u N) (padAt v N)) j) +
        value 0 (outwardRight (rooted (padAt u N) (padAt v N)) j) ≤ t) :
    (∃ s : BiSequence, (∀ j, (s j).val ≤ 3) ∧ BddAbove (Set.range (localValue s)) ∧
        t = markovValue s) ∧ t ∈ Berstein.Perron.classicalSpectrum := by
  let S := rooted u v
  have hS := rooted_digits u v hu hv
  have LE (j : Int) : leftDigits S j = outwardLeft S j := by
    funext i; unfold leftDigits outwardLeft; congr 1; omega
  have RE (j : Int) : rightDigits S j = outwardRight S j := by
    funext i; unfold rightDigits outwardRight; congr 1; omega
  have sc : localValue S 0 = t := by
    rw [localValue, LE, RE, show ((S 0).val : ℝ) = 3 from center_eq u v]
    simpa [S,out_left,out_right] using center
  have dominant (j : Int) : localValue S j ≤ localValue S 0 := by
    by_cases H : j = 0
    · simp [H]
    rw [sc,localValue,LE,RE]
    exact peak j H
  refine ⟨⟨S, hS, ⟨localValue S 0, ?_⟩, sc.symm.trans (markovValue_eq_of_dominant S 0 dominant).symm⟩, ?_⟩
  · rintro x ⟨j,rfl⟩
    exact dominant j
  apply Berstein.Perron.perron_gt_two_subset_classical ht
  let z := splice C u v
  have hz := splice_digits C u v hu hv
  have hi : atTop.IsBoundedUnder (· ≤ ·) (oneSidedHeight z) :=
    ⟨5, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall (fun n => (oneSidedHeight_bounds z hz n).2)⟩
  have lo : atTop.IsCoboundedUnder (· ≤ ·) (oneSidedHeight z) :=
    Filter.IsBoundedUnder.isCoboundedUnder_le
      ⟨1, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall (fun n => (oneSidedHeight_bounds z hz n).1)⟩
  refine ⟨z,hz,le_antisymm ?_ ?_⟩
  · apply (Filter.limsup_le_iff' lo hi).2
    intro y hy
    obtain ⟨R,_,err⟩ := radius_error_small (y-t) (by linarith)
    refine Filter.eventually_atTop.2 ⟨start C R+R,?_⟩
    intro n hn
    have rN : R ≤ n := by omega
    let k := owner C n
    let j := (n : Int)-mark C k
    have rk : R ≤ k := late_owner C n R (by omega)
    by_cases jq : j = 0
    · have E : n = mark C k := by omega
      have m := matches_mark C u v k R (by unfold radius; omega)
      rw [← E] at m
      have h := (abs_le.mp (oneSidedHeight_cmp z n R u v three rN m.1 m.2.1 m.2.2)).2
      change oneSidedHeight z n - ((3 : ℝ)+value 0 u+value 0 v) ≤ _ at h
      linarith
    · let a := ref C u v k
      have P := refPeak k j jq
      change (((a j).val : ℝ) + value 0 (outwardLeft a j) + value 0 (outwardRight a j)) ≤ _ at P
      have m := matches_ref C u v n R hn
      have h := (abs_le.mp (oneSidedHeight_cmp z n R _ _ _ rN m.1 m.2.1 m.2.2)).2
      change oneSidedHeight z n -
        (((a j).val : ℝ) + value 0 (outwardLeft a j) + value 0 (outwardRight a j)) ≤ _ at h
      linarith
  · apply (Filter.le_limsup_iff' lo hi).2
    intro y hy
    obtain ⟨R,_,err⟩ := radius_error_small (t-y) (by linarith)
    apply Filter.frequently_atTop.mpr
    intro n
    let k := max n R
    have kr : R ≤ k := le_max_right _ _
    have kn : n ≤ k := le_max_left _ _
    have m := matches_mark C u v k R (by unfold radius; omega)
    have km : k ≤ mark C k := (self_le_start C k).trans (mark_in_slot C k).1
    have h := (abs_le.mp (oneSidedHeight_cmp z (mark C k) R u v three (kr.trans km) m.1 m.2.1 m.2.2)).1
    change _ ≤ oneSidedHeight z (mark C k) - ((3 : ℝ)+value 0 u+value 0 v) at h
    exact ⟨mark C k,kn.trans km,by linarith⟩

theorem both_of_guard (l r : List Nat) (c : ℚ) (bound : CollarBound l r c)
    (u v : Nat → PartialQuotient) (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (hl : (pref u l.length).map Subtype.val = l) (hr : (pref v r.length).map Subtype.val = r)
    (lu : ∀ k, Avoids (mkProfile l r c) (((pref u k).map Subtype.val).drop (l.length-4)))
    (lv : ∀ k, Avoids (mkProfile l r c) (((pref v k).map Subtype.val).drop (r.length-4)))
    {t : ℝ} (ct : (c : ℝ) ≤ t) (ht : 2 < t)
    (center : (3 : ℝ) + value 0 u + value 0 v = t) :
    (∃ s : BiSequence, (∀ j, (s j).val ≤ 3) ∧ BddAbove (Set.range (localValue s)) ∧
        t = markovValue s) ∧ t ∈ Berstein.Perron.classicalSpectrum := by
  let C := max l.length r.length
  apply both_of_padding C u v hu hv ht center
  · intro j hj
    exact (bound u v hu hv hl hr lu lv j hj).trans ct
  · intro k
    dsimp only
    intro j hj
    let N := radius C k
    have hn : C ≤ N := by unfold N radius; omega
    have ul : (pref (padAt u N) l.length).map Subtype.val = l := by
      rw [unchanged_head _ _ _ (by dsimp [C] at hn; omega),hl]
    have vr : (pref (padAt v N) r.length).map Subtype.val = r := by
      rw [unchanged_head _ _ _ (by dsimp [C] at hn; omega),hr]
    change ((rooted (padAt u N) (padAt v N) j).val : ℝ) + _ + _ ≤ t
    exact (bound _ _ (padAt_digits u hu N) (padAt_digits v hv N) ul vr
      (padAt_legal l r c u (l.length-4) N lu)
      (padAt_legal l r c v (r.length-4) N lv) j hj).trans ct

theorem fixed_collar_bound (l r : List Nat) (c : ℚ) (xs : List (Int × String))
    (pass : checkAll (mkProfile l r c) xs = true) : CollarBound l r c := by
  intro u v hu hv hl hr lu lv j hj
  exact all_noncentral l r c xs pass (rooted u v) (rooted_digits u v hu hv)
    (rooted_fixed (mkProfile l r c) u v hl hr) (from_arm_collars l r c u v lu lv) j hj

theorem both_of_collar (l r : List Nat) (c : ℚ) (xs : List (Int × String))
    (pass : checkAll (mkProfile l r c) xs = true)
    (u v : Nat → PartialQuotient) (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (hl : (pref u l.length).map Subtype.val = l) (hr : (pref v r.length).map Subtype.val = r)
    (lu : ∀ k, Avoids (mkProfile l r c) (((pref u k).map Subtype.val).drop (l.length-4)))
    (lv : ∀ k, Avoids (mkProfile l r c) (((pref v k).map Subtype.val).drop (r.length-4)))
    {t : ℝ} (ct : (c : ℝ) ≤ t) (ht : 2 < t)
    (center : (3 : ℝ) + value 0 u + value 0 v = t) :
    (∃ s : BiSequence, (∀ j, (s j).val ≤ 3) ∧ BddAbove (Set.range (localValue s)) ∧
        t = markovValue s) ∧ t ∈ Berstein.Perron.classicalSpectrum :=
  both_of_guard l r c (fixed_collar_bound l r c xs pass) u v hu hv hl hr lu lv ct ht center

#print axioms both_of_padding
#print axioms both_of_guard
#print axioms both_of_collar
end Berstein.RightProtectedSplice
