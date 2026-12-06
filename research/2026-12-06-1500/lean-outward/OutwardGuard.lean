import FastGuardBase

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.FastGuard

def reversed (p : Profile) : Profile := { p with bans := p.bans.map List.reverse }

def region (p : Profile) (start : Int) (w : List Nat) : Bool :=
  let mark := -start
  if mark < 0 then hasBan p w
  else if (w.length : Int) ≤ mark then hasBan (reversed p) w
  else hasBan (reversed p) (w.take mark.toNat) ||
    hasBan p (w.drop (mark.toNat + 1))

def reject (p : Profile) (center : Option Int) (l r : Word) : Bool :=
  let w := wordOf l r
  match center with
  | none => hasBan p w
  | some k =>
    let start := k - (l.length : Int)
    let mismatch := (w.zipIdx).any fun (d, i) =>
      match rootAt p (start + (i : Int)) with
      | none => false
      | some e => d != e
    mismatch || region p start w

def ArmWindows (p : Profile) (s : Int → Nat) : Prop :=
  (∀ (j : Int) (b : List Nat), b ∈ (reversed p).bans →
    j + (b.length : Int) ≤ 0 → window s j b.length ≠ b) ∧
  (∀ (j : Int) (b : List Nat), b ∈ p.bans →
    0 < j → window s j b.length ≠ b)

theorem region_window (p : Profile) (s : Int → Nat) (j : Int) (n : Nat)
    (hs : ArmWindows p s) : region p j (window s j n) = false := by
  unfold region
  dsimp only
  simp only [window_length]
  split
  · rename_i hright
    apply (noBan_iff _ _).2
    apply avoids_window
    intro i b hlo hhi hb
    exact hs.2 i b hb (by omega)
  · rename_i hright
    split
    · rename_i hleft
      apply (noBan_iff _ _).2
      apply avoids_window
      intro i b hlo hhi hb
      exact hs.1 i b hb (by omega)
    · rename_i hleft
      rw [take_window,drop_window]
      apply Bool.or_eq_false_iff.mpr
      constructor
      · apply (noBan_iff _ _).2
        apply avoids_window
        intro i b hlo hhi hb
        have hp : (((-j).toNat : Nat) : Int) = -j := Int.toNat_of_nonneg (by omega)
        have hm : min (-j).toNat n ≤ (-j).toNat := min_le_left _ _
        exact hs.1 i b hb (by omega)
      · apply (noBan_iff _ _).2
        apply avoids_window
        intro i b hlo hhi hb
        exact hs.2 i b hb (by omega)

theorem reject_of_window (p : Profile) (s : Int → Nat) (k : Int) (l r : Word)
    (hw : wordOf l r = window s (k - l.length) (wordOf l r).length)
    (hf : ∀ j d, rootAt p j = some d → s j = d)
    (hl : ArmWindows p s) : reject p (some k) l r = false := by
  have fixed := fixed_of_window p s k l r hw hf
  unfold reject
  dsimp only
  apply Bool.or_eq_false_iff.mpr
  constructor
  · apply List.any_eq_false.mpr
    rintro ⟨d,i⟩ hm
    cases hroot : rootAt p (k - (l.length : Int) + (i : Int)) with
    | none => simp
    | some e => simp [fixed d i hm e hroot]
  · rw [hw]
    exact region_window _ _ _ _ hl

def checked (p : Profile) (r : Nat) (ctr : Option Int) (encoded : String) : Bool :=
  match parse (2*r+1) encoded.toList with
  | some (t, []) => checkFast r (reject p ctr) 3 p.cap [] [] t
  | _ => false

theorem checked_sound (p : Profile) (r : Nat) (ctr : Option Int) (encoded : String)
    (h : checked p r ctr encoded = true) (u v : Nat → PartialQuotient)
    (hu : ∀ j, (u j).val ≤ 3) (hv : ∀ j, (v j).val ≤ 3)
    (legal : ∀ i ≤ r, ∀ j ≤ r, reject p ctr (pref u i) (pref v j) = false) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (p.cap : ℝ) := by
  unfold checked at h
  split at h
  · rename_i t ht
    rw [checkFast_eq] at h
    have H := check_sound r (reject p ctr) 3 p.cap u v hu hv legal t 0 (by omega) 0 (by omega)
    norm_num at H
    exact H (by simpa [pref] using h)
  · simp at h

#print axioms region_window
#print axioms reject_of_window
#print axioms checked_sound
end Berstein.OutwardGuard
