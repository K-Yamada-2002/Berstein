import Std

namespace Hazel

/-- On one physical arm p digits of the periodic tail have been matched.
    j is the current rank. The exit at rank 1 after 17 digits and the exit
    at rank 2 after 16 digits have tighter geometric bounds. -/
inductive Match : Nat → Nat → Nat → Prop where
  | exit {p j n : Nat} (pos : 0 < j) (cap : n ≤ j + 2)
      (late : 3 ≤ j → n ≤ j + 1)
      (one : p = 17 → j = 1 → n ≤ 2)
      (two : p = 16 → j = 2 → n ≤ 3) : Match p j (p+n)
  | keep {p j k a n : Nat} (lt : k < j) (cost : k + a ≤ j)
      (tail : Match (p+a) k n) : Match p j n

theorem remaining {p j n : Nat} (h : Match p j n) (budget : p + j ≤ 18) :
    n ≤ 19 := by
  induction h with
  | exit pos cap late one two => omega
  | keep lt cost _ ih => apply ih; omega

theorem run_bound {n : Nat}
    (trace : n ≤ 9 ∨ ∃ s j, s ≤ 7 ∧ j ≤ 13 ∧ (j = 12 → s ≤ 6) ∧
      (j = 13 → s ≤ 4) ∧ Match s j n) : n ≤ 19 := by
  rcases trace with h | ⟨s,j,first,rank,twelve,thirteen,tail⟩
  · omega
  · exact remaining tail (by omega)

theorem terminates (r : Nat → Nat) : ∃ i ≤ r 0, r i ≤ r (i+1) := by
  apply Classical.byContradiction
  intro h
  have dec : ∀ i ≤ r 0, r (i+1) < r i := by
    intro i hi
    exact Nat.lt_of_not_ge (fun hle => h ⟨i,hi,hle⟩)
  have aux : ∀ i, i ≤ r 0 + 1 → r i + i ≤ r 0 := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro hi
      have := dec i (by omega)
      specialize ih (by omega)
      omega
  have := aux (r 0 + 1) (by omega)
  omega

end Hazel
