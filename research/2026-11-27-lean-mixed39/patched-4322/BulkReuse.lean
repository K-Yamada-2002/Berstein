import OutwardGuard

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.FastGuard

/-- Bound the number of left digits inspected on any root-to-leaf path. -/
def leftDepth : Tree → Nat
  | .leaf => 0
  | .left a b c => 1 + max (leftDepth a) (max (leftDepth b) (leftDepth c))
  | .right a b c => max (leftDepth a) (max (leftDepth b) (leftDepth c))

theorem checkFast_congr_leftDepth (radius : Nat) (f g : Word → Word → Bool)
    (center cap : ℚ) (tree : Tree) (l r : Word)
    (h : ∀ u v, u.length ≤ l.length + leftDepth tree → f u v = g u v) :
    checkFast radius f center cap l r tree = checkFast radius g center cap l r tree := by
  induction tree generalizing l r with
  | leaf => simp only [checkFast, h l r (by simp [leftDepth])]
  | left a b c iha ihb ihc =>
    have A : leftDepth a ≤ max (leftDepth a) (max (leftDepth b) (leftDepth c)) := le_max_left _ _
    have B : leftDepth b ≤ max (leftDepth a) (max (leftDepth b) (leftDepth c)) :=
      (le_max_left _ _).trans (le_max_right _ _)
    have C : leftDepth c ≤ max (leftDepth a) (max (leftDepth b) (leftDepth c)) :=
      (le_max_right _ _).trans (le_max_right _ _)
    simp only [checkFast]
    rw [iha,ihb,ihc]
    all_goals
      intro u v hu
      apply h
      simp only [List.length_append,List.length_singleton] at hu
      simp only [leftDepth]
      omega
  | right a b c iha ihb ihc =>
    have A : leftDepth a ≤ max (leftDepth a) (max (leftDepth b) (leftDepth c)) := le_max_left _ _
    have B : leftDepth b ≤ max (leftDepth a) (max (leftDepth b) (leftDepth c)) :=
      (le_max_left _ _).trans (le_max_right _ _)
    have C : leftDepth c ≤ max (leftDepth a) (max (leftDepth b) (leftDepth c)) :=
      (le_max_right _ _).trans (le_max_right _ _)
    simp only [checkFast]
    rw [iha,ihb,ihc]
    all_goals
      intro u v hu
      apply h
      simp only [leftDepth]
      omega

theorem rootAt_past_right (p : Profile) (s : ℤ) (h : (p.rightRoot.length : ℤ) < s) :
    rootAt p s = none := by
  unfold rootAt
  rw [if_neg (by omega : s ≠ 0), if_neg (by omega : ¬ s < 0)]
  exact List.getElem?_eq_none (by omega)

/-- In a window strictly after all marked right digits, the rooted and
bulk rejection functions coincide. -/
theorem reject_past_right (p : Profile) (k : ℤ) (l r : Word)
    (h : (l.length : ℤ) + p.rightRoot.length < k) :
    reject p (some k) l r = reject p none l r := by
  have hm : ((wordOf l r).zipIdx).any (fun x =>
      match rootAt p (k-(l.length : ℤ)+(x.2 : ℤ)) with
      | none => false
      | some e => x.1 != e) = false := by
    apply List.any_eq_false.mpr
    intro x _
    have hz := rootAt_past_right p (k-(l.length : ℤ)+(x.2 : ℤ)) (by omega)
    simp [hz]
  have hr : - (k-(l.length : ℤ)) < 0 := by omega
  unfold reject region
  simp only [if_pos hr]
  exact congrArg (fun z => z || hasBan p (wordOf l r)) hm

def checkLeftBudget (r b : Nat) (enc : String) : Bool :=
  match parse (2*r+1) enc.toList with
  | some (t,[]) => decide (leftDepth t ≤ b)
  | _ => false

/-- Reuse a verified bulk tree for a marked position if every window
inspected by that very tree is past the marked right root. This reduces
kernel computation without enlarging the certified cylinders. -/
theorem checked_from_right_bulk (p : Profile) (r b : Nat) (k : ℤ) (enc : String)
    (bulk : checked p r none enc = true)
    (budget : checkLeftBudget r b enc = true)
    (far : (b : ℤ) + p.rightRoot.length < k) :
    checked p r (some k) enc = true := by
  unfold checked at bulk ⊢
  split at bulk
  · rename_i t ht
    have depth : leftDepth t ≤ b := by
      simpa [checkLeftBudget,ht] using budget
    apply Eq.trans _ bulk
    apply checkFast_congr_leftDepth
    intro u v hu
    apply reject_past_right
    simp only [List.length_nil,zero_add] at hu
    omega
  · simp at bulk

#print axioms checked_from_right_bulk
end Berstein.OutwardGuard
