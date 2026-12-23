import RightGuardAll

namespace Berstein.ProtectedRightGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases

def rooted (u v : Nat → PartialQuotient) (j : Int) : PartialQuotient :=
  if j < 0 then u (-j-1).toNat
  else if j = 0 then three
  else v (j-1).toNat

theorem rooted_digits (u v : Nat → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3) :
    ∀ j, (rooted u v j).val ≤ 3 := by
  intro j
  unfold rooted
  split
  · exact hu _
  split
  · decide
  · exact hv _

theorem rooted_fixed (p : Profile) (u v : Nat → PartialQuotient)
    (hL : (pref u p.leftRoot.length).map Subtype.val = p.leftRoot)
    (hR : (pref v p.rightRoot.length).map Subtype.val = p.rightRoot) :
    ∀ j d, rootAt p j = some d → (rooted u v j).val = d := by
  intro j d h
  unfold rootAt at h
  unfold rooted
  by_cases z : j = 0
  · subst j
    simp at h
    subst d
    rfl
  · simp only [if_neg z] at h
    by_cases g : j < 0
    · simp only [if_pos g] at h ⊢
      have bound : (-j-1).toNat < p.leftRoot.length := (List.getElem?_eq_some_iff.mp h).choose
      rw [← hL] at h
      simp only [pref,List.getElem?_map,List.getElem?_range bound,Option.map_some,Option.some.injEq] at h
      exact h
    · simp only [if_neg g, if_neg z] at h ⊢
      have bound : (j-1).toNat < p.rightRoot.length := (List.getElem?_eq_some_iff.mp h).choose
      rw [← hR] at h
      simp only [pref,List.getElem?_map,List.getElem?_range bound,Option.map_some,Option.some.injEq] at h
      exact h

theorem right_slice (u v : Nat → PartialQuotient) (j : Int) (n : Nat)
    (hj : 0 < j) :
    window (fun k => (rooted u v k).val) j n =
      ((pref v ((j-1).toNat+n)).map Subtype.val).drop (j-1).toNat := by
  apply List.ext_getElem (by simp)
  intro i hi h'
  rw [window_get _ _ _ _ (by simpa using hi)]
  have h1 : ¬j+(i : Int) < 0 := by omega
  have h2 : j+(i : Int) ≠ 0 := by omega
  simp only [rooted, if_neg h1, if_neg h2, List.getElem_drop, pref,
    List.getElem_map, List.getElem_range]
  congr 2
  omega

theorem left_slice (u v : Nat → PartialQuotient) (j : Int) (n : Nat)
    (hj : j+(n : Int) ≤ 0) :
    (window (fun k => (rooted u v k).val) j n).reverse =
      ((pref u ((-j-n).toNat+n)).map Subtype.val).drop (-j-n).toNat := by
  apply List.ext_getElem (by simp)
  intro i hi h'
  have ri : i < n := by simpa using hi
  rw [List.getElem_reverse]
  simp only [window_length]
  rw [window_get _ _ _ _ (by omega)]
  have hneg : j+((n-1-i : Nat) : Int) < 0 := by omega
  simp only [rooted, if_pos hneg, List.getElem_drop, pref,
    List.getElem_map, List.getElem_range]
  congr 2
  omega

theorem no_ban_drop (p : Profile) (v : Nat → PartialQuotient) (q : Nat)
    (legal : ∀ k, Avoids p (((pref v k).map Subtype.val).drop q))
    (i : Nat) (hi : q ≤ i) (b : List Nat) (hb : b ∈ p.bans)
    (hn : 0 < b.length) :
    ((pref v (i+b.length)).map Subtype.val).drop i ≠ b := by
  have h := legal (i+b.length)
  have idx : i-q < (((pref v (i+b.length)).map Subtype.val).drop q).length := by
    simp; omega
  have H := h (i-q) idx b hb
  rw [List.drop_drop, show q+(i-q)=i by omega] at H
  intro eq
  rw [eq,List.take_length] at H
  exact H rfl

/-- All three frozen numerical bans are palindromic. The four-digit
collar is used exactly when a five-digit occurrence touches the extension. -/
theorem from_arm_collars (l r : List Nat) (c : ℚ) (u v : Nat → PartialQuotient)
    (hu : ∀ k, Avoids (mkProfile l r c) (((pref u k).map Subtype.val).drop (l.length-4)))
    (hv : ∀ k, Avoids (mkProfile l r c) (((pref v k).map Subtype.val).drop (r.length-4))) :
    NewBanFree (mkProfile l r c) (fun j => (rooted u v j).val) := by
  intro j b hb he eq
  have bl : b.length = 5 := by
    simp [mkProfile,protectedBans] at hb
    rcases hb with rfl | rfl | rfl <;> rfl
  have rev : b.reverse = b := by
    simp [mkProfile,protectedBans] at hb
    rcases hb with rfl | rfl | rfl <;> rfl
  rcases he with ⟨h1,h2⟩ | ⟨h1,h2⟩
  · have q : l.length-4 ≤ (-j-b.length).toNat := by
      change j < -(l.length : Int) at h1
      omega
    have eq' := congrArg List.reverse eq
    rw [left_slice u v _ _ h2, rev] at eq'
    exact no_ban_drop _ _ _ hu _ q b hb (by omega) eq'
  · have q : r.length-4 ≤ (j-1).toNat := by
      change (r.length : Int) < j+(b.length : Int)-1 at h2
      omega
    rw [right_slice u v _ _ h1] at eq
    exact no_ban_drop _ _ _ hv _ q b hb (by omega) eq

theorem out_left (u v : Nat → PartialQuotient) : outwardLeft (rooted u v) 0 = u := by
  funext i
  unfold outwardLeft rooted
  simp only [if_pos (by omega : (0 : Int)-((i : Int)+1) < 0)]
  congr 1
  omega

theorem out_right (u v : Nat → PartialQuotient) : outwardRight (rooted u v) 0 = v := by
  funext i
  unfold outwardRight rooted
  simp only [if_neg (by omega : ¬(0 : Int)+((i : Int)+1) < 0),
    if_neg (by omega : (0 : Int)+((i : Int)+1) ≠ 0)]
  congr 1
  omega

#print axioms rooted_fixed
#print axioms from_arm_collars
#print axioms out_left
#print axioms out_right
end Berstein.ProtectedRightGuard
