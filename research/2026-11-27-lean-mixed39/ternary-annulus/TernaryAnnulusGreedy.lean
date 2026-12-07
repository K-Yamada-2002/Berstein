import TernaryAnnulusPrefixes
import OutwardSharpLex

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.OutwardGuard

/-- A locally greedy maximum of the alternating digit order dominates
every competing legal continuation. Extending the locally chosen word
to a legal infinite path is separate from checking these comparisons. -/
theorem greedy_is_upper (g u : ℕ → PartialQuotient)
    (priority : ∀ n, (∀ i < n, u i = g i) →
      if n % 2 = 0 then (g n).val ≤ (u n).val else (u n).val ≤ (g n).val) :
    value 0 u ≤ value 0 g := by
  classical
  by_cases same : u = g
  · rw [same]
  · have existence : ∃ n, u n ≠ g n := by
      by_contra! deny
      exact same (funext deny)
    let n := Nat.find existence
    have diff : u n ≠ g n := Nat.find_spec existence
    have unequal : (u n).val ≠ (g n).val := fun h => diff (Subtype.ext h)
    have agree : ∀ i < n, u i = g i := by
      intro i h
      by_contra contra
      exact (Nat.not_le_of_gt h) (Nat.find_min' existence contra)
    have cmp := priority n agree
    apply value_le_of_first_difference _ _ n agree
    by_cases parity : n%2 = 0
    · rw [if_pos parity] at cmp ⊢
      omega
    · rw [if_neg parity] at cmp ⊢
      omega

/-- The corresponding bound for an alternating-order minimum. -/
theorem greedy_is_lower (g u : ℕ → PartialQuotient)
    (priority : ∀ n, (∀ i < n, u i = g i) →
      if n % 2 = 0 then (u n).val ≤ (g n).val else (g n).val ≤ (u n).val) :
    value 0 g ≤ value 0 u := by
  classical
  by_cases same : u = g
  · rw [same]
  · have existence : ∃ n, u n ≠ g n := by
      by_contra! deny
      exact same (funext deny)
    let n := Nat.find existence
    have diff : u n ≠ g n := Nat.find_spec existence
    have unequal : (u n).val ≠ (g n).val := fun h => diff (Subtype.ext h)
    have agree : ∀ i < n, u i = g i := by
      intro i h
      by_contra contra
      exact (Nat.not_le_of_gt h) (Nat.find_min' existence contra)
    have cmp := priority n agree
    apply value_le_of_first_difference _ _ n (fun i h => (agree i h).symm)
    by_cases parity : n%2 = 0
    · rw [if_pos parity] at cmp ⊢
      omega
    · rw [if_neg parity] at cmp ⊢
      omega

#print axioms greedy_is_upper
#print axioms greedy_is_lower
end Berstein.TernaryAnnulus.Bands
