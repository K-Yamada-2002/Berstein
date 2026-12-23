import AdaptiveBudExtrema
import HallRay.ContinuedFraction.Basic

namespace Berstein.AdaptiveBudPacket
open Berstein.AdaptiveWidthGeometry
open HallRay.ContinuedFraction
open Filter
open scoped Topology
set_option maxHeartbeats 20000000
set_option maxRecDepth 50000

def edge (i d : Nat) : Option Nat :=
  if i < 15 && 1 ≤ d && d ≤ 3 && 0 ≤ sides[i]!.next[d-1]!
    then some sides[i]!.next[d-1]!.toNat else none

def loChoice (i : Nat) : Nat := match i with
  | 0 => 3
  | 1 => 3
  | 2 => 2
  | 3 => 3
  | 4 => 3
  | 5 => 3
  | 6 => 1
  | 7 => 3
  | 8 => 3
  | 9 => 3
  | 10 => 3
  | 11 => 3
  | 12 => 3
  | 13 => 3
  | 14 => 3
  | _ => 1
def hiChoice (i : Nat) : Nat := match i with
  | 0 => 1
  | 1 => 1
  | 2 => 1
  | 3 => 1
  | 4 => 1
  | 5 => 1
  | 6 => 1
  | 7 => 1
  | 8 => 1
  | 9 => 2
  | 10 => 2
  | 11 => 2
  | 12 => 2
  | 13 => 2
  | 14 => 2
  | _ => 1
def choice (i : Nat) (low : Bool) := if low then loChoice i else hiChoice i
def child (i : Nat) (low : Bool) := (edge i (choice i low)).getD 0
theorem state_cases {i : Nat} (hi : i < 15) :
    i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 ∨ i = 5 ∨ i = 6 ∨ i = 7 ∨ i = 8 ∨ i = 9 ∨ i = 10 ∨ i = 11 ∨ i = 12 ∨ i = 13 ∨ i = 14 := by omega

theorem choices_valid {i : Nat} (hi : i < 15) (low : Bool) :
    0 < choice i low ∧ child i low < 15 ∧ edge i (choice i low) = some (child i low) := by
  rcases state_cases hi with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  all_goals cases low <;> decide +kernel

noncomputable def endpoint (i : Nat) (low : Bool) : ℝ := if low then exactLo i else exactHi i

theorem step_exact {i : Nat} (hi : i < 15) (low : Bool) :
    endpoint i low = 1/((choice i low : ℝ)+endpoint (child i low) (!low)) := by
  have h10 := sqrt10_bounds
  have h1495 := sqrt1495_bounds
  have hs10 := Real.sq_sqrt (show (0 : ℝ) ≤ 10 by norm_num)
  have hs1495 := Real.sq_sqrt (show (0 : ℝ) ≤ 1495 by norm_num)
  rcases state_cases hi with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  all_goals
    cases low <;>
      norm_num [endpoint,choice,loChoice,hiChoice,child,edge,sides,Int.toNat,exactLo,exactHi]
  all_goals
    rw [← one_div]
    apply (eq_div_iff (by linarith [h10.1,h10.2,h1495.1,h1495.2])).2
    nlinarith

theorem edge_hull {i d j : Nat} (h : edge i d = some j) :
    LegalHull exactData i [d] j := by
  have hi : i < 15 := by
    by_contra! nh
    simp [edge] at h
    omega
  have hd : d=1 ∨ d=2 ∨ d=3 := by
    by_contra! nh
    have h0 : ¬ (1 ≤ d ∧ d ≤ 3) := by omega
    simp [edge] at h
    omega
  rcases state_cases hi with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  all_goals
    rcases hd with rfl|rfl|rfl <;> norm_num [edge,sides,Int.toNat] at h
  all_goals
    try contradiction
  all_goals
    subst j
    apply legalHull_enclosed (by decide) (by decide) (by decide +kernel)
    · simp
    · decide +kernel
    · first
      | exact Or.inl (by decide +kernel)
      | apply Or.inr
        have hs := step_exact hi true
        simpa [endpoint,choice,loChoice,child,edge,sides,Int.toNat,actualChild,wordImage,exactData] using hs
    · first
      | exact Or.inl (by decide +kernel)
      | apply Or.inr
        have hs := step_exact hi false
        simpa [endpoint,choice,hiChoice,child,edge,sides,Int.toNat,actualChild,wordImage,exactData] using hs.symm

#print axioms step_exact
#print axioms edge_hull
end Berstein.AdaptiveBudPacket
