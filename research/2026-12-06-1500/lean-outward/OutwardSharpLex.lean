import OutwardSharpGreedy

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.Pad20 Berstein.PeriodicLabels

theorem tailMap_le_parity (w : Word) (x y : ℝ)
    (hx : x ∈ Set.Icc 0 1) (hy : y ∈ Set.Icc 0 1)
    (h : if w.length % 2 = 0 then x ≤ y else y ≤ x) :
    tailMap w x ≤ tailMap w y := by
  induction w generalizing x y with
  | nil => simpa using h
  | cons a w ih =>
      have ha := one_le_partialQuotient a
      have hu := (tailMap_mem_Icc w hx).1
      have hv := (tailMap_mem_Icc w hy).1
      rw [tailMap_cons,tailMap_cons]
      apply (div_le_div_iff₀ (by linarith : 0 < (a.val : ℝ)+tailMap w x)
        (by linarith : 0 < (a.val : ℝ)+tailMap w y)).2
      simp only [one_mul]
      have hh : if w.length%2 = 0 then y ≤ x else x ≤ y := by
        by_cases he : w.length%2 = 0
        · have ho : (w.length+1)%2 ≠ 0 := by omega
          simpa [he,ho] using h
        · have ho : (w.length+1)%2 = 0 := by omega
          simpa [he,ho] using h
      linarith [ih y x hy hx hh]

theorem one_tail_le_of_next_lt (u v : ℕ → PartialQuotient) (n : ℕ)
    (h : (v n).val < (u n).val) :
    value 0 (fun k => u (n+k)) ≤ value 0 (fun k => v (n+k)) := by
  have formula (s : ℕ → PartialQuotient) : value 0 (fun k => s (n+k)) =
      1 / ((s n).val + value 0 (fun k => s (n+(1+k)))) := by
    rw [value_zero_eq_tailMap_prefix (fun k => s (n+k)) 1]
    simp [List.range_succ,tailMap]
  rw [formula u,formula v]
  have h1 := one_le_partialQuotient (u n)
  have h2 := one_le_partialQuotient (v n)
  have hu := value_zero_mem_Icc (fun k => u (n+(1+k)))
  have hv := value_zero_mem_Icc (fun k => v (n+(1+k)))
  have hd : ((v n).val : ℝ) + 1 ≤ ((u n).val : ℝ) := by exact_mod_cast (Nat.succ_le_of_lt h)
  apply (div_le_div_iff₀ (by linarith [hu.1] :
      0 < (u n).val + value 0 (fun k => u (n+(1+k)))) (by linarith [hv.1] :
      0 < (v n).val + value 0 (fun k => v (n+(1+k))))).2
  linarith [hu.1,hv.2]

theorem value_le_of_first_difference (u v : ℕ → PartialQuotient) (n : ℕ)
    (h : ∀ i < n, u i = v i)
    (order : if n % 2 = 0 then (v n).val < (u n).val
      else (u n).val < (v n).val) :
    value 0 u ≤ value 0 v := by
  have agree : pref u n = pref v n := by
    apply List.map_congr_left
    intro i hi
    exact h i (List.mem_range.mp hi)
  rw [value_zero_eq_tailMap_prefix u n, value_zero_eq_tailMap_prefix v n]
  change tailMap (pref u n) _ ≤ tailMap (pref v n) _
  rw [agree]
  apply tailMap_le_parity _ _ _ (value_zero_mem_Icc _) (value_zero_mem_Icc _)
  simp only [prefix_length]
  by_cases he : n%2 = 0
  · rw [if_pos he] at order ⊢
    exact one_tail_le_of_next_lt u v n order
  · rw [if_neg he] at order ⊢
    exact one_tail_le_of_next_lt v u n order

/-- The formal first-difference comparison. The legality input can come
from a finite portion of one arm before crossing the marked digit. Here
no assumption is made on the admissibility of either later tail. -/
theorem greedy_bound_of_legal_difference (p : Profile) (a : Label) (s : ℕ → PartialQuotient)
    (nonempty : ∀ b ∈ p.bans, b ≠ [])
    (hp : 0 < a.per.length) (receipt : greedyReceipt p a = true)
    (n : ℕ) (hn : 18 ≤ n) (hs : (s n).val ≤ 3)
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
end Berstein.OutwardGuard
