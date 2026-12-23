import ProtectedRightGuard

namespace Berstein.ProtectedRightGuard
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree

theorem pref_congr_initial (u v : ℕ → PartialQuotient) (m n : Nat) (h : m ≤ n)
    (eq : pref u n = pref v n) : pref u m = pref v m := by
  apply List.map_congr_left
  intro i hi
  have ilt := (List.mem_range.mp hi).trans_le h
  have E := congrArg (fun w : Word => w[i]?) eq
  simpa only [pref,List.getElem?_map,List.getElem?_range ilt,Option.map_some,Option.some.injEq] using E

/-- Transport the tree receipt itself, not a bound on the variation of the
continued fraction. Thus no approximation allowance is added when all
observed prefixes of length 24 agree with a legal reference. -/
theorem shift_tree (p : Profile) (s : Int → PartialQuotient) (j : Int)
    (hc : (s j).val = 3)
    (fixed : ∀ k d, rootAt p k = some d → (s k).val = d)
    (legal : NewBanFree p (fun k => (s k).val))
    (encoded : String) (cert : replay p j encoded = true)
    (u v : ℕ → PartialQuotient) (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (oul : pref u 24 = pref (outwardLeft s j) 24)
    (ovr : pref v 24 = pref (outwardRight s j) 24) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (p.cap : ℝ) := by
  unfold replay at cert
  cases ep : parse 49 encoded.toList with
  | none => simp [ep] at cert
  | some x =>
    obtain ⟨t,rest⟩ := x
    cases rest with
    | nil =>
      simp only [ep] at cert
      have nn (i : Nat) (hi : i ≤ 24) (k : Nat) (hk : k ≤ 24) :
          impossible p j (pref u i) (pref v k) = false := by
        rw [pref_congr_initial _ _ _ _ hi oul,pref_congr_initial _ _ _ _ hk ovr]
        refine not_pruned p _ j _ _ ?_ fixed legal
        simpa [wordOf, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc] using wordOf_stream s j i k hc
      have H := check_sound 24 (impossible p j) 3 p.cap u v hu hv nn t 0 (by decide) 0 (by decide)
      norm_num at H
      exact H (by simpa [pref] using cert)
    | cons a b => simp [ep] at cert

#print axioms shift_tree
end Berstein.ProtectedRightGuard
