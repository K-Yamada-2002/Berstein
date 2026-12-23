import AnnulusTemplate

namespace Berstein.RightAnnulusWindow
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.ProtectedRightGuard Berstein.RightProtectedSplice

theorem reference_collar_bound (T : Template) (n : Nat) (c : ℚ) (xs : List (Int × String))
    (checks : checkAll (T.profile (min n 5) c) xs = true) :
    CollarBound (T.profile n c).leftRoot (T.profile n c).rightRoot c := by
  by_cases h : n ≤ 5
  · have hp : checkAll (T.profile n c) xs = true := by simpa only [min_eq_left h] using checks
    exact fixed_collar_bound _ _ c xs hp
  · exact template_collar_bound T n (by omega) c xs (by simpa only [min_eq_right (show 5 ≤ n by omega)] using checks)

/-- All-scale noncentral bound plus constructive splice, once a spectral
height is realized by the ordered fixed template with legal collars.
Real-row construction and coverage of physical intervals are not premises
that this guard module can discharge. -/
theorem template_height_both (T : Template) (n : Nat) (c : ℚ) (xs : List (Int × String))
    (checks : checkAll (T.profile (min n 5) c) xs = true)
    (u v : Nat → PartialQuotient) (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (ul : (pref u (T.profile n c).leftRoot.length).map Subtype.val = (T.profile n c).leftRoot)
    (vr : (pref v (T.profile n c).rightRoot.length).map Subtype.val = (T.profile n c).rightRoot)
    (lu : ∀ k, Avoids (T.profile n c)
      (((pref u k).map Subtype.val).drop ((T.profile n c).leftRoot.length-4)))
    (lv : ∀ k, Avoids (T.profile n c)
      (((pref v k).map Subtype.val).drop ((T.profile n c).rightRoot.length-4)))
    {t : ℝ} (ct : (c : ℝ) ≤ t) (ht : 2 < t)
    (center : (3 : ℝ) + value 0 u + value 0 v = t) :
    (∃ s : BiSequence, (∀ j, (s j).val ≤ 3) ∧ BddAbove (Set.range (localValue s)) ∧
      t = markovValue s) ∧ t ∈ Berstein.Perron.classicalSpectrum :=
  both_of_guard _ _ c (reference_collar_bound T n c xs checks) u v hu hv ul vr lu lv ct ht center

#print axioms reference_collar_bound
#print axioms template_height_both
end Berstein.RightAnnulusWindow
