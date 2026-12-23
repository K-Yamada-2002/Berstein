import SecondGreedy

namespace Berstein.SecondGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.Pad20 Berstein.PeriodicLabels

/-- The formal first-difference comparison. The legality input can come
from a finite portion of one arm before crossing the marked digit. Here
no assumption is made on the admissibility of either later tail. -/
theorem greedy_bound_of_legal_difference (p : Profile) (a : Label) (s : ℕ → PartialQuotient)
    (nonempty : ∀ b ∈ p.bans, b ≠ [])
    (hp : 0 < a.per.length) (receipt : greedyReceipt p a = true)
    (n : ℕ) (hn : 24 ≤ n) (hs : (s n).val ≤ 3)
    (hprefix : ∀ i < n, s i = digit a i) (hneq : s n ≠ digit a n)
    (window : Avoids p (trialWindow a n (s n).val)) :
    value 0 s ≤ val a := by
  have hval : (s n).val ≠ (digit a n).val := fun h => hneq (Subtype.ext h)
  have hh : (s n).val ∈ [1,2,3] := by
    have hp := (s n).property
    simp only [List.mem_cons,List.not_mem_nil,or_false]
    omega
  have hbad : favored n (s n).val (digit a n).val ≠ true := by
    intro q
    obtain ⟨b,hb,hs⟩ := favored_would_violate p a hp receipt n _ hn hh q
    exact (avoids_iff_infix p _ nonempty).1 window b hb hs.isInfix
  apply value_le_of_first_difference _ _ n hprefix
  by_cases he : n%2 = 0
  · rw [if_pos he]
    have H : ¬ (s n).val < (digit a n).val := by
      intro hv
      apply hbad
      simp [favored,he,hv]
    exact Nat.lt_of_le_of_ne (Nat.le_of_not_gt H) (Ne.symm hval)
  · rw [if_neg he]
    have H : ¬ (digit a n).val < (s n).val := by
      intro hv
      apply hbad
      simp [favored,he,hv]
    exact Nat.lt_of_le_of_ne (Nat.le_of_not_gt H) hval

#print axioms tailMap_le_parity
#print axioms value_le_of_first_difference
#print axioms greedy_bound_of_legal_difference
end Berstein.SecondGuard
