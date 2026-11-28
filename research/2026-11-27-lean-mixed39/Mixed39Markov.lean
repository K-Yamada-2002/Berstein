import Mixed39Guard
import Freiman.Markov

namespace Berstein.Mixed39.Markov
open HallRay.ContinuedFraction
open Freiman
open Guard
open Berstein.Mixed39.Cell4 (pq)

@[simp] theorem glueAt_neg (c : PartialQuotient) (u v : Nat → PartialQuotient) (j : Nat) :
    glueAt c u v (-(j : ℤ)-1) = u j := by
  have h : -(j : ℤ)-1 < 0 := by omega
  simp only [glueAt, if_neg (ne_of_lt h), if_pos h]
  congr 1
  omega

@[simp] theorem glueAt_pos (c : PartialQuotient) (u v : Nat → PartialQuotient) (j : Nat) :
    glueAt c u v ((j : ℤ)+1) = v j := by
  have hp : 0 < (j : ℤ)+1 := by omega
  simp only [glueAt, if_neg (ne_of_gt hp), if_neg (not_lt_of_ge hp.le)]
  congr 1
  omega

theorem left_at_neg (c : PartialQuotient) (u v : Nat → PartialQuotient) (j : Nat) :
    leftDigits (glueAt c u v) (-(j : ℤ)-1) = fun k => u (j+1+k) := by
  funext k
  have h : -(j : ℤ)-1-(k : ℤ)-1 = -((j+1+k : Nat) : ℤ)-1 := by omega
  simp only [leftDigits,h,glueAt_neg]

theorem right_at_pos (c : PartialQuotient) (u v : Nat → PartialQuotient) (j : Nat) :
    rightDigits (glueAt c u v) ((j : ℤ)+1) = fun k => v (j+1+k) := by
  funext k
  have h : (j : ℤ)+1+(k : ℤ)+1 = ((j+1+k : Nat) : ℤ)+1 := by omega
  simp only [rightDigits,h,glueAt_pos]

theorem right_at_neg (u v : Nat → PartialQuotient) (j : Nat) :
    rightDigits (glueAt (pq 3) u v) (-(j : ℤ)-1) = toward u v j := by
  funext k
  unfold rightDigits toward
  rcases lt_trichotomy k j with h | h | h
  · have he : -(j : ℤ)-1+(k : ℤ)+1 = -((j-1-k : Nat) : ℤ)-1 := by omega
    simp only [he,glueAt_neg,h,if_true]
  · subst k
    simp only [show -(j : ℤ)-1+(j : ℤ)+1 = 0 by omega, glueAt_zero, lt_irrefl,
      if_false, if_true]
  · have he : -(j : ℤ)-1+(k : ℤ)+1 = ((k-j-1 : Nat) : ℤ)+1 := by omega
    simp only [he,glueAt_pos,not_lt_of_ge h.le,ne_of_gt h,if_false]

theorem left_at_pos (u v : Nat → PartialQuotient) (j : Nat) :
    leftDigits (glueAt (pq 3) u v) ((j : ℤ)+1) = toward v u j := by
  funext k
  unfold leftDigits toward
  rcases lt_trichotomy k j with h | h | h
  · have he : (j : ℤ)+1-(k : ℤ)-1 = ((j-1-k : Nat) : ℤ)+1 := by omega
    simp only [he,glueAt_pos,h,if_true]
  · subst k
    simp only [show (j : ℤ)+1-(j : ℤ)-1 = 0 by omega, glueAt_zero, lt_irrefl,
      if_false, if_true]
  · have he : (j : ℤ)+1-(k : ℤ)-1 = -((k-j-1 : Nat) : ℤ)-1 := by omega
    simp only [he,glueAt_neg,not_lt_of_ge h.le,ne_of_gt h,if_false]

theorem localValue_at_neg (u v : Nat → PartialQuotient) (j : Nat) :
    localValue (glueAt (pq 3) u v) (-(j : ℤ)-1) = sideHeight u v j := by
  simp only [localValue,sideHeight,glueAt_neg,left_at_neg,right_at_neg]

theorem localValue_at_pos (u v : Nat → PartialQuotient) (j : Nat) :
    localValue (glueAt (pq 3) u v) ((j : ℤ)+1) = sideHeight v u j := by
  simp only [localValue,sideHeight,glueAt_pos,left_at_pos,right_at_pos]
  ring

/-- Once a value is realized by the actual legal ternary arms of one of
the three #39 root families, it is in the actual Markov spectrum. -/
theorem realized_arms_mem_markovSpectrum (u v : Nat → PartialQuotient) (i j : Nat)
    (root : RootFamily (natPrefix u i) (natPrefix v j))
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3)
    (hla : ∀ k, hasBan (natPrefix u k) = false)
    (hlb : ∀ k, hasBan (natPrefix v k) = false)
    (ht : (cutoff : ℝ) ≤ 3 + value 0 u + value 0 v) :
    3 + value 0 u + value 0 v ∈ markovSpectrum := by
  have he : localValue (glueAt (pq 3) u v) 0 = 3 + value 0 u + value 0 v := by
    rw [localValue_glueAt_zero]
    rfl
  rw [← he]
  apply mem_markovSpectrum_of_dominant
  intro n
  rcases lt_trichotomy n 0 with hn | hn | hn
  · let k := (-n-1).toNat
    have hs : n = -(k : ℤ)-1 := by dsimp [k]; omega
    rw [hs, localValue_at_neg, he]
    exact (offcenter_bound u v i j root hu hv hla hlb k).1.trans ht
  · subst n
    rfl
  · let k := (n-1).toNat
    have hs : n = (k : ℤ)+1 := by dsimp [k]; omega
    rw [hs, localValue_at_pos, he]
    exact (offcenter_bound u v i j root hu hv hla hlb k).2.trans ht

end Berstein.Mixed39.Markov
#print axioms Berstein.Mixed39.Markov.realized_arms_mem_markovSpectrum
