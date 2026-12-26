import HazelGuard35
import HazelPadPilot

/-! Direct two-digit choice for padding the 17-ban language. The
suffixes blocking pad 1 and pad 3 are mutually suffix-incompatible,
so no minimized chart or enumeration of all prefix states is needed. -/
namespace Berstein.HazelPad35
open Berstein.GuardCases Berstein.Pad20 Berstein.HazelGuard35
open HallRay.ContinuedFraction Berstein.GuardTree
set_option maxRecDepth 50000
set_option maxHeartbeats 0

def profile : Profile := ⟨[],[],bans,cap⟩
def sep3 : List Nat := List.replicate 72 3
theorem ne : ∀ z ∈ profile.bans, z ≠ [] := bans_ne

def danger (d : Nat) : List (List Nat) :=
  profile.bans.flatMap fun b =>
    ((List.range b.length).filter (fun k =>
       0 < k && (b.drop k).isPrefixOf (d::sep3))).map (fun k => b.take k)

def blocked1 : List (List Nat) :=
 [[1,3],[2,1,1,3,1,2,1,1],[2,1,1,3,1,2],[2,1,3,1,1],[3,1,3],
  [3,2,1,1,2,1,3,1,1,2,3],[3,2,1,1,3,1,2,1,1,2,3],
  [2,3,1,3,2,1,1,2,1,3,1,1,2,3],[3,3,1,3,2,1,1,2,1,3,1,1,2,3]]
def blocked3 : List (List Nat) :=
 [[1,3,1],[2,1,1,3,1,2,1],
  [3,2,1,1,2,1,3,1,1,2,3,1],[3,2,1,1,3,1,2,1,1,2,3,1],
  [2,3,1,3,2,1,1,3,1,2,1,1,2],[3,3,1,3,2,1,1,3,1,2,1,1,2]]

theorem danger1_eq : danger 1 = blocked1 := by decide +kernel
theorem danger3_eq : danger 3 = blocked3 := by decide +kernel

def exclusiveCheck : Bool :=
  blocked1.all (fun a => blocked3.all (fun b => !(a.isSuffixOf b || b.isSuffixOf a)))

theorem exclusive_checked : exclusiveCheck = true := by decide +kernel

theorem cannot_both {w a b : List Nat} (ha : a∈blocked1) (hb : b∈blocked3)
    (h1 : a <:+ w) (h3 : b <:+ w) : False := by
  have H := List.all_eq_true.mp (List.all_eq_true.mp exclusive_checked a ha) b hb
  by_cases hl : a.length ≤ b.length
  · have hh : a <:+ b := List.suffix_of_suffix_length_le h1 h3 hl
    have hx := List.isSuffixOf_iff_suffix.mpr hh
    simp [hx] at H
  · have hh : b <:+ a := List.suffix_of_suffix_length_le h3 h1 (by omega)
    have hx := List.isSuffixOf_iff_suffix.mpr hh
    simp [hx] at H

def pad (w : List Nat) : Nat :=
  if blocked1.any (fun a => a.isSuffixOf w) then 3 else 1

theorem pad_range (w : List Nat) : 1 ≤ pad w ∧ pad w ≤ 3 := by
  unfold pad
  split <;> decide

theorem pad_no_danger (w : List Nat) : ∀ a∈danger (pad w), ¬ a <:+ w := by
  intro a ha hf
  unfold pad at ha
  split at ha
  · rename_i h
    rw [danger3_eq] at ha
    obtain ⟨b,hb,hbs⟩ := List.any_eq_true.mp h
    exact cannot_both hb ha (List.isSuffixOf_iff_suffix.mp hbs) hf
  · rename_i h
    rw [danger1_eq] at ha
    have H : blocked1.any (fun b => b.isSuffixOf w) = true := List.any_eq_true.mpr ⟨a,ha,List.isSuffixOf_iff_suffix.mpr hf⟩
    exact h H

/-- Every split of a banned word which could end in the pad is included
in the finite danger list. No condition on the earlier context is used. -/
theorem danger_split {a b : List Nat} {d : Nat}
    (h : a++b ∈ profile.bans) (ha : a≠[]) (hb : b≠[])
    (hp : b <+: d::sep3) : a ∈ danger d := by
  unfold danger
  apply List.mem_flatMap.mpr
  refine ⟨a++b,h,?_⟩
  apply List.mem_map.mpr
  refine ⟨a.length,?_ ,by simp⟩
  apply List.mem_filter.mpr
  refine ⟨List.mem_range.mpr (by have := List.length_pos_iff.mpr hb; simp; omega),?_⟩
  have hpos := List.length_pos_iff.mpr ha
  simp [hpos,List.isPrefixOf_iff_prefix.mpr hp]

theorem pad1_legal : hasBan profile (1::sep3) = false := by decide +kernel
theorem pad3_legal : hasBan profile (3::sep3) = false := by decide +kernel

theorem one_side (w : List Nat) (hw : Avoids profile w) :
    Avoids profile (w ++ (pad w :: sep3)) := by
  have hpad : Avoids profile (pad w::sep3) := by
    apply (noBan_iff _ _).1
    unfold pad
    split
    · exact pad3_legal
    · exact pad1_legal
  apply (avoids_iff_infix _ _ ne).2
  intro z hz hf
  rcases List.infix_append_iff_ne_nil.mp hf with hf|hf|⟨a,b,ha,hb,he,hs,hp⟩
  · exact (avoids_iff_infix _ _ ne).1 hw z hz hf
  · exact (avoids_iff_infix _ _ ne).1 hpad z hz hf
  · exact pad_no_danger w a (danger_split (he ▸ hz) ha hb hp) hs

theorem stream_extended (u : Nat → PartialQuotient)
    (hbase : ∀ k b, b ∈ bans →
      ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b)
    (n : Nat) : Avoids profile ((pref u n).map Subtype.val) :=
  Berstein.HazelGuard35.stream_avoids_for profile u hbase n

#print axioms danger1_eq
#print axioms exclusive_checked
#print axioms one_side
#print axioms stream_extended
end Berstein.HazelPad35
