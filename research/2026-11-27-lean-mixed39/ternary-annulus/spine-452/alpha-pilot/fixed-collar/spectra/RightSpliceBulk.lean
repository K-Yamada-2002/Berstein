import UnrestrictedTail

/-! A radius-three local guard for the two palindromic bans. No global ban,
legality of the unobserved tails, fixed-root dominance, or splice theorem
is assumed by the local checker. -/
namespace Berstein.RightSpliceBulk
open HallRay.ContinuedFraction Berstein.UnrestrictedTail

def d1 : PartialQuotient := ⟨1, by decide⟩
def d2 : PartialQuotient := ⟨2, by decide⟩
def d3 : PartialQuotient := ⟨3, by decide⟩
def digits : List PartialQuotient := [d1,d2,d3]
def triples : List Word :=
  digits.flatMap fun a => digits.flatMap fun b => digits.map fun c => [a,b,c]

theorem mem_digits (a : PartialQuotient) (h : a.val ≤ 3) : a ∈ digits := by
  have p := a.property
  have s : a.val = 1 ∨ a.val = 2 ∨ a.val = 3 := by omega
  rcases s with s | s | s
  · exact List.mem_cons.mpr (Or.inl (Subtype.ext s))
  · exact List.mem_cons.mpr (Or.inr (List.mem_cons.mpr (Or.inl (Subtype.ext s))))
  · exact List.mem_cons.mpr (Or.inr (List.mem_cons.mpr (Or.inr (List.mem_singleton.mpr (Subtype.ext s)))))

theorem mem_triples (a b c : PartialQuotient)
    (ha : a.val ≤ 3) (hb : b.val ≤ 3) (hc : c.val ≤ 3) : [a,b,c] ∈ triples := by
  exact List.mem_flatMap.mpr ⟨a, mem_digits a ha,
    List.mem_flatMap.mpr ⟨b, mem_digits b hb, List.mem_map.mpr ⟨c, mem_digits c hc, rfl⟩⟩⟩

def bans : List (List Nat) := [[3,1,3,1,3],[1,3,1,3,1]]

def clear (window : List Nat) : Bool :=
  (List.range 3).all fun i => !(bans.contains ((window.drop i).take 5))

def window (l r : Word) : List Nat := (l.reverse ++ [d3] ++ r).map Subtype.val

def cap : ℚ := 3429/760

def good (l r : Word) : Bool := !clear (window l r) || checkBox l r 3 cap

theorem all_checked : triples.all (fun l => triples.all (good l)) = true := by
  decide +kernel

theorem clear_of_no_ban {w : List Nat}
    (h : ∀ i < 3, ∀ b ∈ bans, ((w.drop i).take 5) ≠ b) : clear w = true := by
  apply List.all_eq_true.mpr
  intro i hi
  have hi' : i < 3 := List.mem_range.mp hi
  cases hk : bans.contains ((w.drop i).take 5) with
  | false => rfl
  | true => exact False.elim (h i hi' _ (List.contains_iff_mem.mp hk) rfl)

theorem cap_check {l r : Word} (hl : l ∈ triples) (hr : r ∈ triples)
    (h : clear (window l r) = true) : checkBox l r 3 cap = true := by
  have t := List.all_eq_true.mp (List.all_eq_true.mp all_checked l hl) r hr
  simpa [good,h] using t

theorem center_three_bound (u v : ℕ → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (h : clear (window ((List.range 3).map u) ((List.range 3).map v)) = true) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (cap : ℝ) := by
  have mu : (List.range 3).map u ∈ triples := mem_triples _ _ _ (hu 0) (hu 1) (hu 2)
  have mv : (List.range 3).map v ∈ triples := mem_triples _ _ _ (hv 0) (hv 1) (hv 2)
  exact checkBox_sound u v hu hv 3 3 3 cap (cap_check mu mv h)

theorem center_small_bound (a : PartialQuotient) (ha : a.val ≤ 2)
    (u v : ℕ → PartialQuotient) (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3) :
    (a.val : ℝ) + value 0 u + value 0 v ≤ (cap : ℝ) := by
  have hA : (a.val : ℝ) ≤ 2 := by exact_mod_cast ha
  have hU := (release_enclose_sound u hu 0).2
  have hV := (release_enclose_sound v hv 0).2
  change value 0 u ≤ ((4/5 : ℚ) : ℝ) at hU
  change value 0 v ≤ ((4/5 : ℚ) : ℝ) at hV
  have HH := add_le_add (add_le_add hA hU) hV
  exact HH.trans (by norm_num [cap])

theorem sharp_case : checkBox [d1,d2,d1] [d1,d3,d2] 3 cap = true ∧
    checkBox [d1,d2,d1] [d1,d3,d2] 3 (45118/10000) = false := by
  decide +kernel

theorem forbidden_control : clear (window [d1,d3,d1] [d1,d3,d1]) = false := by
  decide +kernel

theorem radius_two_insufficient :
    checkBox [d1,d2] [d1,d3] 3 (113/25) = false := by
  decide +kernel

#print axioms center_three_bound
#print axioms center_small_bound
#print axioms sharp_case
#print axioms forbidden_control
#print axioms radius_two_insufficient
end Berstein.RightSpliceBulk
