import AdaptiveGreedy
import AdaptiveAnchors
import AdaptiveLiteralPath

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 12000000

def digitEdge (s d : ℕ) := chartFollow s [d]

def loopLen (p : PeriodDigits) := p.period.length * 2

def loopIndex (p : PeriodDigits) (i : ℕ) : ℕ :=
  if i < p.pre.length then i else p.pre.length + (i-p.pre.length) % loopLen p

def prefixState (p : PeriodDigits) (s : ℕ) : ℕ → ℕ
  | 0 => s
  | n+1 => (digitEdge (prefixState p s n) (periodStream p n).val).getD 56

def loopState (p : PeriodDigits) (s i : ℕ) := prefixState p s (loopIndex p i)

theorem loopIndex_repeat (p : PeriodDigits) {i : ℕ} (hi : p.pre.length ≤ i) (k : ℕ) :
    loopIndex p (i+loopLen p*k) = loopIndex p i := by
  unfold loopIndex
  rw [if_neg (by omega), if_neg (by omega),
    show i+loopLen p*k-p.pre.length = i-p.pre.length+loopLen p*k by omega,
    Nat.add_mul_mod_self_left]

theorem loopIndex_zero {p : PeriodDigits} : loopIndex p 0 = 0 := by
  unfold loopIndex
  split <;> simp_all

def loopCheckAt (p : PeriodDigits) (s : ℕ) (low : Bool) (i : ℕ) : Bool :=
  let cur := loopState p s i
  let dig := (periodStream p i).val
  let dst := loopState p s (i+1)
  decide (digitEdge cur dig = some dst) &&
    ([1,2,3] : List ℕ).all fun d =>
      if (digitEdge cur d).isSome then
        decide (if low == (i % 2 == 0) then d ≤ dig else dig ≤ d)
      else true

def loopCheck (p : PeriodDigits) (s : ℕ) (low : Bool) : Bool :=
  decide (0 < loopLen p) &&
    (List.range (p.pre.length+loopLen p)).all (loopCheckAt p s low)

theorem loopCheckAt_repeat (p : PeriodDigits) (s : ℕ) (low : Bool)
    {i : ℕ} (hi : p.pre.length ≤ i) (k : ℕ) :
    loopCheckAt p s low (i+loopLen p*k) = loopCheckAt p s low i := by
  have hr := loopIndex_repeat p hi k
  have hr' := loopIndex_repeat p (i := i+1) (by omega) k
  have hm : (i+loopLen p*k) % 2 = i % 2 := by
    dsimp [loopLen]
    rw [mul_comm p.period.length 2, mul_assoc, Nat.add_mul_mod_self_left]
  have hd : periodStream p (i+loopLen p*k) = periodStream p i := by
    unfold loopLen
    rw [mul_assoc, periodStream_repeat _ hi]
  unfold loopCheckAt loopState
  rw [hr, hd, hm]
  rw [show i+loopLen p*k+1=i+1+loopLen p*k by omega, hr']

def loopCheck_sound {p : PeriodDigits} {s : ℕ} {low : Bool}
    (hc : loopCheck p s low = true) :
    GreedyPath digitEdge s low (periodStream p) := by
  obtain ⟨hm, hl⟩ := Bool.and_eq_true_iff.mp hc
  have hm : 0 < loopLen p := of_decide_eq_true hm
  have hall (n : ℕ) : loopCheckAt p s low n = true := by
    by_cases hn : n < p.pre.length + loopLen p
    · exact (List.all_eq_true.mp hl) n (List.mem_range.mpr hn)
    · let i := p.pre.length + (n-p.pre.length)%loopLen p
      let k := (n-p.pre.length)/loopLen p
      have hi : p.pre.length ≤ i := by dsimp [i]; omega
      have hf : i < p.pre.length + loopLen p := Nat.add_lt_add_left (Nat.mod_lt _ hm) _
      have he : n = i+loopLen p*k := by
        dsimp [i,k]
        rw [Nat.add_assoc,Nat.mod_add_div]
        omega
      rw [he, loopCheckAt_repeat p s low hi k]
      exact (List.all_eq_true.mp hl) i (List.mem_range.mpr hf)
  refine ⟨loopState p s, by simp [loopState,loopIndex_zero,prefixState], ?_,
    fun i => ternaryDigit_le _, ?_⟩
  · intro i
    exact of_decide_eq_true (Bool.and_eq_true_iff.mp (hall i)).1
  · intro i d t h1 h2 ht
    have hmem : d ∈ ([1,2,3] : List ℕ) := by simp; omega
    have hp := (List.all_eq_true.mp (Bool.and_eq_true_iff.mp (hall i)).2) d hmem
    rw [ht] at hp
    exact of_decide_eq_true hp

def sampleOuterCheck (low : Bool) : Bool :=
  match tailDigits (if low then 0 else 1) with
  | none => false
  | some p => loopCheck p 0 low

theorem sample_outer_checked :
    sampleOuterCheck true = true ∧ sampleOuterCheck false = true := by
  decide +kernel

/-- The two supplied extremal anchors really bound every legal infinite
    ternary continuation in the checked graph from the real row's state 0. -/
theorem sample_extremal_tails (u : ℕ → PartialQuotient) (s : ℕ → ℕ)
    (h0 : s 0 = 0) (hs : ∀ i, digitEdge (s i) (u i).val = some (s (i+1)))
    (hu : ∀ i, (u i).val ≤ 3) :
    physicalTail 0 ≤ value 0 u ∧ value 0 u ≤ physicalTail 1 := by
  have lo := greedy_is_extreme (loopCheck_sound sample_outer_checked.1) u s h0 hs hu
  have hi := greedy_is_extreme (loopCheck_sound sample_outer_checked.2) u s h0 hs hu
  exact ⟨lo,hi⟩

theorem shifted_cycle_reject :
    loopCheck ⟨[], [1,1,3,1,2,1,3,1,1,1]⟩ 0 true = false := by decide +kernel

#print axioms loopCheck_sound
#print axioms sample_extremal_tails
#print axioms shifted_cycle_reject
end Berstein.AdaptiveQuarter
