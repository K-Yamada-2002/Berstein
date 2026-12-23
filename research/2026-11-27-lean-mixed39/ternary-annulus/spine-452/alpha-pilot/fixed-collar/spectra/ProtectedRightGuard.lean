import FiniteGuardTree
import RightSpliceBulk

/-! New pruning permits forbidden words already present in a frozen root.
Only an occurrence in one arm that uses an appended digit can prune.
A bulk radius-three guard covers every position beyond the finite collar. -/
namespace Berstein.ProtectedRightGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases

def protectedBans : List (List Nat) :=
  [[3,1,3,1,3],[1,3,1,3,1],[3,1,2,1,3]]

def mkProfile (l r : List Nat) (c : ℚ) : Profile := ⟨l, r, protectedBans, c⟩

def exterior (p : Profile) (j : Int) (n : Nat) : Prop :=
  (j < -(p.leftRoot.length : Int) ∧ j + (n : Int) ≤ 0) ∨
  (0 < j ∧ (p.rightRoot.length : Int) < j + (n : Int) - 1)
instance (p : Profile) (j : Int) (n : Nat) : Decidable (exterior p j n) := by
  unfold exterior
  infer_instance

def NewBanFree (p : Profile) (s : Int → Nat) : Prop :=
  ∀ j b, b ∈ p.bans → exterior p j b.length → Berstein.GuardCases.window s j b.length ≠ b

def impossible (p : Profile) (k : Int) (l r : Word) : Bool :=
  let w := wordOf l r
  let start := k - (l.length : Int)
  (w.zipIdx.any fun (d,i) =>
    match rootAt p (start + (i : Int)) with
    | none => false
    | some e => d != e) ||
  (List.range w.length).any fun i => p.bans.any fun b =>
    decide (exterior p (start + (i : Int)) b.length) &&
       ((w.drop i).take b.length == b)

theorem not_pruned (p : Profile) (s : Int → Nat) (k : Int) (l r : Word)
    (h : wordOf l r = Berstein.GuardCases.window s (k-l.length) (wordOf l r).length)
    (fixed : ∀ j d, rootAt p j = some d → s j = d)
    (hbans : NewBanFree p s) : impossible p k l r = false := by
  have fc := fixed_of_window p s k l r h fixed
  unfold impossible
  dsimp only
  apply Bool.or_eq_false_iff.mpr
  constructor
  · apply List.any_eq_false.mpr
    rintro ⟨d,i⟩ hm
    cases hroot : rootAt p (k-(l.length : Int)+(i : Int)) with
    | none => simp
    | some e => simp [fc d i hm e hroot]
  · apply List.any_eq_false.mpr
    intro i hi
    simp only [Bool.not_eq_true]
    apply List.any_eq_false.mpr
    intro b hb
    by_cases he : exterior p (k-(l.length : Int)+(i : Int)) b.length
    · simp only [he, decide_true, Bool.true_and, beq_iff_eq]
      intro eq
      rw [h,drop_window,take_window] at eq
      have hlen : min b.length ((wordOf l r).length-i) = b.length := by
        simpa only [window_length] using congrArg List.length eq
      rw [hlen] at eq
      exact hbans _ b hb he eq
    · simp [he]

def replay (p : Profile) (k : Int) (encoded : String) : Bool :=
  match parse 49 encoded.toList with
  | some (t, []) => check 24 (impossible p k) 3 p.cap [] [] t
  | _ => false

theorem window_bound (p : Profile) (s : Int → PartialQuotient) (k : Int)
    (hs : ∀ j, (s j).val ≤ 3) (hc : (s k).val = 3)
    (fixed : ∀ j d, rootAt p j = some d → (s j).val = d)
    (hbans : NewBanFree p (fun j => (s j).val))
    (encoded : String) (cert : replay p k encoded = true) :
    (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (p.cap : ℝ) := by
  unfold replay at cert
  cases hparse : parse 49 encoded.toList with
  | none => simp [hparse] at cert
  | some q =>
    obtain ⟨t, rest⟩ := q
    cases rest with
    | nil =>
      simp only [hparse] at cert
      have nn (i : Nat) (_ : i ≤ 24) (j : Nat) (_ : j ≤ 24) :
          impossible p k (pref (outwardLeft s k) i) (pref (outwardRight s k) j) = false := by
        refine not_pruned p _ k _ _ ?_ fixed hbans
        simpa [wordOf, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc] using wordOf_stream s k i j hc
      have sound := check_sound 24 (impossible p k) 3 p.cap (outwardLeft s k)
        (outwardRight s k) (fun _ => hs _) (fun _ => hs _) nn t 0 (by decide) 0 (by decide)
      norm_num at sound
      exact sound (by simpa [pref] using cert)
    | cons hd tl => simp [hparse] at cert

theorem bulk (l r : List Nat) (c : ℚ) (s : Int → PartialQuotient) (k : Int)
    (hs : ∀ j, (s j).val ≤ 3) (hc : (s k).val = 3)
    (far : k < -(l.length : Int) - 3 ∨ (r.length : Int) + 3 < k)
    (hbans : NewBanFree (mkProfile l r c) (fun j => (s j).val)) :
    (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k)
      ≤ (RightSpliceBulk.cap : ℝ) := by
  apply RightSpliceBulk.center_three_bound _ _ (fun _ => hs _) (fun _ => hs _)
  apply RightSpliceBulk.clear_of_no_ban
  intro i hi b hb
  have m : b ∈ protectedBans := by simp [RightSpliceBulk.bans,protectedBans] at hb ⊢; tauto
  have bl : b.length = 5 := by
    simp [RightSpliceBulk.bans] at hb
    rcases hb with rfl | rfl <;> rfl
  let w := wordOf (pref (outwardLeft s k) 3) (pref (outwardRight s k) 3)
  have w_eq : RightSpliceBulk.window ((List.range 3).map (outwardLeft s k))
      ((List.range 3).map (outwardRight s k)) = w := by
    simp [RightSpliceBulk.window,w,wordOf,pref,RightSpliceBulk.d3, List.map_append,List.map_reverse]
    rfl
  have ww : w = Berstein.GuardCases.window (fun j => (s j).val) (k-3) 7 := by
    simpa [w,wordOf] using wordOf_stream s k 3 3 hc
  change ((RightSpliceBulk.window ((List.range 3).map (outwardLeft s k))
      ((List.range 3).map (outwardRight s k))).drop i).take 5 ≠ b
  rw [w_eq,ww,drop_window,take_window,show min 5 (7-i) = 5 by omega]
  have ex : exterior (mkProfile l r c) (k-3+(i : Int)) 5 := by
    dsimp [exterior,mkProfile]
    rcases far with f | f
    · left; omega
    · right; omega
  have H := hbans (k-3+(i : Int)) b m
  rw [bl] at H
  exact H ex

#print axioms not_pruned
#print axioms window_bound
#print axioms bulk
end Berstein.ProtectedRightGuard
