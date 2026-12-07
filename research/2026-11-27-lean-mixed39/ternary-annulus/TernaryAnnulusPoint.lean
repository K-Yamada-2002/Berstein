import TernaryAnnulusGuard
import TernaryAnnulusLimit
import GuardedFamilyReceipt
import SuffixTransport

namespace Berstein.TernaryAnnulus.Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree Berstein.Pad20 Berstein.SuffixTransport
open HallRay.ContinuedFraction Berstein.PeriodicLabels Berstein.PrefixPath Berstein.GuardedFamily
open Berstein.TernaryMarkovReceipt
set_option maxHeartbeats 0
set_option maxRecDepth 10000

def checkAllPads : Bool :=
  (suffixStates profile).all (fun s =>
    !hasBan profile (s ++ (2 :: sep64)) &&
    (!(s.isEmpty || [1].isSuffixOf s) || !hasBan profile (s ++ (1 :: sep64))))

theorem check_all_pads : checkAllPads = true := by decide +kernel

theorem pad_one_ends_one (w : List Nat) (h : outwardPad w = 1) : [1] <:+ w := by
  unfold outwardPad at h
  split at h
  · rename_i H
    rcases Bool.or_eq_true_iff.mp H with q | q
    · exact (show [1] <:+ [2,1,3,1] from by decide).trans (List.isSuffixOf_iff_suffix.mp q)
    · exact (show [1] <:+ [3,1,2,1,3,1] from by decide).trans (List.isSuffixOf_iff_suffix.mp q)
  · simp at h

private theorem longest (ss : List (List Nat)) (ne : ss ≠ []) :
    ∃ c ∈ ss, ∀ a ∈ ss, a.length ≤ c.length := by
  induction ss with
  | nil => exact (ne rfl).elim
  | cons x xs ih =>
      by_cases h : xs = []
      · subst xs
        exact ⟨x,by simp,by simp⟩
      · obtain ⟨c,hc,hm⟩ := ih h
        by_cases hx : x.length ≤ c.length
        · exact ⟨c, by simp [hc], by simpa using ⟨hx,hm⟩⟩
        · refine ⟨x, by simp, ?_⟩
          intro a ha
          rcases List.mem_cons.mp ha with rfl | ha
          · exact le_rfl
          · exact (hm a ha).trans (by omega)

theorem outward_one_side (w : List Nat) (hw : Avoids profile w) :
    Avoids profile (w ++ (outwardPad w :: sep64)) := by
  let ss := (suffixStates profile).filter (fun a => a.isSuffixOf w)
  have nil_legal : ([] : List Nat) ∈ suffixStates profile := by decide +kernel
  have h₀ : [] ∈ ss := by simp [ss,nil_legal]
  obtain ⟨c,hc,hm⟩ := longest ss (by intro he; simp [he] at h₀)
  have hs := List.mem_filter.mp hc
  have hcw := List.isSuffixOf_iff_suffix.mp hs.2
  have complete (a : List Nat) (ha : a ∈ suffixStates profile) (haw : a <:+ w) :
      a <:+ c :=
    List.suffix_of_suffix_length_le haw hcw
      (hm a (List.mem_filter.mpr ⟨ha,List.isSuffixOf_iff_suffix.mpr haw⟩))
  have rule := Bool.and_eq_true_iff.mp (List.all_eq_true.mp check_all_pads c hs.1)
  have legal : Avoids profile (c ++ (outwardPad w :: sep64)) := by
    have cases_pad : outwardPad w = 1 ∨ outwardPad w = 2 := by
      unfold outwardPad
      split <;> simp
    rcases cases_pad with h | h
    · have test : (c.isEmpty || [1].isSuffixOf c) = true := by
        by_cases emp : c = []
        · simp [emp]
        · have suf : [1] <:+ c :=
            List.suffix_of_suffix_length_le (pad_one_ends_one _ h) hcw (by
              have := List.length_pos_iff.mpr emp; simp; omega)
          simp [List.isSuffixOf_iff_suffix.mpr suf]
      rw [h]
      apply (noBan_iff _ _).1
      have H : (!(c.isEmpty || [1].isSuffixOf c) || !hasBan profile (c ++ (1 :: sep64))) = true := rule.2
      rw [test] at H
      simpa using H
    · rw [h]
      exact (noBan_iff _ _).1 (by simpa using rule.1)
  apply legal_extend profile c w _ ⟨hcw,complete⟩ hw legal
  simp [profile]


theorem noEmpty : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]
theorem nonTwo : ∀ b ∈ profile.bans, b.any (fun d => d != 2) = true := by
  intro b h
  simp [profile] at h
  rcases h with rfl | rfl | rfl <;> decide +kernel
theorem short : ∀ b ∈ profile.bans, b.length ≤ sep64.length := by
  intro b h
  simp [profile] at h
  rcases h with rfl | rfl | rfl <;> decide +kernel

theorem ready : Ready profile := by
  refine ⟨noEmpty, nonTwo, short, by decide +kernel, by decide +kernel,
    by norm_num [profile], outward_one_side, ?_⟩
  intro s hs f legal k hk
  simpa [profile] using all_other_positions s hs f legal k hk

theorem last_three (side : Bool) (n : Nat) (h : 4 ≤ n) :
    digit (if side then rightLimit else leftLimit) n = three := by
  have shift (w : Word) (hw : w.length = 4) :
      digit (prepend w allThree) n = three := by
    have goal :  ¬ n < (prepend w allThree).pre.length := by
      simpa [prepend,allThree,hw] using h
    simp [digit,prepend,allThree,Nat.mod_one,show ¬n < w.length by omega]
  cases side
  · exact shift _ rfl
  · exact shift _ rfl

def limitWord (a : Label) (i : Nat) : List Nat := (List.range 5).map (fun j => (digit a (i+j)).val)
theorem early_left : (List.range 4).all (fun i => !(profile.bans.contains (limitWord leftLimit i))) = true := by decide +kernel
theorem early_right : (List.range 4).all (fun i => !(profile.bans.contains (limitWord rightLimit i))) = true := by decide +kernel

theorem limit_avoids (side : Bool) (n : Nat) :
    Avoids profile ((pref (digit (if side then rightLimit else leftLimit)) n).map Subtype.val) := by
  let a := if side then rightLimit else leftLimit
  intro i hi b hb he
  have bl : b.length = 5 := by
    simp [profile] at hb
    rcases hb with rfl | rfl | rfl <;> decide
  rw [bl] at he
  have f : 5 ≤ n-i := by
    have h := congrArg List.length he
    simp [pref,bl] at h
    omega
  have out : limitWord a i = b := by
    apply List.ext_getElem (by simp [limitWord,bl])
    intro j hj hb'
    have j5 : j < 5 := by simpa [limitWord] using hj
    have e := congrArg (fun l : List Nat => l[j]?) he
    rw [List.getElem?_take_of_lt j5,List.getElem?_drop] at e
    simp only [pref,List.getElem?_map,List.getElem?_range (show i+j<n by omega),
      Option.map_some,List.getElem?_eq_getElem hb',Option.some.injEq] at e
    simpa [limitWord,List.getElem_range,a] using e
  by_cases small : i < 4
  · have test : (!profile.bans.contains (limitWord a i)) = true := by
      cases side
      · exact List.all_eq_true.mp early_left i (List.mem_range.mpr small)
      · exact List.all_eq_true.mp early_right i (List.mem_range.mpr small)
    rw [out] at test
    simp [hb] at test
  · have H : limitWord a i = [3,3,3,3,3] := by
      unfold limitWord
      have step : ∀ j : Nat, (digit a (i+j)).val = 3 := by
        intro j
        change (digit (if side then rightLimit else leftLimit) (i+j)).val = 3
        rw [last_three side _ (by omega)]
        decide
      simp [step,List.range_succ]
    rw [H] at out
    rw [←out] at hb
    exact (by decide : [3,3,3,3,3] ∉ profile.bans) hb

theorem fixed_height_mem :
    (9812-53*Real.sqrt 13)/2133 ∈ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  let u := digit leftLimit
  let v := digit rightLimit
  let s := rooted u v
  have su : ∀ n, (u n).val ≤ 3 := digit_ternary _ (by simp [leftLimit,prepend,allThree]; decide) (by simp [leftLimit,prepend,allThree]; decide)
  have sv : ∀ n, (v n).val ≤ 3 := digit_ternary _ (by simp [rightLimit,prepend,allThree]; decide) (by simp [rightLimit,prepend,allThree]; decide)
  have fixed := root_fixed profile u v (by decide +kernel) (by decide +kernel)
  have hu := limit_avoids false
  have hv := limit_avoids true
  have window := rooted_windows profile u v noEmpty hu hv
  apply rooted_both ready s (root_ternary u v su sv) fixed window
  · rw [root_left]
    exact hu
  · rw [root_right]
    exact hv
  · rw [show (profile.cap : ℝ) = 451/100 by norm_num [profile]]
    change (451/100 : ℝ) ≤ (9812-53*Real.sqrt 13)/2133
    have h : Real.sqrt 13 ≤ (3606/1000 : ℝ) := by
      by_contra! e
      have P := mul_pos (sub_pos.mpr e) (show 0 < Real.sqrt 13+(3606/1000 : ℝ) by linarith [sqrt13_bounds.1])
      nlinarith only [P,sqrt13_sq]
    norm_num
    linarith
  · have el : leftDigits s 0 = u := by
      rw [← root_left u v]
      funext k
      unfold leftDigits outwardLeft
      congr 1
      omega
    have er : rightDigits s 0 = v := by
      rw [← root_right u v]
      funext k
      unfold rightDigits outwardRight
      congr 1
    unfold localValue
    rw [el,er,show s 0 = three from root_center u v]
    exact fixed_height_realized

#print axioms fixed_height_mem
end Berstein.TernaryAnnulus.Guard
