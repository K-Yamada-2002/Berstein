import TernaryMarkovReceipt
import R7PointExact

namespace Berstein.W13Point
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.Splice20
open Berstein.PrefixPath Berstein.SuffixTransport Berstein.CFPrefixBounds Berstein.R7Point
open Berstein.ProfilePaths Berstein.TernaryMarkovReceipt Berstein.Pad20

def L : Word := [one,one,one,three,two,one,one,one]
def R : Word := [one,two,one,three,three,one,two]

private theorem ne : ∀ b ∈ w13.bans, b ≠ [] := by simp [w13]
private theorem rev : ∀ b ∈ w13.bans, b.reverse ∈ w13.bans := by
  intro b hb
  simp [w13] at hb
  rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

theorem tail_legal_w13 (root : Word)
    (h : hasBan w13 (root.map Subtype.val ++ [2]) = false)
    (s : checkSummary w13 [2] (root.map Subtype.val ++ [2]) = true) :
    ∀ k : Nat, Avoids w13 ((pref (digits root) k).map Subtype.val) := by
  have loop : checkStep w13 [2] [2] [2] = true := by decide +kernel
  have all (n : Nat) : Avoids w13 (root.map Subtype.val ++ List.replicate (n+1) 2) ∧
      Summary w13 [2] (root.map Subtype.val ++ List.replicate (n+1) 2) := by
    induction n with
    | zero => exact ⟨(noBan_iff _ _).mp h,checkSummary_sound _ _ _ s⟩
    | succ n ih =>
      have z := checkStep_sound w13 [2] [2] [2] _ loop ih.1 ih.2 ne
      have eq : root.map Subtype.val ++ List.replicate (n+1+1) 2 =
          (root.map Subtype.val ++ List.replicate (n+1) 2) ++ [2] := by
        rw [List.replicate_succ',List.append_assoc]
      rwa [eq]
  intro k
  have z := (all k).1
  rw [← nat_digits] at z
  exact avoids_prefix w13 ((pref_nested (digits root) (show k ≤ root.length+k+1 by omega)).map _) z

noncomputable def valueAt : ℝ := 3 + value 0 (digits L) + value 0 (digits R)

theorem point_in_span : W13RootData.span.mem valueAt := by
  let l := enclose (L ++ List.replicate 18 two) box
  let r := enclose (R ++ List.replicate 18 two) box
  have hb : W13RootData.span.lo ≤ 3+l.lo+r.lo ∧ 3+l.hi+r.hi ≤ W13RootData.span.hi := by
    decide +kernel
  have hl := approx_sound L 18
  have hr := approx_sound R 18
  have H := Rat.cast_le (K := ℝ) |>.mpr hb.1
  have K := Rat.cast_le (K := ℝ) |>.mpr hb.2
  push_cast at H K
  dsimp only [l,r] at H K
  exact ⟨by unfold valueAt; linarith [hl.1,hr.1],by unfold valueAt; linarith [hl.2,hr.2]⟩

/-- An end-to-end W13 kernel example, independent of the large graph. -/
theorem point_verified : valueAt ∈ ternaryMarkovSpectrum ∩ ternaryPerronSpectrum := by
  let u := digits L
  let v := digits R
  let s := rooted u v
  have ht := root_ternary u v
    (digits_ternary _ (by decide +kernel)) (digits_ternary _ (by decide +kernel))
  have hf := root_fixed w13 u v
    (smallerRoot w13.leftRoot L u (by decide +kernel) (rootPref L))
    (smallerRoot w13.rightRoot R v (by decide +kernel) (rootPref R))
  have bans := root_avoids w13 u v ne rev
    (tail_legal_w13 L (by decide +kernel) (by decide +kernel))
    (tail_legal_w13 R (by decide +kernel) (by decide +kernel))
  have eq : 3 + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = valueAt := by
    simp [s,u,v,root_left,root_right,valueAt]
  have bound : (w13.cap : ℝ) ≤ valueAt := by
    have e : (w13.cap : ℝ) = (W13RootData.span.lo : ℝ) := by norm_num [w13,W13RootData.span]
    rw [e]; exact point_in_span.1
  exact ⟨ternary_markov_of_rooted w13 s ht hf bans (by decide +kernel)
      w13_guard_receipts valueAt bound eq,
    perron_of_rooted w13 s ht hf bans true ne rev w13_seam (by decide +kernel)
      w13_guard_receipts valueAt eq bound⟩

#print axioms point_in_span
#print axioms point_verified
end Berstein.W13Point
