import TernaryAnnulusWide
import DirectionalGuard
import GuardedFamilyReceipt
import SuffixTransport

namespace Berstein.FixedFloorGuard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree Berstein.Pad20 Berstein.SuffixTransport Berstein.GuardedFamily
open HallRay.ContinuedFraction
set_option maxHeartbeats 0
set_option maxRecDepth 5500

def cap (choose : Bool) : ℚ := if choose then 447197/100000 else 2234197653/500000000
def profile (choose : Bool) (left right : List Nat) : Profile :=
  ⟨left,right,[[3,1,3],if choose then [1,2,1,3,1,2,1,3,1,2,1] else [3,1,2,1,3,1,2,1,3]],cap choose⟩

def checkAllPads (profile : Profile) : Bool :=
  (suffixStates profile).all (fun s =>
    !hasBan profile (s ++ (2 :: sep64)) &&
    (!(s.isEmpty || [1].isSuffixOf s) || !hasBan profile (s ++ (1 :: sep64))))

theorem check_all_pads (choose : Bool) (a b : List Nat) :
    checkAllPads (profile choose a b) = true := by
  change checkAllPads (profile choose [] []) = true
  cases choose <;> decide +kernel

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

theorem outward_one_side (choose : Bool) (a b w : List Nat) (hw : Avoids (profile choose a b) w) :
    Avoids (profile choose a b) (w ++ (outwardPad w :: sep64)) := by
  let ss := (suffixStates (profile choose a b)).filter (fun a => a.isSuffixOf w)
  have nil_legal : ([] : List Nat) ∈ suffixStates (profile choose a b) := by
    change ([] : List Nat) ∈ suffixStates (profile choose [] [])
    cases choose <;> decide +kernel
  have h₀ : [] ∈ ss := by simp [ss,nil_legal]
  obtain ⟨c,hc,hm⟩ := longest ss (by intro he; simp [he] at h₀)
  have hs := List.mem_filter.mp hc
  have hcw := List.isSuffixOf_iff_suffix.mp hs.2
  have complete (a : List Nat) (ha : a ∈ suffixStates (profile choose a b)) (haw : a <:+ w) :
      a <:+ c :=
    List.suffix_of_suffix_length_le haw hcw
      (hm a (List.mem_filter.mpr ⟨ha,List.isSuffixOf_iff_suffix.mpr haw⟩))
  have rule := Bool.and_eq_true_iff.mp (List.all_eq_true.mp (check_all_pads choose a b) c hs.1)
  have legal : Avoids (profile choose a b) (c ++ (outwardPad w :: sep64)) := by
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
      have H : (!(c.isEmpty || [1].isSuffixOf c) || !hasBan (profile choose a b) (c ++ (1 :: sep64))) = true := rule.2
      rw [test] at H
      simpa using H
    · rw [h]
      exact (noBan_iff _ _).1 (by simpa using rule.1)
  apply legal_extend (profile choose a b) c w _ ⟨hcw,complete⟩ hw legal
  cases choose <;> simp [profile]


def centers : List ℤ := [-16,-15,-14,-13,-12,-11,-10,-9,-8,-7,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]

theorem centers_complete (k : ℤ) (lo : -16 ≤ k) (hi : k ≤ 16) (nz : k ≠ 0) :
    k ∈ centers := by
  interval_cases k <;> (try contradiction) <;> decide +kernel

structure GuardCase where
  left : List Nat
  right : List Nat
  near : List String

structure Item where
  graft : Berstein.TernaryAnnulus.WideRoot.WideGraft
  caseIndex : Nat

def nearCheck (choose : Bool) (c : GuardCase) : Bool :=
  centers.all (fun k => checked (profile choose c.left c.right) 16 (some k)
    (c.near[centers.idxOf k]?.getD ""))

def guardCaseOK (choose : Bool) (far : String) (c : GuardCase) : Bool :=
  decide (c.left.length ≤ 20 ∧ c.right.length ≤ 20) &&
  nearCheck choose c &&
  checked (profile choose c.left c.right) 16 none far &&
  checked (reversed (profile choose c.left c.right)) 16 none far

theorem near_ok (choose : Bool) (c : GuardCase) (ok : nearCheck choose c = true)
    (k : ℤ) (lo : -16 ≤ k) (hi : k ≤ 16) (nz : k ≠ 0) :
    ∃ enc, checked (profile choose c.left c.right) 16 (some k) enc = true :=
  ⟨_,List.all_eq_true.mp ok k (centers_complete k lo hi nz)⟩

theorem readyOf (choose : Bool) (far : String) (c : GuardCase)
    (accept : guardCaseOK choose far c = true) :
    Ready (profile choose c.left c.right) := by
  simp only [guardCaseOK,Bool.and_eq_true,decide_eq_true_eq] at accept
  obtain ⟨⟨⟨⟨la,lb⟩,hn⟩,hF⟩,hR⟩ := accept
  refine ⟨?_,?_,?_,la,lb,by cases choose <;> norm_num [profile,cap],
    outward_one_side choose c.left c.right,?_⟩
  · intro b hb; cases choose <;> simp [profile] at hb <;> rcases hb with rfl | rfl <;> decide
  · intro b hb; cases choose <;> simp [profile] at hb <;> rcases hb with rfl | rfl <;> decide
  · intro b hb; cases choose <;> simp [profile] at hb <;> rcases hb with rfl | rfl <;> decide
  · intro s hs fixed legal k hk
    exact DirectionalGuard.noncentral (profile choose c.left c.right) 16
      (by cases choose <;> norm_num [profile,cap]) far far hF hR
      (near_ok choose c hn) s hs fixed legal k hk

#print axioms readyOf
end Berstein.FixedFloorGuard
