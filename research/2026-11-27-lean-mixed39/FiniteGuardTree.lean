import UnrestrictedTail

/-!
Typed radius-20 guard-tree pilot for merged #49 (7b76e815972c).
Acceptance implies the noncentral inequality for arbitrary rooted ternary
two-sided sequences with legal separate arms. No ban may prune across the mark.
The final two profiles replay 41 cases each via Lean evaluation; only the two
explicit R7 acceptance lemmas (bulk and near -4) and crossing control use
kernel reduction. The all-position theorem takes replay receipts as hypotheses;
this file neither kernel-reduces all 82 cases nor proves spectral inclusion.
Finite backwards Lagrange tails and their splice, full successor realization,
and the final membership theorem are separate work.

On the pinned Lean 4.32.1 + Mathlib project, first build UnrestrictedTail.olean
and place it on LEAN_PATH. Run lean -DautoImplicit=false FiniteGuardTree.lean.
The two audit lines must both report 41 accepted cases and malformed
encodings rejected. The theorem axiom reports must not include sorryAx.
-/

namespace Berstein.GuardTree
open HallRay.ContinuedFraction Berstein.UnrestrictedTail

private def digit (d : Nat) (h : 0 < d) : PartialQuotient := ⟨d, h⟩
def one : PartialQuotient := digit 1 (by decide)
def two : PartialQuotient := digit 2 (by decide)
def three : PartialQuotient := digit 3 (by decide)

inductive Tree where
  | leaf
  | left : Tree → Tree → Tree → Tree
  | right : Tree → Tree → Tree → Tree
deriving Inhabited

def pref (u : ℕ → PartialQuotient) (n : ℕ) : Word := (List.range n).map u
theorem prefix_succ (u : ℕ → PartialQuotient) (n : ℕ) :
    pref u (n + 1) = pref u n ++ [u n] := by
  simp [pref, List.range_succ]
@[simp] theorem prefix_length (u : ℕ → PartialQuotient) (n : ℕ) :
    (pref u n).length = n := by simp [pref]

def check (radius : ℕ) (impossible : Word → Word → Bool) (center cap : ℚ)
    (l r : Word) : Tree → Bool
  | .leaf => impossible l r || checkBox l r center cap
  | .left a b c => decide (l.length < radius) &&
      (check radius impossible center cap (l ++ [one]) r a &&
      (check radius impossible center cap (l ++ [two]) r b &&
       check radius impossible center cap (l ++ [three]) r c))
  | .right a b c => decide (r.length < radius) &&
      (check radius impossible center cap l (r ++ [one]) a &&
      (check radius impossible center cap l (r ++ [two]) b &&
       check radius impossible center cap l (r ++ [three]) c))

theorem ternary_digit (d : PartialQuotient) (h : d.val ≤ 3) :
    d = one ∨ d = two ∨ d = three := by
  have hp := d.property
  have he : d.val = 1 ∨ d.val = 2 ∨ d.val = 3 := by omega
  rcases he with h | h | h
  · exact Or.inl (Subtype.ext h)
  · exact Or.inr (Or.inl (Subtype.ext h))
  · exact Or.inr (Or.inr (Subtype.ext h))

/-- Soundness of recursive splitting, conditional only on the separate proof
that the actual prefixes cannot be pruned by `impossible` inside the radius. -/
theorem check_sound (radius : ℕ) (impossible : Word → Word → Bool) (center cap : ℚ)
    (u v : ℕ → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (legal : ∀ i ≤ radius, ∀ j ≤ radius, impossible (pref u i) (pref v j) = false)
    (tree : Tree) :
    ∀ i ≤ radius, ∀ j ≤ radius, check radius impossible center cap (pref u i) (pref v j) tree = true →
      (center : ℝ) + value 0 u + value 0 v ≤ (cap : ℝ) := by
  induction tree with
  | leaf =>
      intro i hi j hj h
      rw [check, legal i hi j hj, Bool.false_or] at h
      exact checkBox_sound u v hu hv i j center cap h
  | left a b c iha ihb ihc =>
      intro i hi j hj h
      simp only [check, Bool.and_eq_true_iff, decide_eq_true_eq, prefix_length] at h
      have hi' : i + 1 ≤ radius := h.1
      rcases ternary_digit (u i) (hu i) with h1 | h2 | h3
      · apply iha (i + 1) hi' j hj
        simpa only [prefix_succ, h1] using h.2.1
      · apply ihb (i + 1) hi' j hj
        simpa only [prefix_succ, h2] using h.2.2.1
      · apply ihc (i + 1) hi' j hj
        simpa only [prefix_succ, h3] using h.2.2.2
  | right a b c iha ihb ihc =>
      intro i hi j hj h
      simp only [check, Bool.and_eq_true_iff, decide_eq_true_eq, prefix_length] at h
      have hj' : j + 1 ≤ radius := h.1
      rcases ternary_digit (v j) (hv j) with h1 | h2 | h3
      · apply iha i hi (j + 1) hj'
        simpa only [prefix_succ, h1] using h.2.1
      · apply ihb i hi (j + 1) hj'
        simpa only [prefix_succ, h2] using h.2.2.1
      · apply ihc i hi (j + 1) hj'
        simpa only [prefix_succ, h3] using h.2.2.2

end Berstein.GuardTree


namespace Berstein.GuardCases
open HallRay.ContinuedFraction Berstein.GuardTree

structure Profile where
  leftRoot : List Nat
  rightRoot : List Nat
  bans : List (List Nat)
  cap : ℚ

def r7 : Profile :=
  ⟨[1,1,1,3,3], [1,2,1,3,2],
    [[1,3,1,3],[2,1,3,1,2],[3,1,1,1,3,1,2,1,3],[3,1,2,1,3,1,1,1,3],
     [3,1,3,1],[1,3,1,2,1,2,1,3,1],[3,1,2,1,2,1,3]], 4373476835167 / 10^12⟩

def w13 : Profile :=
  ⟨[1,1,1,3,2,1], [1,2,1,3,3,1],
    [[1,3,1,3],[2,1,3,1,2],[3,1,1,1,3,1,2,1,3],[3,1,2,1,3,1,1,1,3],
     [3,1,3,1],[1,3,1,2,1,2,1,3,1],[2,1,2,1,3,1,1,1,3,1,2,1,2]],
     4373637185009 / 10^12⟩

def hasBan (p : Profile) (word : List Nat) : Bool :=
  (List.range word.length).any fun i =>
    p.bans.any fun b => (word.drop i).take b.length == b

def rootAt (p : Profile) (k : Int) : Option Nat :=
  if k = 0 then some 3 else if k < 0 then p.leftRoot[(-k-1).toNat]?
  else p.rightRoot[(k-1).toNat]?

def wordOf (l r : Word) : List Nat := l.reverse.map Subtype.val ++ 3 :: r.map Subtype.val

def impossible (p : Profile) (center : Option Int) (l r : Word) : Bool :=
  let w := wordOf l r
  match center with
  | none => hasBan p w
  | some k =>
    let start := k - (l.length : Int)
    let mark := -start
    let mismatch := (w.zipIdx).any fun (d, i) =>
      match rootAt p (start + (i : Int)) with
      | none => false
      | some e => d != e
    mismatch ||
      (if mark < 0 ∨ (w.length : Int) ≤ mark then hasBan p w
       else hasBan p (w.take mark.toNat) || hasBan p (w.drop (mark.toNat + 1)))

-- Parser with explicit-fuel recursion. A split requires all three children
-- before it can return a Tree. An accepted input must end exactly at the root.
def parse (fuel : Nat) : List Char → Option (Tree × List Char) :=
  match fuel with
  | 0 => fun _ => none
  | n + 1 => fun tags =>
    match tags with
    | '.' :: rest => some (.leaf, rest)
    | tag :: rest =>
      if tag = 'L' ∨ tag = 'R' then do
        let (a, rest) ← parse n rest
        let (b, rest) ← parse n rest
        let (c, rest) ← parse n rest
        some (if tag = 'L' then .left a b c else .right a b c, rest)
      else none
    | [] => none

def decode (encoded : String) : Option Tree :=
  match parse 41 encoded.toList with
  | some (t, []) => some t
  | _ => none

def replay (p : Profile) (center : Option Int) (encoded : String) : Bool :=
  match decode encoded with
  | none => false
  | some t => check 20 (impossible p center) 3 p.cap [] [] t

private def crossExample : Word := [one,one,one,three,one,two,one,three]
theorem crossMarkNotPruned : impossible r7 (some (-4)) [] crossExample = false := by
  decide +kernel
theorem crossMarkWholeWindowWouldPrune : hasBan r7 (wordOf [] crossExample) = true := by
  decide +kernel
theorem crossMarkArtificialCapRejected :
    check 20 (impossible r7 (some (-4))) 3 3 [] crossExample .leaf = false := by
  decide +kernel

#print axioms Berstein.GuardTree.check_sound
#print axioms crossMarkArtificialCapRejected
end Berstein.GuardCases


namespace Berstein.GuardCases
open HallRay.ContinuedFraction Berstein.GuardTree

/-- Replay establishes the continued-fraction inequality for a pair of streams
once its actual prefixes are known not to be pruned by the case predicate. -/
theorem replay_sound (p : Profile) (ctr : Option Int) (encoded : String)
    (h : replay p ctr encoded = true) (u v : ℕ → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (legal : ∀ i ≤ 20, ∀ j ≤ 20, impossible p ctr (pref u i) (pref v j) = false) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (p.cap : ℝ) := by
  cases ht : decode encoded with
  | none => simp [replay, ht] at h
  | some t =>
    have ht' : check 20 (impossible p ctr) 3 p.cap [] [] t = true := by
      simpa [replay, ht] using h
    have H := check_sound 20 (impossible p ctr) 3 p.cap u v hu hv legal t
      0 (by decide) 0 (by decide)
    norm_num at H
    exact H (by simpa [pref] using ht')

#print axioms replay_sound
end Berstein.GuardCases


namespace Berstein.GuardCases
open HallRay.ContinuedFraction Berstein.GuardTree

/-- None of the forbidden words occurs in this finite, ordered digit list. -/
def Avoids (p : Profile) (w : List Nat) : Prop :=
  ∀ i < w.length, ∀ b ∈ p.bans, ((w.drop i).take b.length) ≠ b

theorem noBan_iff (p : Profile) (w : List Nat) :
    hasBan p w = false ↔ Avoids p w := by
  unfold hasBan Avoids
  simp only [List.any_eq_false, List.mem_range, Bool.not_eq_true, beq_eq_false_iff_ne]

def MarkFree (p : Profile) (k : Int) (l r : Word) : Prop :=
  let w := wordOf l r
  let start := k - (l.length : Int)
  let mark := -start
  if mark < 0 ∨ (w.length : Int) ≤ mark then Avoids p w
  else Avoids p (w.take mark.toNat) ∧ Avoids p (w.drop (mark.toNat + 1))

def FixedCompatible (p : Profile) (k : Int) (l r : Word) : Prop :=
  ∀ (d i : Nat), (d,i) ∈ (wordOf l r).zipIdx →
    ∀ e, rootAt p (k - (l.length : Int) + (i : Int)) = some e → d = e

theorem impossible_bulk_false (p : Profile) (l r : Word)
    (h : Avoids p (wordOf l r)) : impossible p none l r = false :=
  (noBan_iff _ _).2 h

theorem impossible_near_false (p : Profile) (k : Int) (l r : Word)
    (fixed : FixedCompatible p k l r) (h : MarkFree p k l r) :
    impossible p (some k) l r = false := by
  unfold impossible
  dsimp only
  apply Bool.or_eq_false_iff.mpr
  constructor
  · apply List.any_eq_false.mpr
    rintro ⟨d,i⟩ hm
    cases hroot : rootAt p (k - (l.length : Int) + (i : Int)) with
    | none => simp
    | some e => simp [fixed d i hm e hroot]
  · unfold MarkFree at h
    dsimp only at h
    split
    · rename_i out
      simp only [if_pos out] at h
      exact (noBan_iff _ _).2 h
    · rename_i inside
      simp only [if_neg inside] at h
      exact Bool.or_eq_false_iff.mpr ⟨(noBan_iff _ _).2 h.1, (noBan_iff _ _).2 h.2⟩

#print axioms impossible_near_false
end Berstein.GuardCases


namespace Berstein.GuardCases
open HallRay.ContinuedFraction Berstein.GuardTree

def window (s : Int → Nat) (start : Int) (n : Nat) : List Nat :=
  List.ofFn (fun i : Fin n ↦ s (start + i.val))

@[simp] theorem window_length (s : Int → Nat) (j : Int) (n : Nat) :
    (window s j n).length = n := by simp [window]

@[simp] theorem window_get (s : Int → Nat) (j : Int) (n i : Nat) (hi : i < n) :
    (window s j n)[i]'(by simpa using hi) = s (j + i) := by simp [window]

theorem take_window (s : Int → Nat) (j : Int) (n k : Nat) :
    (window s j n).take k = window s j (min k n) := by
  apply List.ext_getElem
  · simp
  · intro i h₁ h₂
    rw [List.getElem_take]
    simp [window]

theorem drop_window (s : Int → Nat) (j : Int) (n k : Nat) :
    (window s j n).drop k = window s (j+k) (n-k) := by
  apply List.ext_getElem
  · simp
  · intro i h₁ h₂
    rw [List.getElem_drop]
    simp [window, add_assoc]

theorem avoids_window (p : Profile) (s : Int → Nat) (j : Int) (n : Nat)
    (legal : ∀ (i : Int) (b : List Nat), j ≤ i → i + (b.length : Int) ≤ j + n →
      b ∈ p.bans → window s i b.length ≠ b) :
    Avoids p (window s j n) := by
  intro i hi b hb he
  simp only [window_length] at hi
  rw [drop_window, take_window] at he
  have hlen : min b.length (n-i) = b.length := by
    simpa only [window_length] using congrArg List.length he
  rw [hlen] at he
  apply legal (j+i) b (by omega) (by omega) hb he

theorem fixed_of_window (p : Profile) (s : Int → Nat) (k : Int) (l r : Word)
    (h : wordOf l r = window s (k - l.length) (wordOf l r).length)
    (fixed : ∀ j d, rootAt p j = some d → s j = d) :
    FixedCompatible p k l r := by
  intro d i hi e he
  rw [h] at hi
  obtain ⟨_, hi', hd⟩ := List.mem_zipIdx hi
  simp only [Nat.sub_zero, window, List.getElem_ofFn] at hd
  exact hd.trans (fixed _ e he)

/-- A ban can only prune a marked window if it lies in one actual arm. -/
def ArmAvoidance (p : Profile) (s : Int → Nat) : Prop :=
  ∀ (j : Int) (b : List Nat), b ∈ p.bans →
    (j + (b.length : Int) ≤ 0 ∨ 0 < j) → window s j b.length ≠ b

theorem near_of_stream_window (p : Profile) (s : Int → Nat) (k : Int) (l r : Word)
    (h : wordOf l r = window s (k - l.length) (wordOf l r).length)
    (fixed : ∀ j d, rootAt p j = some d → s j = d)
    (hbans : ArmAvoidance p s) :
    impossible p (some k) l r = false := by
  apply impossible_near_false _ _ _ _ (fixed_of_window p s k l r h fixed)
  unfold MarkFree
  dsimp only
  let j : Int := k - l.length
  let n : ℕ := (wordOf l r).length
  change (if -j < 0 ∨ (n : Int) ≤ -j then Avoids p (wordOf l r)
    else Avoids p ((wordOf l r).take (-j).toNat) ∧
      Avoids p ((wordOf l r).drop ((-j).toNat + 1)))
  have hw : wordOf l r = window s j n := h
  by_cases hout : -j < 0 ∨ (n : Int) ≤ -j
  · rw [if_pos hout, hw]
    apply avoids_window
    intro i b hlo hhi hb
    apply hbans i b hb
    rcases hout with hright | hleft
    · right; omega
    · left; omega
  · rw [if_neg hout, hw, take_window, drop_window]
    have hj : j ≤ 0 := by omega
    have hend : j + (n : Int) > 0 := by omega
    have hcast : (((-j).toNat : ℕ) : Int) = -j := Int.toNat_of_nonneg (by omega)
    constructor
    · apply avoids_window
      intro i b hlo hhi hb
      apply hbans i b hb
      left
      have hm : min (-j).toNat n ≤ (-j).toNat := min_le_left _ _
      omega
    · apply avoids_window
      intro i b hlo hhi hb
      apply hbans i b hb
      right
      omega

#print axioms near_of_stream_window
end Berstein.GuardCases


namespace Berstein.GuardCases
open HallRay.ContinuedFraction Berstein.GuardTree

def outwardLeft (s : Int → PartialQuotient) (k : Int) (i : Nat) : PartialQuotient :=
  s (k - ((i : Int) + 1))

def outwardRight (s : Int → PartialQuotient) (k : Int) (i : Nat) : PartialQuotient :=
  s (k + ((i : Int) + 1))

theorem wordOf_stream (s : Int → PartialQuotient) (k : Int) (i j : Nat)
    (center : (s k).val = 3) :
    wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j) =
      window (fun h ↦ (s h).val) (k - i) (i + 1 + j) := by
  apply List.ext_getElem
  · simp [wordOf]; omega
  · intro n h₁ h₂
    have hn : n < i + 1 + j := by simpa only [window_length] using h₂
    simp only [wordOf, window, List.getElem_ofFn]
    by_cases hl : n < i
    · rw [List.getElem_append_left (by simpa using hl), List.getElem_map, List.getElem_reverse]
      simp only [pref, List.getElem_map, List.getElem_range, List.length_map, List.length_range,
        outwardLeft]
      congr 2
      omega
    · rw [List.getElem_append_right (by simpa using Nat.le_of_not_gt hl)]
      simp only [List.length_map, List.length_reverse, prefix_length]
      rcases Nat.eq_or_lt_of_le (Nat.le_of_not_gt hl) with h | h
      · subst n
        simp [center]
      · obtain ⟨m, hm⟩ : ∃ m : Nat, n = i + 1 + m := ⟨n-i-1, by omega⟩
        subst n
        have hh : i + 1 + m - i = m + 1 := by omega
        simp only [hh, List.getElem_cons_succ, pref, List.getElem_map, List.getElem_range,
          outwardRight]
        congr 2
        omega

theorem near_replay_on_stream (p : Profile) (k : Int) (encoded : String)
    (h : replay p (some k) encoded = true) (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (center : (s k).val = 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmAvoidance p (fun z ↦ (s z).val)) :
    (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (p.cap : ℝ) := by
  apply replay_sound p (some k) encoded h _ _ (fun _ ↦ hs _) (fun _ ↦ hs _)
  intro i _ j _
  apply near_of_stream_window _ (fun z ↦ (s z).val) _ _ _ _ fixed bans
  have hlen : (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)).length = i + 1 + j := by
    simp [wordOf]; omega
  change wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j) =
    window (fun z ↦ (s z).val) (k - (pref (outwardLeft s k) i).length)
      (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)).length
  rw [hlen, prefix_length]
  exact wordOf_stream s k i j center

theorem bulk_replay_on_stream (p : Profile) (k : Int) (encoded : String)
    (h : replay p none encoded = true) (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (center : (s k).val = 3)
    (far : k < -20 ∨ 20 < k)
    (bans : ArmAvoidance p (fun z ↦ (s z).val)) :
    (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (p.cap : ℝ) := by
  apply replay_sound p none encoded h _ _ (fun _ ↦ hs _) (fun _ ↦ hs _)
  intro i hi j hj
  apply impossible_bulk_false
  change Avoids p (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j))
  rw [wordOf_stream s k i j center]
  apply avoids_window
  intro z b hlo hhi hb
  exact bans z b hb (by rcases far with hf | hf <;> omega)

def regionalCase (k : Int) : Option Int :=
  if -20 ≤ k ∧ k ≤ 20 then some k else none

/-- Given replay receipts for all needed cases, every noncentral local height
is bounded on a rooted two-sided ternary sequence with legal separate arms. -/
theorem all_noncentral (p : Profile) (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmAvoidance p (fun z ↦ (s z).val))
    (small : (18 / 5 : ℚ) ≤ p.cap)
    (receipts : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true) :
    ∀ k : Int, k ≠ 0 →
      ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (p.cap : ℝ) := by
  intro k hk
  by_cases hc : (s k).val = 3
  · obtain ⟨enc,henc⟩ := receipts k hk
    rw [hc]
    by_cases hn : -20 ≤ k ∧ k ≤ 20
    · simp only [regionalCase, if_pos hn] at henc
      exact near_replay_on_stream p k enc henc s hs hc fixed bans
    · simp only [regionalCase, if_neg hn] at henc
      exact bulk_replay_on_stream p k enc henc s hs hc (by omega) bans
  · have hsmall : (s k).val ≤ 2 := by have := hs k; omega
    have hsmallR : ((s k).val : ℝ) ≤ 2 := by exact_mod_cast hsmall
    have hL := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardLeft s k) (fun _ ↦ hs _)).2
    have hR := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardRight s k) (fun _ ↦ hs _)).2
    have hcap : (((18 / 5 : ℚ) : ℝ)) ≤ (p.cap : ℝ) := by exact_mod_cast small
    push_cast at hcap
    linarith

#print axioms all_noncentral
#print axioms near_replay_on_stream
end Berstein.GuardCases

namespace Berstein.GuardCases
set_option maxRecDepth 4000
def r7Cases : List (Option Int × String) := [
  (none, "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLRL..R..LRLR.LRL..R.LRL.R.LRL.R......................................................RLRL.R..LRL.R.LRL.R...R.LRLR.LRL..R..LRLR...RLRL.R..LRL.R.LRL.R...R...............................................R.............."),
  (some (-20), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLRL..R..LRLR.LR........................................RLRL.R..LRL.R.LRL.R...R.LRLR.LRL..R..LRLR...RLR..................................R.............."),
  (some (-19), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLRL..R..LRLR.....................................RLRL.R..LRL.R.LRL.R...R.LRLR.LRL..R..LRLR...R..............................R.............."),
  (some (-18), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLRL..R..LR.................................RLRL.R..LRL.R.LRL.R...R.LRLR.LRL..R..LR...........................R.............."),
  (some (-17), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLRL..R..LR.................................RLRL.R..LRL.R.LRL.R...R.LRLR.LRL..R..LR...........................R.............."),
  (some (-16), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLR.............................RLRL.R..LRL.R.LRL.R...R.LRLR.LR.......................R.............."),
  (some (-15), "LRLR.LRL..R.LRL.R.LRL.R..LRL.R.........................RLRL.R..LRL.R.LRL.R...R.LRLR....................R.............."),
  (some (-14), "LRLR.LRL..R.LRL.R.LRL.R..LR......................RLRL.R..LRL.R.LRL.R...R.LR................R.............."),
  (some (-13), "LRLR.LRL..R.LRL.R.LRL.R..LR......................RLRL.R..LRL.R.LRL.R...R.............R.............."),
  (some (-12), "LRLR.LRL..R.LRL.R.LR.................RLRL.R..LRL.R.LR...........R.............."),
  (some (-11), "LRLR.LRL..R.LRL.R..............RLRL.R..LRL.R........R.............."),
  (some (-10), "LRLR.LRL..R.LR...........RLRL.R..LR.....R.............."),
  (some (-9), "LRLR.LRL..R........RLRL.R..LR.....R.............."),
  (some (-8), "LRLR.LR......RLR............"),
  (some (-7), "LRLR...R........"),
  (some (-6), "LR....."),
  (some (-5), "LR....."),
  (some (-4), "L..."),
  (some (-3), "."),
  (some (-2), "."),
  (some (-1), "."),
  (some (1), "."),
  (some (2), "."),
  (some (3), "."),
  (some (4), "LR....."),
  (some (5), "."),
  (some (6), "L..."),
  (some (7), "LRL.RL.........."),
  (some (8), "LRLR.L....RL.........."),
  (some (9), "LRLR.LRL........RLRL.R..L..............."),
  (some (10), "LRLR.LRL..R.L.........RLRL.R..L...R.............."),
  (some (11), "LRLR.LRL..R.LRL.R.L...............RLRL.R..LRL.R.L.........R.............."),
  (some (12), "LRLR.LRL..R.LRL.R.L...............RLRL.R..LRL.R.L.........R.............."),
  (some (13), "LRLR.LRL..R.LRL.R.LRL.R..L....................RLRL.R..LRL.R.LRL.R..............R.............."),
  (some (14), "LRLR.LRL..R.LRL.R.LRL.R..L....................RLRL.R..LRL.R.LRL.R...R.L..............R.............."),
  (some (15), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RL...........................RLRL.R..LRL.R.LRL.R...R.LRL..................R.............."),
  (some (16), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RL...........................RLRL.R..LRL.R.LRL.R...R.LRLR.L.....................R.............."),
  (some (17), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLRL...............................RLRL.R..LRL.R.LRL.R...R.LRLR.LRL.........................R.............."),
  (some (18), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLRL..R..L...............................RLRL.R..LRL.R.LRL.R...R.LRLR.LRL..R..L.........................R.............."),
  (some (19), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLRL..R..LRL...................................RLRL.R..LRL.R.LRL.R...R.LRLR.LRL..R..LRL.RL................................R.............."),
  (some (20), "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLRL..R..LRLR.L......................................RLRL.R..LRL.R.LRL.R...R.LRLR.LRL..R..LRLR...RL................................R..............")
]
def r7_bulk_encoded : String := "LRLR.LRL..R.LRL.R.LRL.R..LRL.RLRL..R..LRLR.LRL..R.LRL.R.LRL.R......................................................RLRL.R..LRL.R.LRL.R...R.LRLR.LRL..R..LRLR...RLRL.R..LRL.R.LRL.R...R...............................................R.............."
theorem r7_bulk_ok : replay r7 none r7_bulk_encoded = true := by decide +kernel
#print axioms r7_bulk_ok
def r7_m4_encoded : String := "L..."
theorem r7_m4_ok : replay r7 (some (-4)) r7_m4_encoded = true := by decide +kernel
#print axioms r7_m4_ok
def w13Cases : List (Option Int × String) := [
  (none, "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.LRL.......LR.L.R..LRL..RLRL...L...L.....LRL...L...L.....LR.LRLRL...L...L.....LRL...L...L.....LRL.R.LRL...L...L.....LR.L...L......L...L.......LRLRL...L...L.....LRL...L...L.....LRL...L...L.........L..RLRL...L...L.....LRL...L...L.....LRL...L...L.....L..R..LRL...L...L........L...........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R..LRL.R...R.......R..L.RLR...R...R.LRLR..LRLR...R...R.....RLR...R...R.....RLR...R...R.....R..LRLR...R...R.....RLR...R...R.....RLR...R...R.....R..L.RLRLRLR...R...R.....RLR...R...R.....RLR...R...R.......RLRLR...R...R.....RLR...R...R.....RLR...R...R.......RLRLR...R.LRLR...R...R.....RLR...R...R.....RLR...R...R......R.L.RLR...R...R.....RLR...R...R........RLR...R...R.....RLR...R...R.........RLRLRLR...R...R.....RLR...R...R.....RL.R...R.......RLRLR...R...R.....RLR...R...R.....RLR...R...R.......RLRLR...R...R.....RLR...R...R.....RLR...R...R...........RLR..LRLR...R...R.....RLR...R...R.....RLR...R...R.....R..LRLR...R...R.....RLR...R...R.....RLR...R...R.....R..LRLR...R...R.....RLR...R...R.....RLR...R...R.......RLR...R...R..LRLR...R...R.....RLR...R...R.....RLR...R...R..........RLR...R...R.............RLR...R...R..........R.............."),
  (some (-20), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.LRL.......LR.L.R..LRL..RLR.L........L..RLR.L........L..R......L...........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R..LRL.R...R.......R..L.RLR...R...R.LRLR...R...R.....RLR...R...R.....RLR...R...R........RLR...R...R.............RLR...R...R..........R.............."),
  (some (-19), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.LRL.......LR.L.R..LRL..R.LR..L...........L...........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R..LRL.R...R.......R..L.RLR...R...R.LRLR...R...R.....RLR...R...R.....RLR...R...R........RLR...R...R.............RLR...R...R..........R.............."),
  (some (-18), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.LRL.......LR.L.R....L...........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R..LRL.R...R.......R..L.RLR...R...R.....RLR...R...R.............RLR...R...R..........R.............."),
  (some (-17), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.LRL.......LR...........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R..LRL.R...R.......R..L.RLR...R...R.LR...R...R......RLR...R...R.............RLR...R...R..........R.............."),
  (some (-16), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R...R...........RLR...R...R..........R.............."),
  (some (-15), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.LR............L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R...R...........RLR...R...R..........R.............."),
  (some (-14), "LRLR.LRL..R.LRL.R..LR.LR.....L................RLRL.R..LRL.R...R.L.RLR...R...RLR.........RLR...R...R..........R.............."),
  (some (-13), "LRLR.LRL..R.LRL.R..LR................RLRL.R..LRL.R...R.L.RLR...R...R.....RLR...R...R..........R.............."),
  (some (-12), "LRLR.LRL..R.LRL.R..............RLRL.R..LRL.R...R.......R.............."),
  (some (-11), "LRLR.LRL..R.LRL.R..............RLRL.R..LRL.R...R.L.R...R........R.............."),
  (some (-10), "LRLR.LRL..R........RLRL.R...R.............."),
  (some (-9), "LRLR.LRL..R.LR...........RLRL.R...R.............."),
  (some (-8), "LRLR...RLR............"),
  (some (-7), "LRLR.LR......R........"),
  (some (-6), "."),
  (some (-5), "."),
  (some (-4), "L..."),
  (some (-3), "."),
  (some (-2), "."),
  (some (-1), "."),
  (some (1), "."),
  (some (2), "."),
  (some (3), "."),
  (some (4), "LR....."),
  (some (5), "L..."),
  (some (6), "."),
  (some (7), "LRL......."),
  (some (8), "LRLR.L.........."),
  (some (9), "LRLR.LRL..R.L.........RLRL..R.............."),
  (some (10), "LRLR.LRL........RLRL.............."),
  (some (11), "LRLR.LRL..R.LRL.............RLRL.R..LRL..R.L..RLR............R.............."),
  (some (12), "LRLR.LRL..R.LRL.............RLRL.R..LRL.......R.............."),
  (some (13), "LRLR.LRL..R.LRL.R..LR.L...L................RLRL.R..LRL.R...R.L........R.............."),
  (some (14), "LRLR.LRL..R.LRL.R..LR.LR..L.....L................RLRL.R..LRL.R...R.L.RLR.......RLR............R.............."),
  (some (15), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.L...L.........L................RLRL.R..LRL.R...R.L.RLR...R...RLRL..R..L..RLR...............RLR...R...R..........R.............."),
  (some (16), "LRLR.LRL..R.LRL.R..LR.LR..LRL.........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR.............RLR...R...R..........R.............."),
  (some (17), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.LRL.......LR.L...L...........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R..LRL..R.......R..L...........RLR...R...R..........R.............."),
  (some (18), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.LRL.......LR.L...L...........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R..LRL.......R..L.RLR.......RLR...............RLR...R...R..........R.............."),
  (some (19), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.LRL.......LR.L.R..LRL..RL...L...L...L..RL...L...L...L..R..L......L...........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R..LRL.R...R.......R..L.RLR...R...R.LRL..R..L..RLRL.RLR.....................RLR...R...R.............RLR...R...R..........R.............."),
  (some (20), "LRLR.LRL..R.LRL.R..LR.LR..LRL..R.LRL.......LR.L.R..LRL...L...L......L...........L................RLRL.R..LRL.R...R.L.RLR...R...RLRLR...R..LRL.R...R.......R..L.RLR...R...R.LRLR..L..RL..R.........RLR..L..RL..R.........RLR..........RLR...R...R.............RLR...R...R..........R..............")
]
def auditProfile (p : Profile) (cases : List (Option Int × String)) : IO Unit := do
  let expected := none :: ((List.range 41).filter (· != 20)).map (fun k ↦ some ((k : Int) - 20))
  unless cases.map Prod.fst == expected do throw (IO.userError "missing or misplaced case")
  for (ctr, enc) in cases do
    unless replay p ctr enc do throw (IO.userError s!"case rejected: {ctr}")
  let bulk ← match cases with
    | (none, enc) :: _ => pure enc
    | _ => throw (IO.userError "missing bulk")
  let truncated := (bulk.dropEnd 1).toString
  if replay p none truncated || replay p none (bulk ++ ".") then
    throw (IO.userError "malformed encoding accepted")
  IO.println s!"{cases.length} accepted cases; truncated and extra input rejected"

#eval auditProfile r7 r7Cases
#eval auditProfile w13 w13Cases
end Berstein.GuardCases

