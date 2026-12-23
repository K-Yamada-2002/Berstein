import RightAnnulusRelease

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree Berstein.PeriodicLabels
open Berstein.ProtectedRightGuard Berstein.UnrestrictedTail

def alphaL : Nat → PartialQuotient := digit (prepend leftAlphaWord repeated)
def alphaR : Nat → PartialQuotient := digit (prepend rightAlphaWord repeated)

def cyclic (i : Nat) : PartialQuotient := digit repeated i

theorem cyclic_mod (i : Nat) : cyclic i = cyclic (i%12) := by
  have LP : period.length = 12 := by decide +kernel
  simp [cyclic,repeated,digit,LP]

theorem alphaL_cyclic (i : Nat) (h : 15 ≤ i) : alphaL i = cyclic (i-15) := by
  have HL : leftAlphaWord.length = 15 := by decide +kernel
  simp [alphaL,cyclic,repeated,prepend,digit,HL,not_lt.mpr h]

theorem alphaR_cyclic (i : Nat) (h : 15 ≤ i) : alphaR i = cyclic (i-15) := by
  have HR : rightAlphaWord.length = 15 := by decide +kernel
  simp [alphaR,cyclic,repeated,prepend,digit,HR,not_lt.mpr h]

def phaseBack (k j : Nat) : PartialQuotient := cyclic (k+12-(j+1))
def phaseOut (k keep j : Nat) : PartialQuotient :=
  if j < keep then cyclic (k+j+1) else two

def phaseCase (k keep : Nat) : Bool :=
  if (cyclic k).val = 3 ∧ (keep = 12 ∨ (k+keep+1)%12 = 0) then
    checkBox (pref (phaseBack k) 12) (pref (phaseOut k keep) 12) 3 cap
  else true

theorem phases_checked : (List.range 12).all (fun k => (List.range 13).all (phaseCase k)) = true := by
  decide +kernel

/-- A 2-padding at the wrong phase can increase a noncentral height.
The cyclic cases below use either no visible padding or a full-period cut. -/
theorem phase_bound (a u v : Nat → PartialQuotient) (i keep : Nat)
    (big : 27 ≤ i) (keep12 : keep ≤ 12)
    (alignment : keep = 12 ∨ ((i-15)+keep+1)%12 = 0)
    (d3 : (a i).val = 3) (dphase : a i = cyclic (i-15))
    (hu : ∀ j, (u j).val ≤ 3) (hv : ∀ j, (v j).val ≤ 3)
    (lu : ∀ j < 12, u j = cyclic (i-1-j-15))
    (lv : ∀ j < 12, v j = if j < keep then cyclic (i+1+j-15) else two) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (cap : ℝ) := by
  let k := (i-15)%12
  have k12 : k < 12 := by dsimp [k]; omega
  have ck : (cyclic k).val = 3 := by
    rw [← cyclic_mod (i-15),← dphase,d3]
  have al : keep = 12 ∨ (k+keep+1)%12 = 0 := by
    rcases alignment with a | a
    · exact Or.inl a
    · refine Or.inr ?_
      dsimp [k]
      rw [show ((i-15)%12+keep+1)%12 = ((i-15)+(keep+1))%12 by omega]
      simpa only [Nat.add_assoc] using a
  have C := List.all_eq_true.mp
    (List.all_eq_true.mp phases_checked k (List.mem_range.mpr k12)) keep (List.mem_range.mpr (by omega))
  simp only [phaseCase,if_pos (And.intro ck al)] at C
  have wL : pref u 12 = pref (phaseBack k) 12 := by
    apply List.map_congr_left
    intro j hj
    have j12 := List.mem_range.mp hj
    rw [lu j j12,phaseBack,cyclic_mod (i-1-j-15),cyclic_mod (k+12-(j+1))]
    congr 1
    dsimp [k]
    omega
  have wR : pref v 12 = pref (phaseOut k keep) 12 := by
    apply List.map_congr_left
    intro j hj
    rw [lv j (List.mem_range.mp hj),phaseOut]
    split
    · rw [cyclic_mod (i+1+j-15),cyclic_mod (k+j+1)]
      congr 1
      dsimp [k]
      omega
    · rfl
  apply checkBox_sound u v hu hv 12 12 3 cap
  change checkBox (pref u 12) (pref v 12) 3 cap = true
  rw [wL,wR]
  exact C

theorem uncut_phase_observations (a : Nat → PartialQuotient)
    (h : ∀ k ≥ 15, a k = cyclic (k-15)) (i : Nat) (big : 27 ≤ i) :
    a i = cyclic (i-15) ∧
      (∀ j < 12, a (i-1-j) = cyclic (i-1-j-15)) ∧
      (∀ j < 12, a (i+1+j) = if j < 12 then cyclic (i+1+j-15) else two) := by
  refine ⟨h i (by omega),?_,?_⟩
  · intro j hj
    exact h _ (by omega)
  · intro j hj
    rw [if_pos hj]
    exact h _ (by omega)

theorem cut_phase_observations (a : Nat → PartialQuotient)
    (h : ∀ k ≥ 15, a k = cyclic (k-15)) (N i : Nat) (big : 27 ≤ i) (before : i < N)
    (sync : (N-15)%12=0) :
    let keep := min 12 (N-1-i)
    (keep = 12 ∨ ((i-15)+keep+1)%12 = 0) ∧
    padAt a N i = cyclic (i-15) ∧
      (∀ j < 12, padAt a N (i-1-j) = cyclic (i-1-j-15)) ∧
      (∀ j < 12, padAt a N (i+1+j) = if j < keep then cyclic (i+1+j-15) else two) := by
  dsimp only
  refine ⟨by omega,?_,?_,?_⟩
  · simp [padAt,before,h i (by omega)]
  · intro j hj
    rw [padAt,if_pos (by omega)]
    exact h _ (by omega)
  · intro j hj
    unfold padAt
    by_cases k : j < min 12 (N-1-i)
    · rw [if_pos k,if_pos (by omega)]
      exact h _ (by omega)
    · rw [if_neg k,if_neg (by omega)]

/-- Wrong phase: a lower bound, not merely a failed attempt at proving an upper bound.
For both observed radius-12 prefixes the enclosure is above 4.521. -/
theorem wrong_cut_lower :
    (4521/1000 : ℚ) <
      3 + (Berstein.CFPrefixBounds.enclose (pref (phaseBack 10) 12) releaseBox).lo +
          (Berstein.CFPrefixBounds.enclose (pref (phaseOut 10 3) 12) releaseBox).lo := by
  decide +kernel

theorem wrong_cut_sound (u v : Nat → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (ul : pref u 12 = pref (phaseBack 10) 12) (vr : pref v 12 = pref (phaseOut 10 3) 12) :
    (4521/1000 : ℝ) < 3+value 0 u+value 0 v := by
  have L := (release_enclose_sound u hu 12).1
  have R := (release_enclose_sound v hv 12).1
  change ((Berstein.CFPrefixBounds.enclose (pref u 12) releaseBox).lo : ℝ) ≤ value 0 u at L
  change ((Berstein.CFPrefixBounds.enclose (pref v 12) releaseBox).lo : ℝ) ≤ value 0 v at R
  rw [ul] at L
  rw [vr] at R
  have J := (Rat.cast_lt (K := ℝ)).mpr wrong_cut_lower
  push_cast at J
  linarith only [L,R,J]

#print axioms wrong_cut_sound
#print axioms phases_checked
#print axioms phase_bound
end Berstein.RightAnnulus
