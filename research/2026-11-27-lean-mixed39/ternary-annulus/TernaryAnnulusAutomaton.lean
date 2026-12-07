import TernaryAnnulusGreedy

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree

/-! A local forbidden-word automaton with a base-four encoding
of the four preceding digits. An initial zero is only padding. -/
def push (q d : Nat) : Nat := (4*q+d)%256
def safe (q d : Nat) : Bool :=
  !(4*q+d == 887 || 4*q+d == 477 || 4*q+d == 871)

def observe (q : Nat) (u : Nat → PartialQuotient) : Nat → Nat
  | 0 => q
  | n+1 => push (observe q u n) (u n).val

def legalFrom (q : Nat) (u : Nat → PartialQuotient) : Prop :=
  (∀ n, (u n).val ≤ 3) ∧ ∀ n, safe (observe q u n) (u n).val = true

theorem safe_two (q : Nat) : safe q 2 = true := by
  unfold safe
  simp only [Bool.or_eq_false_iff,Bool.not_eq_true',beq_eq_false_iff_ne]
  omega

def pick (q : Nat) (large : Bool) : PartialQuotient :=
  if large then
    if safe q 3 then three else two
  else if safe q 1 then one else two

theorem pick_legal (q : Nat) (large : Bool) : safe q (pick q large).val = true := by
  cases large <;> unfold pick <;> simp only [Bool.false_eq_true,if_false,if_true]
  · split <;> simp_all [show one.val = 1 by decide,show two.val = 2 by decide,safe_two]
  · split <;> simp_all [show three.val = 3 by decide,show two.val = 2 by decide,safe_two]

theorem pick_ternary (q : Nat) (large : Bool) : (pick q large).val ≤ 3 := by
  cases large <;> unfold pick <;> simp only [Bool.false_eq_true,if_false,if_true] <;> split <;> decide

theorem pick_upper (q : Nat) (d : PartialQuotient) (hd : d.val ≤ 3)
    (h : safe q d.val = true) : d.val ≤ (pick q true).val := by
  unfold pick
  simp only [if_true]
  split
  · exact hd
  · have no : d.val ≠ 3 := by intro e; simp_all
    change d.val ≤ 2
    omega

theorem pick_lower (q : Nat) (d : PartialQuotient) (h : safe q d.val = true) :
    (pick q false).val ≤ d.val := by
  unfold pick
  simp only [Bool.false_eq_true,if_false]
  have pos := d.property
  split
  · exact pos
  · have no : d.val ≠ 1 := by intro e; simp_all
    change 2 ≤ d.val
    omega

def wantLarge (upper : Bool) (n : Nat) : Bool :=
  if n%2 = 0 then !upper else upper

def greedyState (q : Nat) (upper : Bool) : Nat → Nat
  | 0 => q
  | n+1 => push (greedyState q upper n) (pick (greedyState q upper n) (wantLarge upper n)).val

def greedyTail (q : Nat) (upper : Bool) (n : Nat) : PartialQuotient :=
  pick (greedyState q upper n) (wantLarge upper n)

theorem observe_greedy (q n : Nat) (upper : Bool) :
    observe q (greedyTail q upper) n = greedyState q upper n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [observe,greedyState,greedyTail,ih]

theorem greedy_legal (q : Nat) (upper : Bool) : legalFrom q (greedyTail q upper) := by
  constructor
  · intro n; exact pick_ternary _ _
  · intro n
    rw [observe_greedy]
    exact pick_legal _ _

theorem observe_eq_of_prefix (q n : Nat) (u v : Nat → PartialQuotient)
    (h : ∀ i < n, u i = v i) : observe q u n = observe q v n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    unfold observe
    rw [ih (fun i hi => h i (by omega)),h n (by omega)]

theorem legal_tail_le (q : Nat) (u : Nat → PartialQuotient) (hu : legalFrom q u) :
    value 0 u ≤ value 0 (greedyTail q true) := by
  apply greedy_is_upper
  intro n h
  have state := (observe_eq_of_prefix q n u _ h).trans (observe_greedy q n true)
  have hlegal := hu.2 n
  rw [state] at hlegal
  unfold greedyTail wantLarge
  split
  · exact pick_lower _ _ hlegal
  · exact pick_upper _ _ (hu.1 n) hlegal

theorem legal_tail_ge (q : Nat) (u : Nat → PartialQuotient) (hu : legalFrom q u) :
    value 0 (greedyTail q false) ≤ value 0 u := by
  apply greedy_is_lower
  intro n h
  have state := (observe_eq_of_prefix q n u _ h).trans (observe_greedy q n false)
  have hlegal := hu.2 n
  rw [state] at hlegal
  unfold greedyTail wantLarge
  split
  · exact pick_upper _ _ (hu.1 n) hlegal
  · exact pick_lower _ _ hlegal

#print axioms greedy_legal
#print axioms legal_tail_le
#print axioms legal_tail_ge
end Berstein.TernaryAnnulus.Bands
