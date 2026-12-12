import GapMembership

namespace Berstein.GapEndpointSplice
open HallRay.ContinuedFraction GapWindows GapOrder GapFinite GapGreedy GapExclusion GapRecentering

def endpoint (a : Bool) : Entry := if a then alphaEntry else betaEntry
def phaseOffset (a : Bool) : ℕ := if a then 8 else 0

theorem endpoint_in (a : Bool) : endpoint a ∈ entries := by
  cases a
  · exact beta_in_entries
  · exact alpha_in_entries

variable (a : Bool)

abbrev B := centerWord (endpoint a)

def leftCount (k : ℕ) : ℕ := 56+phaseOffset a+12*k
def rightCount (k : ℕ) : ℕ := 55+12*k
def start (k : ℕ) : ℕ := 12*k*k+(100+phaseOffset a)*k
def mark (k : ℕ) : ℕ := (start a) k + (leftCount a) k

theorem start_succ (k : ℕ) :
    (start a) (k+1) = (start a) k + (leftCount a) k + 1 + rightCount k := by
  unfold start leftCount rightCount
  ring

theorem start_strict : StrictMono (start a) :=
  strictMono_nat_of_lt_succ fun k => by rw [(start_succ a)]; omega

theorem self_le_start (k : ℕ) : k ≤ (start a) k := by cases a <;> simp [start, phaseOffset] <;> omega

theorem has_owner (n : ℕ) : ∃ k, n < (start a) (k+1) :=
  ⟨n, (Nat.lt_succ_self n).trans_le ((self_le_start a) _)⟩

def owner (n : ℕ) : ℕ := Nat.find ((has_owner a) n)

theorem owner_interval (n : ℕ) : (start a) ((owner a) n) ≤ n ∧ n < (start a) ((owner a) n+1) := by
  refine ⟨?_,Nat.find_spec ((has_owner a) n)⟩
  by_cases h : (owner a) n = 0
  · rw [h]; simp [start]
  · have h' := Nat.find_min ((has_owner a) n) (show (owner a) n-1 < (owner a) n by omega)
    rw [show (owner a) n-1+1 = (owner a) n by omega] at h'
    exact Nat.le_of_not_gt h'

theorem owner_eq (n k : ℕ) (hl : (start a) k ≤ n) (hr : n < (start a) (k+1)) :
    (owner a) n = k := by
  have H := (owner_interval a) n
  by_contra h
  rcases lt_or_gt_of_ne h with h'|h'
  · exact (not_le_of_gt H.2) (((start_strict a).monotone (by omega : (owner a) n+1 ≤ k)).trans hl)
  · exact (not_le_of_gt hr) (((start_strict a).monotone (by omega : k+1 ≤ (owner a) n)).trans H.1)

noncomputable def digits (n : ℕ) : PartialQuotient :=
  (B a) ((n : ℤ) - ((mark a) ((owner a) n) : ℤ))

theorem digits_bound (n : ℕ) : ((digits a) n).val ≤ 4 := centerWord_bound (endpoint_in a) _

theorem digits_at {n k : ℕ} (hl : (start a) k ≤ n) (hr : n < (start a) (k+1)) :
    (digits a) n = (B a) ((n : ℤ)-((mark a) k : ℤ)) := by
  unfold digits
  rw [(owner_eq a) n k hl hr]

theorem mark_ge (k : ℕ) : k ≤ (mark a) k := ((self_le_start a) k).trans (Nat.le_add_right _ _)

theorem marked_matches (k N : ℕ) (hL : N ≤ (leftCount a) k) (hR : N ≤ rightCount k)
    (j : ℤ) (hj : -(N : ℤ) ≤ j ∧ j ≤ N) :
    (digits a) (((mark a) k + j).toNat) = (B a) j := by
  have hs : ((start a) k : ℤ) ≤ ((mark a) k : ℤ)+j := by unfold mark; omega
  have hend : ((mark a) k : ℤ)+j < ((start a) (k+1) : ℤ) := by rw [(start_succ a)]; unfold mark; omega
  have nn : 0 ≤ ((mark a) k : ℤ) + j := by omega
  rw [digits_at a (k := k) (by omega) (by omega), Int.toNat_of_nonneg nn]
  congr 1
  omega

private theorem endpointLens :
    (endpoint a).left.stem.length = 19 ∧ (endpoint a).right.stem.length = 19 ∧
    (endpoint a).left.cycle.length = 12 ∧ (endpoint a).right.cycle.length = 12 := by cases a <;> decide +kernel

private theorem phaseCheck :
    (List.range 12).all (fun i => decide
      (GapGreedy.get (endpoint a).left.cycle ((phaseOffset a+12-i)%12) =
       GapGreedy.get (endpoint a).right.cycle i)) = true := by cases a <;> decide +kernel

/-- Both halves of the splice use the same 12-periodic word, phase aligned. -/
theorem seam_phase (k u : ℕ) (hu : u ≤ 40) :
    stream (endpoint a).left ((leftCount a) (k+1)-1-u) =
      stream (endpoint a).right (rightCount k+u) := by
  rcases (endpointLens a) with ⟨hl,hr,hp,hq⟩
  unfold stream
  rw [if_neg (by rw [hl]; unfold leftCount; omega),
    if_neg (by rw [hr]; unfold rightCount; omega), hl,hr,hp,hq]
  have hR : (rightCount k + u - 19) % 12 = u % 12 := by unfold rightCount; omega
  have hL : ((leftCount a) (k+1)-1-u-19)%12 = (phaseOffset a+12-u%12)%12 := by cases a <;> simp [leftCount, phaseOffset] <;> omega
  rw [hR,hL]
  exact of_decide_eq_true (List.all_eq_true.mp (phaseCheck a) _ (List.mem_range.mpr (by omega)))

/-- A 81-letter corridor straddling a join matches the corresponding
letters of the right tail of the preceding occurrence, on both sides. -/
theorem seam_agrees (k n : ℕ)
    (h₁ : (start a) (k+1) ≤ n+40) (h₂ : n ≤ (start a) (k+1)+40) :
    (digits a) n = (B a) ((n:ℤ)-((mark a) k:ℤ)) := by
  have hstart := (start_succ a) k
  unfold leftCount rightCount at hstart
  have hl : (start a) k ≤ n := by omega
  by_cases hm : n < (start a) (k+1)
  · exact (digits_at a) hl hm
  let u := n-(start a) (k+1)
  have hu : u ≤ 40 := by dsimp [u]; omega
  have hn : n = (start a) (k+1)+u := by dsimp [u]; omega
  have hnext : n < (start a) (k+2) := by
    rw [show k+2=(k+1)+1 by omega, (start_succ a)]
    unfold leftCount
    omega
  rw [digits_at a (k := k+1) (by omega) hnext]
  have heL : (n:ℤ)-((mark a) (k+1):ℤ) = Int.negSucc ((leftCount a) (k+1)-1-u) := by
    unfold mark leftCount
    omega
  have heR : (n:ℤ)-((mark a) k:ℤ) = Int.ofNat (rightCount k+u+1) := by
    change (n:ℤ)-((mark a) k:ℤ) = ((rightCount k+u+1:ℕ):ℤ)
    unfold mark rightCount leftCount
    omega
  rw [heL,heR]
  exact (seam_phase a) k u hu

/-- Every sufficiently late physical radius-20 window is a window of the
actual endpoint word, including those meeting a splice boundary. -/
theorem window_agrees (n : ℕ) (hn : 20 ≤ n) :
    ∃ k : ℕ, ∀ j : ℕ, j < 41 → (digits a) (n-20+j) = (B a) ((n:ℤ)-((mark a) k:ℤ)-20+(j:ℤ)) := by
  let k := (owner a) n
  have h := (owner_interval a) n
  change (start a) k ≤ n ∧ n < (start a) (k+1) at h
  by_cases hl : n-20 < (start a) k
  · have hk : k ≠ 0 := by intro hz; rw [hz] at hl; simp [start] at hl
    let p := k-1
    have hp : p+1 = k := by dsimp [p]; omega
    refine ⟨p, ?_⟩
    intro j hj
    have hg := (seam_agrees a) p (n-20+j) (by rw [hp]; omega) (by rw [hp]; omega)
    rw [hg]
    congr 1
    omega
  · by_cases hr : (start a) (k+1) ≤ n+20
    · refine ⟨k, ?_⟩
      intro j hj
      have hg := (seam_agrees a) k (n-20+j) (by omega) (by omega)
      rw [hg]
      congr 1
      omega
    · refine ⟨k, ?_⟩
      intro j hj
      rw [digits_at a (k := k) (by omega) (by omega)]
      congr 1
      omega

#print axioms window_agrees
end Berstein.GapEndpointSplice
