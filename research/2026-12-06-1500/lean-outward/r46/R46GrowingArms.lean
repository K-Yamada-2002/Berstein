import OutwardGrowingArms
import R46Pad

namespace Berstein.R46Splice
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.GrowingSplice Berstein.R46Guard Berstein.OutwardGuard Berstein.Pad20 Berstein.R7Point Berstein.CFPrefixBounds

theorem words_non_two : ∀ b ∈ Berstein.R46Guard.profile.bans, b.any (fun d => d != 2) = true := by
  intro b hb
  simp [Berstein.R46Guard.profile] at hb
  rcases hb with rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

theorem twos_legal (n : ℕ) : Avoids Berstein.R46Guard.profile (List.replicate n 2) := by
  apply (avoids_iff_infix _ _ Berstein.R46Guard.ne).2
  intro b hb hi
  obtain ⟨d,hd,he⟩ := List.any_eq_true.mp (words_non_two b hb)
  have hm : d ∈ List.replicate n 2 := hi.subset hd
  have : d = 2 := (List.mem_replicate.mp hm).2
  simp [this] at he

theorem append_long_twos (w : List Nat) (hw : Avoids Berstein.R46Guard.profile w) (m : ℕ) (hm : 64 ≤ m) :
    Avoids Berstein.R46Guard.profile (w ++ (outwardPad w :: List.replicate m 2)) := by
  have short : ∀ b ∈ Berstein.R46Guard.profile.bans, b.length ≤ sep64.length := by simp [Berstein.R46Guard.profile,sep64]
  have eq : List.replicate m 2 = sep64 ++ List.replicate (m-64) 2 := by
    unfold sep64
    rw [← List.replicate_add,show 64+(m-64)=m by omega]
  rw [eq,← List.singleton_append,← List.append_assoc,← List.append_assoc]
  apply avoids_join _ _ _ _ Berstein.R46Guard.ne short
  · simpa [List.append_assoc] using Berstein.R46Guard.outward_one_side w hw
  · rw [← eq]
    exact twos_legal m

theorem padded_legal (u : ℕ → PartialQuotient) (k : ℕ)
    (hu : ∀ j, Avoids Berstein.R46Guard.profile ((pref u j).map Subtype.val)) :
    ∀ j, Avoids Berstein.R46Guard.profile ((pref (padded u k) j).map Subtype.val) := by
  intro j
  let w := (copied u k).map Subtype.val
  have hw : Avoids Berstein.R46Guard.profile w := hu (radius k)
  have H := append_long_twos w hw (j+64) (by omega)
  have eq : (pref (padded u k) ((padPrefix u k).length + (j+64))).map Subtype.val =
      w ++ (outwardPad w :: List.replicate (j+64) 2) := by
    rw [show padded u k = digits (padPrefix u k) by rfl, nat_digits]
    simp [padPrefix,w,pq_pad_value,List.append_assoc]
  rw [← eq] at H
  exact Berstein.PrefixPath.avoids_prefix Berstein.R46Guard.profile
    ((Berstein.PrefixPath.pref_nested (padded u k) (show j ≤ (padPrefix u k).length+(j+64) by omega)).map _) H

theorem padded_pref (u : ℕ → PartialQuotient) (k j : ℕ) (hj : j ≤ radius k) :
    pref (padded u k) j = pref u j := by
  apply List.map_congr_left
  intro i hi
  exact padded_agrees _ _ _ ((List.mem_range.mp hi).trans_le hj)


#print axioms padded_legal
end Berstein.R46Splice
