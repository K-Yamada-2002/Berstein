import R7Entry
import R7GuardKernel
import SuffixTransport

namespace Berstein.R7Point
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.Splice20
open Berstein.PrefixPath Berstein.SuffixTransport Berstein.CFPrefixBounds

def digits (root : Word) (n : ℕ) : PartialQuotient := root[n]?.getD two

def leftPrefix : Word := [one,one,one,three,three]
def rightPrefix : Word := [one,two,one,three,two]

theorem pref_approx (root : Word) (n : ℕ) :
    pref (digits root) (root.length+n) = root ++ List.replicate n two := by
  apply List.ext_getElem
  · simp
  · intro i hx hy
    by_cases h : i < root.length
    · simp [pref,digits,List.getElem_append_left h,List.getElem?_eq_getElem h]
    · have hh : root.length ≤ i := by omega
      simp [pref,digits,List.getElem_append_right hh,List.getElem?_eq_none hh]

theorem nat_digits (root : Word) (k : Nat) :
    (pref (digits root) (root.length + k)).map Subtype.val =
      root.map Subtype.val ++ List.replicate k 2 := by
  rw [pref_approx,List.map_append,List.map_replicate]
  rfl

theorem rootPref (root : Word) : pref (digits root) root.length = root := by
  apply List.ext_getElem
  · simp
  · intro i _ hi
    simp [pref,digits,List.getElem?_eq_getElem hi]

theorem digits_ternary (root : Word) (h : ∀ d ∈ root, d.val ≤ 3) :
    ∀ k, (digits root k).val ≤ 3 := by
  intro k
  by_cases hk : k < root.length
  · simpa [digits,List.getElem?_eq_getElem hk] using h root[k] (List.getElem_mem hk)
  · have hh : root.length ≤ k := by omega
    have E : digits root k = two := by simp [digits,List.getElem?_eq_none hh]
    rw [E]
    decide

theorem two_loop : checkStep r7 [2] [2] [2] = true := by decide +kernel

theorem tail_legal (root : Word)
    (h : hasBan r7 (root.map Subtype.val ++ [2]) = false)
    (s : checkSummary r7 [2] (root.map Subtype.val ++ [2]) = true) :
    ∀ k : Nat, Avoids r7 ((pref (digits root) k).map Subtype.val) := by
  have ne : ∀ b ∈ r7.bans, b ≠ [] := by simp [r7]
  have all (n : Nat) : Avoids r7 (root.map Subtype.val ++ List.replicate (n+1) 2) ∧
      Summary r7 [2] (root.map Subtype.val ++ List.replicate (n+1) 2) := by
    induction n with
    | zero => exact ⟨(noBan_iff _ _).mp h,checkSummary_sound _ _ _ s⟩
    | succ n ih =>
      have z := checkStep_sound r7 [2] [2] [2] _ two_loop ih.1 ih.2 ne
      have eq : root.map Subtype.val ++ List.replicate (n+1+1) 2 =
          (root.map Subtype.val ++ List.replicate (n+1) 2) ++ [2] := by
        rw [List.replicate_succ',List.append_assoc]
      rwa [eq]
  intro k
  have z := (all k).1
  rw [← nat_digits] at z
  exact avoids_prefix r7 ((pref_nested (digits root) (show k ≤ root.length+k+1 by omega)).map _) z

noncomputable def point : ℝ := 3 + value 0 (digits leftPrefix) + value 0 (digits rightPrefix)

def box : Berstein.QBounds := ⟨0,1⟩
def leftApprox : Word := leftPrefix ++ List.replicate 18 two
def rightApprox : Word := rightPrefix ++ List.replicate 18 two

theorem approx_sound (root : Word) (n : ℕ) :
    (enclose (root ++ List.replicate n two) box).mem (value 0 (digits root)) := by
  have h := value_sound (digits root) (root.length+n) box (by decide)
    (by simpa [box,Berstein.QBounds.mem] using value_zero_mem_Icc (fun k => digits root (root.length+n+k)))
  change (enclose (pref (digits root) (root.length+n)) box).mem _ at h
  rwa [pref_approx] at h

theorem approx_bounds :
    R7Entry.releaseLo ≤ 3 + (enclose leftApprox box).lo + (enclose rightApprox box).lo ∧
    3 + (enclose leftApprox box).hi + (enclose rightApprox box).hi ≤ R7Entry.releaseHi := by decide +kernel

theorem point_in_release :
    point ∈ Set.Icc (R7Entry.releaseLo : ℝ) (R7Entry.releaseHi : ℝ) := by
  have hl := approx_sound leftPrefix 18
  have hr := approx_sound rightPrefix 18
  have h1 := Rat.cast_le (K := ℝ) |>.mpr approx_bounds.1
  have h2 := Rat.cast_le (K := ℝ) |>.mpr approx_bounds.2
  push_cast at h1 h2
  dsimp only [leftApprox,rightApprox] at h1 h2
  exact ⟨by unfold point; linarith [hl.1,hr.1],
    by unfold point; linarith [hl.2,hr.2]⟩

/-- A concrete spectral point, already inside the released interval. This
exercises both spectral conclusions with kernel-certified finite guards. It
is not an interval proof and uses no successor graph certificate. -/
theorem point_verified : point ∈ Berstein.markovSpectrum ∩ ternaryPerronSpectrum := by
  let u := digits leftPrefix
  let v := digits rightPrefix
  let s := rooted u v
  have ht := root_ternary u v
    (digits_ternary _ (by decide +kernel)) (digits_ternary _ (by decide +kernel))
  have hf : ∀ z d, rootAt r7 z = some d → (s z).val = d := by
    apply root_fixed
    · change (pref (digits leftPrefix) leftPrefix.length).map Subtype.val = _
      rw [rootPref]; rfl
    · change (pref (digits rightPrefix) rightPrefix.length).map Subtype.val = _
      rw [rootPref]; rfl
  have ne : ∀ b ∈ r7.bans, b ≠ [] := by simp [r7]
  have rev : ∀ b ∈ r7.bans, b.reverse ∈ r7.bans := by
    intro b hb
    simp [r7] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  have bans := root_avoids r7 u v ne rev
    (tail_legal leftPrefix (by decide +kernel) (by decide +kernel))
    (tail_legal rightPrefix (by decide +kernel) (by decide +kernel))
  have eq : 3 + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = point := by
    simp [s,u,v,root_left,root_right,point]
  have bound : (r7.cap : ℝ) ≤ point := by
    have E : (r7.cap : ℝ) = (R7Entry.releaseLo : ℝ) := by norm_num [r7,R7Entry.releaseLo]
    rw [E]; exact point_in_release.1
  exact ⟨markov_of_rooted r7 s ht hf bans (by decide +kernel)
    (receipts_of_totalReplay _ _ r7_guard_kernel) point bound eq,
    r7_perron_of_rooted s ht hf bans r7_guard_kernel point eq bound⟩

#print axioms point_in_release
#print axioms point_verified
end Berstein.R7Point
