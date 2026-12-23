import OutwardGrowingPerron

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.GraphCertificate Berstein.SemanticAtlas
open Berstein.TernaryMarkovReceipt

theorem fixed_left_exact (s : BiSequence)
    (h : ∀ z d, rootAt profile z = some d → (s z).val = d) :
    (pref (outwardLeft s 0) profile.leftRoot.length).map Subtype.val = profile.leftRoot := by
  apply List.ext_getElem (by simp [pref])
  intro n h₁ h₂
  simp only [pref,List.getElem_map,List.getElem_range,outwardLeft]
  apply h
  have E : (0 : ℤ) - (↑n+1) ≠ 0 := by omega
  have F : (0 : ℤ) - (↑n+1) < 0 := by omega
  rw [rootAt,if_neg E,if_pos F,show (-(0 - ((n : ℤ)+1))-1).toNat = n by omega]
  exact List.getElem?_eq_getElem h₂

theorem fixed_right_exact (s : BiSequence)
    (h : ∀ z d, rootAt profile z = some d → (s z).val = d) :
    (pref (outwardRight s 0) profile.rightRoot.length).map Subtype.val = profile.rightRoot := by
  apply List.ext_getElem (by simp [pref])
  intro n h₁ h₂
  simp only [pref,List.getElem_map,List.getElem_range,outwardRight]
  apply h
  have E : (0 : ℤ) + (↑n+1) ≠ 0 := by omega
  have F : ¬ (0 : ℤ) + (↑n+1) < 0 := by omega
  rw [rootAt,if_neg E,if_neg F,show (0 + ((n : ℤ)+1)-1).toNat = n by omega]
  exact List.getElem?_eq_getElem h₂

/-- Conditional validity of the exact algebraic interval extension #52,
from acceptance of the old 82-state graph and its slightly widened root. -/
theorem sharp_both_sound (I : Input) (D : Atlas) (alive : ByteArray) (cells : ℕ → List Cell)
    (ok : acceptSharp I D alive cells = true) :
    Set.Icc largerException (sharpSpan.hi : ℝ) ⊆ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro t ht
  obtain ⟨a,hs,fixed,bans,ul,vr,center⟩ := sharp_realize I D alive cells ok t ht
  refine ⟨sharp_markov_of_rooted a hs fixed bans ht.1 center,?_⟩
  have hc : (a 0).val = 3 := fixed 0 3 (by simp [rootAt])
  have E : leftDigits a 0 = outwardLeft a 0 := by
    funext k
    unfold leftDigits outwardLeft
    congr 1
    omega
  have F : rightDigits a 0 = outwardRight a 0 := by
    funext k
    unfold rightDigits outwardRight
    congr 1
  have c : (3 : ℝ) + value 0 (outwardLeft a 0) + value 0 (outwardRight a 0) = t := by
    simpa only [localValue,E,F,hc,Nat.cast_ofNat] using center
  have hp : (2 : ℝ) < (testFloor : ℝ) := by norm_num [testFloor]
  have htwo := hp.trans_le (rational_test_le_exact.trans ht.1)
  exact Berstein.Perron.perron_gt_two_subset_classical htwo
    (Berstein.GrowingSplice.sharp_perron_of_arms
      (outwardLeft a 0) (outwardRight a 0) (fun _ => hs _) (fun _ => hs _)
      (fixed_left_exact a fixed) (fixed_right_exact a fixed) ul vr t ht.1 c)

#print axioms sharp_both_sound
end Berstein.OutwardGuard
