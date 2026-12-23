import RightAlphaWindows

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.RightAnnulusWindow Berstein.ProtectedRightGuard

def phasedArm (a : Nat → PartialQuotient) : Prop :=
  ∀ i ≥ 27, (a i).val = 3 → ∃ keep ≤ 12,
    (keep = 12 ∨ ((i-15)+keep+1)%12=0) ∧ a i = cyclic (i-15) ∧
      (∀ j < 12, a (i-1-j) = cyclic (i-1-j-15)) ∧
      (∀ j < 12, a (i+1+j) = if j < keep then cyclic (i+1+j-15) else two)

theorem phased_uncut (a : Nat → PartialQuotient)
    (h : ∀ i ≥ 15, a i = cyclic (i-15)) : phasedArm a := by
  intro i big _
  exact ⟨12,le_rfl,Or.inl rfl,uncut_phase_observations a h i big⟩

theorem phased_cut (a : Nat → PartialQuotient)
    (h : ∀ i ≥ 15, a i = cyclic (i-15))
    (N : Nat) (sync : (N-15)%12=0) : phasedArm (padAt a N) := by
  intro i big hd
  have before : i < N := by
    by_contra! b
    rw [padAt,if_neg (by omega)] at hd
    change 2 = 3 at hd
    omega
  exact ⟨min 12 (N-1-i), min_le_left _ _,cut_phase_observations a h N i big before sync⟩

theorem far_left_center (u v : Nat → PartialQuotient) (i : Nat) :
    rooted u v (-((i : Int)+1)) = u i := by
  unfold rooted
  rw [if_pos (by omega)]
  congr 1
  omega
theorem far_right_center (u v : Nat → PartialQuotient) (i : Nat) :
    rooted u v ((i : Int)+1) = v i := by
  unfold rooted
  rw [if_neg (by omega),if_neg (by omega)]
  congr 1
  omega

theorem far_left_back (u v : Nat → PartialQuotient) (i j : Nat) (h : j+1 ≤ i) :
    outwardRight (rooted u v) (-((i : Int)+1)) j = u (i-1-j) := by
  unfold rooted outwardRight
  dsimp only
  rw [if_pos (by omega)]
  congr 1
  omega
theorem far_left_out (u v : Nat → PartialQuotient) (i j : Nat) :
    outwardLeft (rooted u v) (-((i : Int)+1)) j = u (i+1+j) := by
  unfold rooted outwardLeft
  dsimp only
  rw [if_pos (by omega)]
  congr 1
  omega

theorem far_right_back (u v : Nat → PartialQuotient) (i j : Nat) (h : j+1 ≤ i) :
    outwardLeft (rooted u v) ((i : Int)+1) j = v (i-1-j) := by
  unfold rooted outwardLeft
  dsimp only
  rw [if_neg (by omega),if_neg (by omega)]
  congr 1
  omega
theorem far_right_out (u v : Nat → PartialQuotient) (i j : Nat) :
    outwardRight (rooted u v) ((i : Int)+1) j = v (i+1+j) := by
  unfold rooted outwardRight
  dsimp only
  rw [if_neg (by omega),if_neg (by omega)]
  congr 1
  omega

theorem far_peak (u v : Nat → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (pu : phasedArm u) (pv : phasedArm v)
    (k : Int) (far : k < -27 ∨ 27 < k) :
    ((rooted u v k).val : ℝ) + value 0 (outwardLeft (rooted u v) k) +
      value 0 (outwardRight (rooted u v) k) ≤ (cap : ℝ) := by
  have hs := rooted_digits u v hu hv
  by_cases H : (rooted u v k).val = 3
  · rw [H]
    rcases far with f|f
    · let i := (-k-1).toNat
      have ii : 27 ≤ i := by dsimp [i]; omega
      have K : k = -((i : Int)+1) := by dsimp [i]; omega
      rw [K,far_left_center] at H
      rw [K]
      obtain ⟨keep,b,al,d,l,r⟩ := pu i ii H
      have h := phase_bound u (outwardRight (rooted u v) (-((i : Int)+1)))
        (outwardLeft (rooted u v) (-((i : Int)+1))) i keep ii b al H d
        (fun _ => hs _) (fun _ => hs _) (fun j hj => (far_left_back u v i j (by omega)).trans (l j hj))
        (fun j hj => (far_left_out u v i j).trans (r j hj))
      simpa [add_comm,add_left_comm,add_assoc] using h
    · let i := (k-1).toNat
      have ii : 27 ≤ i := by dsimp [i]; omega
      have K : k = (i : Int)+1 := by dsimp [i]; omega
      rw [K,far_right_center] at H
      rw [K]
      obtain ⟨keep,b,al,d,l,r⟩ := pv i ii H
      exact phase_bound v (outwardLeft (rooted u v) ((i : Int)+1))
        (outwardRight (rooted u v) ((i : Int)+1)) i keep ii b al H d
        (fun _ => hs _) (fun _ => hs _) (fun j hj => (far_right_back u v i j (by omega)).trans (l j hj))
        (fun j hj => (far_right_out u v i j).trans (r j hj))
  · have small : (rooted u v k).val ≤ 2 := by have h := hs k; omega
    have C := RightSpliceBulk.center_small_bound (rooted u v k) small
      (outwardLeft (rooted u v) k) (outwardRight (rooted u v) k) (fun _ => hs _) (fun _ => hs _)
    exact C.trans (by norm_num [RightSpliceBulk.cap,cap])

theorem rooted_agree (u v U V : Nat → PartialQuotient)
    (hl : ∀ i < 51, u i = U i) (hr : ∀ i < 51, v i = V i)
    (j : Int) (jl : -51 ≤ j) (jr : j ≤ 51) :
    rooted u v j = rooted U V j := by
  unfold rooted
  by_cases l : j < 0
  · rw [if_pos l,if_pos l]
    exact hl _ (by omega)
  · by_cases mid : j = 0
    · simp [mid]
    · rw [if_neg l,if_neg l,if_neg mid,if_neg mid]
      exact hr _ (by omega)

theorem near_peak (u v U V : Nat → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (agL : ∀ i < 51, u i = U i) (agR : ∀ i < 51, v i = V i)
    (p : Profile) (capE : p.cap = cap) (lenL : 75 ≤ p.leftRoot.length) (lenR : 75 ≤ p.rightRoot.length)
    (ts : List (Int × String)) (pass : checkAll p ts = true)
    (fixed : ∀ j d, rootAt p j = some d → (rooted U V j).val = d)
    (legal : NewBanFree p (fun j => (rooted U V j).val))
    (k : Int) (k0 : k ≠ 0) (hL : -27 ≤ k) (hR : k ≤ 27) :
    ((rooted u v k).val : ℝ) + value 0 (outwardLeft (rooted u v) k) +
      value 0 (outwardRight (rooted u v) k) ≤ (cap : ℝ) := by
  have hs := rooted_digits u v hu hv
  have ce := rooted_agree u v U V agL agR k (by omega) (by omega)
  by_cases h : (rooted u v k).val = 3
  · have r3 : (rooted U V k).val = 3 := by rw [← ce,h]
    have nk := no_skip p k _ r3 k0 (fixed k)
    obtain ⟨x,t⟩ := cert_near p ts pass k (mem_near p k (by omega) (by omega)) nk
    have L : pref (outwardLeft (rooted u v) k) 24 = pref (outwardLeft (rooted U V) k) 24 := by
      apply List.map_congr_left
      intro i hi
      have w := List.mem_range.mp hi
      exact rooted_agree u v U V agL agR _ (by omega) (by omega)
    have R : pref (outwardRight (rooted u v) k) 24 = pref (outwardRight (rooted U V) k) 24 := by
      apply List.map_congr_left
      intro i hi
      have w := List.mem_range.mp hi
      exact rooted_agree u v U V agL agR _ (by omega) (by omega)
    have J := shift_tree p (rooted U V) k r3 fixed legal x t _ _ (fun _ => hs _) (fun _ => hs _) L R
    rwa [h,← capE]
  · have small : (rooted u v k).val ≤ 2 := by have C := hs k; omega
    exact (RightSpliceBulk.center_small_bound _ small _ _ (fun _ => hs _) (fun _ => hs _)).trans
      (by norm_num [RightSpliceBulk.cap,cap])

#print axioms far_peak
#print axioms near_peak
end Berstein.RightAnnulus
