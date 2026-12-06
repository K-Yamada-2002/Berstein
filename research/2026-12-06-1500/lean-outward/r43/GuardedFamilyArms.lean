import OutwardGrowingArms
import DirectionalGuard

namespace Berstein.GuardedFamily
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.GrowingSplice Berstein.OutwardGuard Berstein.Pad20 Berstein.R7Point Berstein.CFPrefixBounds

/-- The numerical recursion and the padding theorem need only these
    small properties of the root and its directional language. -/
structure Ready (p : Profile) : Prop where
  ne : ∀ b ∈ p.bans, b ≠ []
  nonTwo : ∀ b ∈ p.bans, b.any (fun d => d != 2) = true
  short : ∀ b ∈ p.bans, b.length ≤ sep64.length
  leftShort : p.leftRoot.length ≤ 20
  rightShort : p.rightRoot.length ≤ 20
  gtTwo : (2 : ℝ) < (p.cap : ℝ)
  pad : ∀ w, Avoids p w → Avoids p (w ++ (outwardPad w :: sep64))
  peak : ∀ (s : ℤ → PartialQuotient), (∀ z, (s z).val ≤ 3) →
    (∀ z d, rootAt p z = some d → (s z).val = d) →
    ArmWindows p (fun z => (s z).val) → ∀ k : ℤ, k ≠ 0 →
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (p.cap : ℝ)

variable {p : Profile} (A : Ready p)
include A
theorem twos_legal (n : ℕ) : Avoids p (List.replicate n 2) := by
  apply (avoids_iff_infix _ _ A.ne).2
  intro b hb hi
  obtain ⟨d,hd,he⟩ := List.any_eq_true.mp (A.nonTwo b hb)
  have hm : d ∈ List.replicate n 2 := hi.subset hd
  have : d = 2 := (List.mem_replicate.mp hm).2
  simp [this] at he

theorem append_long_twos (w : List Nat) (hw : Avoids p w) (m : ℕ) (hm : 64 ≤ m) :
    Avoids p (w ++ (outwardPad w :: List.replicate m 2)) := by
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
    ∀ j, Avoids p ((pref (padded u k) j).map Subtype.val) := by
  intro j
  let w := (copied u k).map Subtype.val
  have hw : Avoids p w := hu (radius k)
  have H := append_long_twos A w hw (j+64) (by omega)
  have eq : (pref (padded u k) ((padPrefix u k).length + (j+64))).map Subtype.val =
      w ++ (outwardPad w :: List.replicate (j+64) 2) := by
    rw [show padded u k = digits (padPrefix u k) by rfl, nat_digits]
    simp [padPrefix,w,pq_pad_value,List.append_assoc]
  rw [← eq] at H
  exact Berstein.PrefixPath.avoids_prefix p
    ((Berstein.PrefixPath.pref_nested (padded u k) (show j ≤ (padPrefix u k).length+(j+64) by omega)).map _) H

omit A in
theorem padded_pref (u : ℕ → PartialQuotient) (k j : ℕ) (hj : j ≤ radius k) :
    pref (padded u k) j = pref u j := by
  apply List.map_congr_left
  intro i hi
  exact padded_agrees _ _ _ ((List.mem_range.mp hi).trans_le hj)


#print axioms padded_legal
end Berstein.GuardedFamily
