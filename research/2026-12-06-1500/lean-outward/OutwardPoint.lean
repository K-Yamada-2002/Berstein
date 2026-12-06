import OutwardRooted
import R7Point

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.PrefixPath Berstein.SuffixTransport Berstein.CFPrefixBounds Berstein.R7Point

def pointLeft : Word := [one,one,one,three,three,three,two,one,two,one,three,two,two]
def pointRight : Word := [one,two,one,three,two,one,three,three,three,two,three,three,two,two]

theorem tail_profile (w : Word)
    (h : hasBan profile (w.map Subtype.val ++ [2]) = false)
    (s : checkSummary profile [2] (w.map Subtype.val ++ [2]) = true) :
    ∀ n : Nat, Avoids profile ((pref (digits w) n).map Subtype.val) := by
  have ne : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]
  have loop : checkStep profile [2] [2] [2] = true := by decide +kernel
  have all (n : Nat) : Avoids profile (w.map Subtype.val ++ List.replicate (n+1) 2) ∧
      Summary profile [2] (w.map Subtype.val ++ List.replicate (n+1) 2) := by
    induction n with
    | zero => exact ⟨(noBan_iff _ _).mp h,checkSummary_sound _ _ _ s⟩
    | succ n ih =>
      have z := checkStep_sound profile [2] [2] [2] _ loop ih.1 ih.2 ne
      have eq : w.map Subtype.val ++ List.replicate (n+1+1) 2 =
          (w.map Subtype.val ++ List.replicate (n+1) 2) ++ [2] := by
        rw [List.replicate_succ',List.append_assoc]
      rwa [eq]
  intro n
  have z := (all n).1
  rw [← nat_digits] at z
  exact avoids_prefix profile ((pref_nested (digits w) (show n ≤ w.length+n+1 by omega)).map _) z

noncomputable def outwardPoint : ℝ := 3 + value 0 (digits pointLeft) + value 0 (digits pointRight)

abbrev lower : ℚ := 437347677057858 / 10^14
abbrev upper : ℚ := 437347677057860 / 10^14
def approxL := enclose (pointLeft ++ List.replicate 24 two) box
def approxR := enclose (pointRight ++ List.replicate 24 two) box

theorem approx_inequalities :
    lower ≤ 3 + approxL.lo + approxR.lo ∧ 3 + approxL.hi + approxR.hi ≤ upper := by
  decide +kernel

theorem in_bracket : outwardPoint ∈ Set.Icc (lower : ℝ) (upper : ℝ) := by
  have hl := approx_sound pointLeft 24
  have hr := approx_sound pointRight 24
  have h1 := Rat.cast_le (K := ℝ) |>.mpr approx_inequalities.1
  have h2 := Rat.cast_le (K := ℝ) |>.mpr approx_inequalities.2
  push_cast at h1 h2
  dsimp only [approxL,approxR] at h1 h2
  constructor
  · unfold outwardPoint
    have he : (lower : ℝ) = 437347677057858 / 10 ^ 14 := by norm_num [lower]
    rw [he]
    linarith [hl.1,hr.1]
  · unfold outwardPoint
    have he : (upper : ℝ) = 437347677057860 / 10 ^ 14 := by norm_num [upper]
    rw [he]
    linarith [hl.2,hr.2]

theorem example_markov : outwardPoint ∈ Berstein.markovSpectrum := by
  apply markov_of_outward_arms (digits pointLeft) (digits pointRight)
    (digits_ternary _ (by decide +kernel)) (digits_ternary _ (by decide +kernel))
    (by decide +kernel) (by decide +kernel)
    (tail_profile _ (by decide +kernel) (by decide +kernel))
    (tail_profile _ (by decide +kernel) (by decide +kernel))
  · have h : profile.cap ≤ lower := by decide +kernel
    exact (Rat.cast_le (K := ℝ) |>.mpr h).trans in_bracket.1
  · rfl

#print axioms example_markov
#print axioms in_bracket
end Berstein.OutwardGuard
