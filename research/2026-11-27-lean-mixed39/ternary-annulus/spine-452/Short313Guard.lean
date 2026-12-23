import DirectionalGuard
import GuardedFamilyReceipt
import SuffixTransport

namespace Berstein.Short313Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree Berstein.Pad20 Berstein.SuffixTransport Berstein.GuardedFamily
open HallRay.ContinuedFraction
set_option maxHeartbeats 0
set_option maxRecDepth 5500

def cap : ℚ := 4472137/1000000
def profile (left right : List Nat) : Profile := ⟨left,right,[[3,1,3]],cap⟩

def checkAllPads (profile : Profile) : Bool :=
  (suffixStates profile).all (fun s =>
    !hasBan profile (s ++ (2 :: sep64)) &&
    (!(s.isEmpty || [1].isSuffixOf s) || !hasBan profile (s ++ (1 :: sep64))))

theorem check_all_pads (a b : List Nat) : checkAllPads (profile a b) = true := by
  change checkAllPads (profile [] []) = true
  decide +kernel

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

theorem outward_one_side (a b w : List Nat) (hw : Avoids (profile a b) w) :
    Avoids (profile a b) (w ++ (outwardPad w :: sep64)) := by
  let ss := (suffixStates (profile a b)).filter (fun a => a.isSuffixOf w)
  have nil_legal : ([] : List Nat) ∈ suffixStates (profile a b) := by
    change ([] : List Nat) ∈ suffixStates (profile [] [])
    decide +kernel
  have h₀ : [] ∈ ss := by simp [ss,nil_legal]
  obtain ⟨c,hc,hm⟩ := longest ss (by intro he; simp [he] at h₀)
  have hs := List.mem_filter.mp hc
  have hcw := List.isSuffixOf_iff_suffix.mp hs.2
  have complete (a : List Nat) (ha : a ∈ suffixStates (profile a b)) (haw : a <:+ w) :
      a <:+ c :=
    List.suffix_of_suffix_length_le haw hcw
      (hm a (List.mem_filter.mpr ⟨ha,List.isSuffixOf_iff_suffix.mpr haw⟩))
  have rule := Bool.and_eq_true_iff.mp (List.all_eq_true.mp (check_all_pads a b) c hs.1)
  have legal : Avoids (profile a b) (c ++ (outwardPad w :: sep64)) := by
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
      have H : (!(c.isEmpty || [1].isSuffixOf c) || !hasBan (profile a b) (c ++ (1 :: sep64))) = true := rule.2
      rw [test] at H
      simpa using H
    · rw [h]
      exact (noBan_iff _ _).1 (by simpa using rule.1)
  apply legal_extend (profile a b) c w _ ⟨hcw,complete⟩ hw legal
  simp [profile]


def centers : List ℤ := [-10,-9,-8,-7,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,7,8,9,10]

theorem centers_complete (k : ℤ) (lo : -10 ≤ k) (hi : k ≤ 10) (nz : k ≠ 0) : k ∈ centers := by
  interval_cases k <;> (try contradiction) <;> decide +kernel

def nearCheck (a b : List Nat) (ts : List String) : Bool :=
  centers.all (fun k => checked (profile a b) 10 (some k)
    (ts[centers.idxOf k]?.getD ""))

theorem near_ok {a b : List Nat} {ts : List String} (ok : nearCheck a b ts = true)
    (k : ℤ) (lo : -10 ≤ k) (hi : k ≤ 10) (nz : k ≠ 0) :
    ∃ enc, checked (profile a b) 10 (some k) enc = true :=
  ⟨_,List.all_eq_true.mp ok k (centers_complete k lo hi nz)⟩

theorem readyOf {a b : List Nat} (la : a.length ≤ 20) (lb : b.length ≤ 20)
    {trees : List String} (hn : nearCheck a b trees = true)
    {far : String} (hF : checked (profile a b) 10 none far = true)
    (hR : checked (reversed (profile a b)) 10 none far = true) : Ready (profile a b) := by
  refine ⟨?_,?_,?_,la,lb,by norm_num [profile,cap],outward_one_side a b,?_⟩
  · simp [profile]
  · intro c h; simp [profile] at h; subst c; decide
  · intro c h; simp [profile] at h; subst c; decide
  · intro s hs fixed legal k hk
    exact DirectionalGuard.noncentral (profile a b) 10 (by norm_num [profile,cap])
      far far hF hR (near_ok hn) s hs fixed legal k hk

#print axioms readyOf
end Berstein.Short313Guard
