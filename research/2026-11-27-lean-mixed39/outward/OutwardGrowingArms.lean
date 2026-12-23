import OutwardGrowingGeom
import OutwardSharpReceipt

namespace Berstein.GrowingSplice
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.OutwardGuard Berstein.Pad20 Berstein.R7Point Berstein.CFPrefixBounds

def padPrefix (u : ℕ → PartialQuotient) (k : ℕ) : Word :=
  copied u k ++ [pq (outwardPad ((copied u k).map Subtype.val))]

def padded (u : ℕ → PartialQuotient) (k : ℕ) : ℕ → PartialQuotient := digits (padPrefix u k)

@[simp] theorem padPrefix_len (u : ℕ → PartialQuotient) (k : ℕ) :
    (padPrefix u k).length = radius k + 1 := by simp [padPrefix,copied_length]

theorem padded_agrees (u : ℕ → PartialQuotient) (k i : ℕ) (hi : i < radius k) :
    padded u k i = u i := by
  have E : i < (copied u k).length := by simpa [copied_length] using hi
  unfold padded digits padPrefix
  rw [List.getElem?_append_left E]
  simp [copied,List.getElem?_range hi]

theorem padded_two (u : ℕ → PartialQuotient) (k i : ℕ) (hi : radius k+1 ≤ i) :
    padded u k i = two := by
  have E : (padPrefix u k).length ≤ i := by simpa using hi
  simp [padded,digits,List.getElem?_eq_none E]

theorem pq_two : pq 2 = two := rfl

theorem padded_le (u : ℕ → PartialQuotient) (k : ℕ) (hu : ∀ j, (u j).val ≤ 3) :
    ∀ j, (padded u k j).val ≤ 3 := by
  apply digits_ternary
  intro x hx
  simp only [padPrefix,List.mem_append,List.mem_singleton] at hx
  rcases hx with hx | rfl
  · obtain ⟨i,_,rfl⟩ := List.mem_map.mp hx
    exact hu i
  · exact pad_le _

theorem words_non_two : ∀ b ∈ profile.bans, b.any (fun d => d != 2) = true := by
  intro b hb
  simp [profile] at hb
  rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

theorem twos_legal (n : ℕ) : Avoids profile (List.replicate n 2) := by
  apply (avoids_iff_infix _ _ profile_nonempty).2
  intro b hb hi
  obtain ⟨d,hd,he⟩ := List.any_eq_true.mp (words_non_two b hb)
  have hm : d ∈ List.replicate n 2 := hi.subset hd
  have : d = 2 := (List.mem_replicate.mp hm).2
  simp [this] at he

theorem append_long_twos (w : List Nat) (hw : Avoids profile w) (m : ℕ) (hm : 64 ≤ m) :
    Avoids profile (w ++ (outwardPad w :: List.replicate m 2)) := by
  have short : ∀ b ∈ profile.bans, b.length ≤ sep64.length := by simp [profile,sep64]
  have eq : List.replicate m 2 = sep64 ++ List.replicate (m-64) 2 := by
    unfold sep64
    rw [← List.replicate_add,show 64+(m-64)=m by omega]
  rw [eq,← List.singleton_append,← List.append_assoc,← List.append_assoc]
  apply avoids_join _ _ _ _ profile_nonempty short
  · simpa [List.append_assoc] using outward_one_side w hw
  · rw [← eq]
    exact twos_legal m

theorem padded_legal (u : ℕ → PartialQuotient) (k : ℕ)
    (hu : ∀ j, Avoids profile ((pref u j).map Subtype.val)) :
    ∀ j, Avoids profile ((pref (padded u k) j).map Subtype.val) := by
  intro j
  let w := (copied u k).map Subtype.val
  have hw : Avoids profile w := hu (radius k)
  have H := append_long_twos w hw (j+64) (by omega)
  have eq : (pref (padded u k) ((padPrefix u k).length + (j+64))).map Subtype.val =
      w ++ (outwardPad w :: List.replicate (j+64) 2) := by
    rw [show padded u k = digits (padPrefix u k) by rfl, nat_digits]
    simp [padPrefix,w,pq_pad_value,List.append_assoc]
  rw [← eq] at H
  exact Berstein.PrefixPath.avoids_prefix profile
    ((Berstein.PrefixPath.pref_nested (padded u k) (show j ≤ (padPrefix u k).length+(j+64) by omega)).map _) H

theorem padded_pref (u : ℕ → PartialQuotient) (k j : ℕ) (hj : j ≤ radius k) :
    pref (padded u k) j = pref u j := by
  apply List.map_congr_left
  intro i hi
  exact padded_agrees _ _ _ ((List.mem_range.mp hi).trans_le hj)

#print axioms append_long_twos
#print axioms padded_legal
end Berstein.GrowingSplice
