import FlexibleSpliceMatch

namespace Berstein.FlexibleFamily
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.FlexibleSplice Berstein.GrowingSplice Berstein.OutwardGuard Berstein.Pad20 Berstein.R7Point Berstein.CFPrefixBounds

/-- The numerical recursion and the padding theorem need only these
    small properties of the root and its directional language. -/
structure Ready (p : Profile) (cap : ℝ) (choosePad : List Nat → Nat) : Prop where
  ne : ∀ b ∈ p.bans, b ≠ []
  nonTwo : ∀ b ∈ p.bans, b.any (fun d => d != 2) = true
  short : ∀ b ∈ p.bans, b.length ≤ sep64.length
  leftShort : p.leftRoot.length ≤ 20
  rightShort : p.rightRoot.length ≤ 20
  gtTwo : (2 : ℝ) < cap
  padDigit : ∀ w, 1 ≤ choosePad w ∧ choosePad w ≤ 3
  pad : ∀ w, Avoids p w → Avoids p (w ++ (choosePad w :: sep64))
  peak : ∀ (s : ℤ → PartialQuotient), (∀ z, (s z).val ≤ 3) →
    (∀ z d, rootAt p z = some d → (s z).val = d) →
    ArmWindows p (fun z => (s z).val) → ∀ k : ℤ, k ≠ 0 →
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ cap

variable {p : Profile} {cap : ℝ} {choosePad : List Nat → Nat} (A : Ready p cap choosePad)
include A
theorem good (w : List Nat) : (pq (choosePad w)).val ≤ 3 := by
  change max 1 (choosePad w) ≤ 3
  exact max_le (by decide) (A.padDigit w).2

theorem twos_legal (n : ℕ) : Avoids p (List.replicate n 2) := by
  apply (avoids_iff_infix _ _ A.ne).2
  intro b hb hi
  obtain ⟨d,hd,he⟩ := List.any_eq_true.mp (A.nonTwo b hb)
  have hm : d ∈ List.replicate n 2 := hi.subset hd
  have : d = 2 := (List.mem_replicate.mp hm).2
  simp [this] at he

theorem append_long_twos (w : List Nat) (hw : Avoids p w) (m : ℕ) (hm : 64 ≤ m) :
    Avoids p (w ++ (choosePad w :: List.replicate m 2)) := by
  have short := A.short
  have eq : List.replicate m 2 = sep64 ++ List.replicate (m-64) 2 := by
    unfold sep64
    rw [← List.replicate_add,show 64+(m-64)=m by omega]
  rw [eq,← List.singleton_append,← List.append_assoc,← List.append_assoc]
  apply avoids_join _ _ _ _ A.ne short
  · simpa [List.append_assoc] using A.pad w hw
  · rw [← eq]
    exact twos_legal A m

theorem padded_legal (u : ℕ → PartialQuotient) (k : ℕ)
    (hu : ∀ j, Avoids p ((pref u j).map Subtype.val)) :
    ∀ j, Avoids p ((pref (padded choosePad u k) j).map Subtype.val) := by
  intro j
  let w := (copied u k).map Subtype.val
  have hw : Avoids p w := hu (radius k)
  have H := append_long_twos A w hw (j+64) (by omega)
  have eq : (pref (padded choosePad u k) ((padPrefix choosePad u k).length + (j+64))).map Subtype.val =
      w ++ (choosePad w :: List.replicate (j+64) 2) := by
    rw [show padded choosePad u k = digits (padPrefix choosePad u k) by rfl, nat_digits]
    have p : (pq (choosePad w)).val = choosePad w := max_eq_right (A.padDigit w).1
    simp [Berstein.FlexibleSplice.padPrefix,w,List.append_assoc]
    exact p
  rw [← eq] at H
  exact Berstein.PrefixPath.avoids_prefix p
    ((Berstein.PrefixPath.pref_nested (padded choosePad u k) (show j ≤ (padPrefix choosePad u k).length+(j+64) by omega)).map _) H

omit A in
theorem padded_pref (choosePad : List Nat → Nat) (u : ℕ → PartialQuotient) (k j : ℕ) (hj : j ≤ radius k) :
    pref (padded choosePad u k) j = pref u j := by
  apply List.map_congr_left
  intro i hi
  exact padded_agrees choosePad _ _ _ ((List.mem_range.mp hi).trans_le hj)

#print axioms padded_legal
end Berstein.FlexibleFamily
