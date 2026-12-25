import HazelRankStartReach
import HazelRankArm

/-! Combinatorial budget for one match to the periodic tail.
The numerical reach checks enter only via startLimit and exitLimit.
The phase-specific exceptional exits are the ones used in the
December 23 Budget.lean proof. -/
namespace Berstein.HazelRankPilot
open Berstein.HazelPeriodPilot

theorem start_run_budget {s j : Nat} (hj : j≤13) (hs : s≤startLimit j) :
    s+j≤18 := by
  unfold startLimit at hs
  split at hs
  · omega
  · split at hs <;> omega

theorem exit_run_budget {p j i n : Nat}
    (hb : p+j≤18) (hj : 0<j) (hphase : phase i=p%4)
    (hn : n≤exitLimit i j) : p+n≤19 := by
  unfold exitLimit at hn
  by_cases h : (phase i=1 ∧ j=1) ∨ (phase i=0 ∧ j=2)
  · have H : ((decide (phase i=1) && decide (j=1)) ||
        (decide (phase i=0) && decide (j=2))) = true := by
      simpa only [Bool.or_eq_true,Bool.and_eq_true,decide_eq_true_eq] using h
    simp only [H,if_true] at hn
    omega
  · have H : ((decide (phase i=1) && decide (j=1)) ||
        (decide (phase i=0) && decide (j=2))) = false := by
      apply Bool.eq_false_iff.mpr
      intro Hb
      apply h
      simpa only [Bool.or_eq_true,Bool.and_eq_true,decide_eq_true_eq] using Hb
    simp [H] at hn
    by_cases h3 : 3≤j
    · simp [h3] at hn
      omega
    · simp [h3] at hn
      have h18 : p+j<18 := by
        by_contra! H'
        have H'' : p+j=18 := by omega
        have Hj : j=1 ∨ j=2 := by omega
        rcases Hj with hj'|hj'
        · have hp : p=17 := by omega
          exact h (Or.inl ⟨by omega,hj'⟩)
        · have hp : p=16 := by omega
          exact h (Or.inr ⟨by omega,hj'⟩)
      omega

theorem cycleWord_add {p n m : Nat} (hp : p<4) :
    cycleWord p (n+m) = cycleWord p n ++ cycleWord ((p+n)%4) m := by
  induction n generalizing p with
  | zero => simp [cycleWord,Nat.mod_eq_of_lt hp]
  | succ n ih =>
    have H : (p+1)%4 < 4 := Nat.mod_lt _ (by decide)
    rw [show n+1+m = n+m+1 by omega]
    change phaseDigit p :: cycleWord ((p+1)%4) (n+m) =
      (phaseDigit p :: cycleWord ((p+1)%4) n) ++ cycleWord ((p+(n+1))%4) m
    rw [ih H]
    simp only [List.cons_append]
    have he : (((p+1)%4+n)%4) = (p+(n+1))%4 := by omega
    rw [he]

theorem cycleWord_take {p n m : Nat} (hp : p<4) (hm : m≤n) :
    (cycleWord p n).take m = cycleWord p m := by
  have hn : n=m+(n-m) := by omega
  calc
    (cycleWord p n).take m = (cycleWord p (m+(n-m))).take m := by rw [← hn]
    _ = (cycleWord p m ++ cycleWord ((p+m)%4) (n-m)).take m := by rw [cycleWord_add hp]
    _ = cycleWord p m := by
      have H := List.take_append_length (l₁:=cycleWord p m) (l₂:=cycleWord ((p+m)%4) (n-m))
      rw [cycleWord_length] at H
      exact H

theorem cycleWord_drop {p n m : Nat} (hp : p<4) (hm : m≤n) :
    (cycleWord p n).drop m = cycleWord ((p+m)%4) (n-m) := by
  have hn : n=m+(n-m) := by omega
  calc
    (cycleWord p n).drop m = (cycleWord p (m+(n-m))).drop m := by rw [← hn]
    _ = (cycleWord p m ++ cycleWord ((p+m)%4) (n-m)).drop m := by rw [cycleWord_add hp]
    _ = cycleWord ((p+m)%4) (n-m) := by
      have H := List.drop_append_length (l₁:=cycleWord p m) (l₂:=cycleWord ((p+m)%4) (n-m))
      rw [cycleWord_length] at H
      exact H

/-- A known matched prefix contributes at least its length to the
exact comparison used for exitMatch. -/
theorem common_prefix_lower {u v : List Nat} {k : Nat}
    (hu : k≤u.length) (hv : k≤v.length) (h : u.take k = v.take k) :
    k≤commonPrefixLen u v := by
  induction k generalizing u v with
  | zero => omega
  | succ k ih =>
    cases u with
    | nil => simp at hu
    | cons a u =>
      cases v with
      | nil => simp at hv
      | cons b v =>
        simp only [List.take_succ_cons,List.cons.injEq] at h
        obtain ⟨rfl,h⟩ := h
        simp only [commonPrefixLen,if_true]
        simp only [List.length_cons] at hu hv
        have H := ih (by omega : k≤u.length) (by omega : k≤v.length) h
        omega

#print axioms start_run_budget
#print axioms exit_run_budget
#print axioms cycleWord_add
#print axioms cycleWord_take
#print axioms cycleWord_drop
#print axioms common_prefix_lower
end Berstein.HazelRankPilot
