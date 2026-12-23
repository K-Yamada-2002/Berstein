import RightGuardArms

namespace Berstein.ProtectedRightGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases

def padAt (v : Nat → PartialQuotient) (N i : Nat) : PartialQuotient :=
  if i < N then v i else two

theorem padAt_digits (v : Nat → PartialQuotient) (h : ∀ i, (v i).val ≤ 3) (N : Nat) :
    ∀ i, (padAt v N i).val ≤ 3 := by
  intro i
  unfold padAt
  split
  · exact h i
  · decide

/-- The first two bans do not use 2, and the third does not end in 2.
So a constant 2 padding cannot make an occurrence that reaches the padding. -/
theorem padAt_legal (l r : List Nat) (c : ℚ) (v : Nat → PartialQuotient) (q N : Nat)
    (hv : ∀ k, Avoids (mkProfile l r c) (((pref v k).map Subtype.val).drop q)) :
    ∀ k, Avoids (mkProfile l r c) (((pref (padAt v N) k).map Subtype.val).drop q) := by
  intro k i hi b hb eq
  have bl : b.length = 5 := by
    simp [mkProfile,protectedBans] at hb
    rcases hb with rfl | rfl | rfl <;> rfl
  have bz : b[4]'(by omega) ≠ 2 := by
    simp [mkProfile,protectedBans] at hb
    rcases hb with rfl | rfl | rfl <;> simp
  have eq' : (((((pref (padAt v N) k).map Subtype.val).drop q).drop i).take 5) = b := by
    simpa only [bl] using eq
  have last := congrArg (fun w : List Nat => w[4]?) eq'
  have n₅ : q+i+5 ≤ k := by
    have e := congrArg List.length eq'
    simp only [List.length_take, List.length_drop, List.length_map, prefix_length, bl] at e
    omega
  have d : (padAt v N (q+i+4)).val = b[4]'(by omega) := by
    have ct : 4 < (((((pref (padAt v N) k).map Subtype.val).drop q).drop i).take 5).length := by
      rw [eq',bl]; decide
    rw [List.getElem?_eq_getElem ct, List.getElem?_eq_getElem (show 4 < b.length by omega)] at last
    injection last with m
    simpa only [List.getElem_take,List.getElem_drop,pref,List.getElem_map,List.getElem_range,
      Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using m
  have endBefore : q+i+4 < N := by
    by_contra! e
    exact bz (d.symm.trans (by rw [padAt, if_neg (Nat.not_lt.mpr e)]; rfl))
  have equal :
      (((((pref (padAt v N) k).map Subtype.val).drop q).drop i).take 5) =
        (((((pref v k).map Subtype.val).drop q).drop i).take 5) := by
    apply List.ext_getElem (by simp)
    intro j hj hj'
    have j5 : j < 5 := by rw [eq',bl] at hj; exact hj
    simp only [List.getElem_take,List.getElem_drop,pref,List.getElem_map,List.getElem_range]
    rw [padAt, if_pos (by omega)]
  have ilt : i < (((pref v k).map Subtype.val).drop q).length := by
    simp; omega
  exact hv k i ilt b hb (by simpa only [bl] using equal.symm.trans eq')

#print axioms padAt_legal
end Berstein.ProtectedRightGuard
