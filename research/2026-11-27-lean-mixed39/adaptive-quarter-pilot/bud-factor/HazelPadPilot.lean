import GuardPad20

/-! Hazel has some two-digit padding requirements when using a separator
of twos. A palindrome of thirteen threes instead permits one digit per
side for every legal suffix state. This is a finite checked seam lemma;
it does not prove full Hazel closure or the one-sided splice itself. -/
namespace Berstein.HazelPad
open Berstein.GuardCases Berstein.Pad20

def profile : Profile := ⟨[],[],[[1,1,1,2,1,3,1,1,2],[1,1,1,3,1,2],[1,3,1,3],
  [2,1,1,3,1,2,1,1,1],[2,1,1,3,1,2,1,2],[2,1,1,3,1,2,1,3],
  [2,1,2,1,3,1,1,2],[2,1,3,1,1,1],[2,1,3,1,2],[3,1,2,1,3,1,1,2],[3,1,3,1]],
  4311899782451/10^12⟩

def sep3 : List Nat := List.replicate 13 3
def context (w : List Nat) : List Nat :=
  ((suffixStates profile).filter (fun a => a.isSuffixOf w)).foldl
    (fun a b => if a.length < b.length then b else a) []
def padContext (c : List Nat) : Nat :=
  ([1,2,3].find? (fun d => !(hasBan profile (c ++ d::sep3)))).getD 1
def pad (w : List Nat) : Nat := padContext (context w)

theorem checked_states : (suffixStates profile).length = 37 := by decide +kernel

theorem checked_pads : (suffixStates profile).all
    (fun c => !(hasBan profile (c ++ padContext c::sep3))) = true := by decide +kernel

theorem checked_pad_range (c : List Nat) : 1 ≤ padContext c ∧ padContext c ≤ 3 := by
  unfold padContext
  generalize h : List.find? (fun d => !hasBan profile (c ++ d :: sep3)) [1,2,3] = t
  cases t with
  | none => decide
  | some d =>
    have hd := List.mem_of_find?_eq_some h
    simp at hd
    rcases hd with rfl|rfl|rfl <;> decide

theorem fold_max (xs : List (List Nat)) (x : List Nat) :
    let y := xs.foldl (fun a b => if a.length < b.length then b else a) x
    (y = x ∨ y ∈ xs) ∧ x.length ≤ y.length ∧ ∀ z ∈ xs, z.length≤y.length := by
  induction xs generalizing x with
  | nil => simp
  | cons a xs ih =>
    simp only [List.foldl_cons]
    by_cases h : x.length<a.length
    · rw [if_pos h]
      obtain ⟨hy,hxa,hrest⟩ := ih a
      exact ⟨Or.inr (List.mem_cons.mpr hy),
        h.le.trans hxa,fun z hz => by
          rcases List.mem_cons.mp hz with rfl|hz
          · exact hxa
          · exact hrest z hz⟩
    · rw [if_neg h]
      obtain ⟨hy,hxa,hrest⟩ := ih x
      exact ⟨by rcases hy with hy|hy; exact Or.inl hy; exact Or.inr (List.mem_cons_of_mem _ hy),
        hxa,fun z hz => by
          rcases List.mem_cons.mp hz with rfl|hz
          · exact (le_of_not_gt h).trans hxa
          · exact hrest z hz⟩

theorem context_longest (w : List Nat) :
    context w ∈ suffixStates profile ∧ context w <:+ w ∧
    ∀ a ∈ suffixStates profile, a <:+ w → a <:+ context w := by
  let cs := (suffixStates profile).filter (fun a => a.isSuffixOf w)
  have empty : [] ∈ suffixStates profile := by decide +kernel
  have h0 : [] ∈ cs := by simp [cs,empty]
  obtain ⟨hm,_,hmax⟩ := fold_max cs []
  have hmem : context w ∈ cs := by
    change _ ∈ cs
    rcases hm with hm|hm
    · change context w = [] at hm
      rw [hm]; exact h0
    · exact hm
  have hcs := List.mem_filter.mp hmem
  have hs := List.isSuffixOf_iff_suffix.mp hcs.2
  refine ⟨hcs.1,hs,?_⟩
  intro a ha haw
  exact List.suffix_of_suffix_length_le haw hs (hmax a (List.mem_filter.mpr ⟨ha,List.isSuffixOf_iff_suffix.mpr haw⟩))

theorem ne : ∀ z ∈ profile.bans, z ≠ [] := by simp [profile]
theorem rev : ∀ z ∈ profile.bans, z.reverse ∈ profile.bans := by
  intro z hz
  simp [profile] at hz
  rcases hz with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide +kernel

theorem one_side (w : List Nat) (hw : Avoids profile w) :
    Avoids profile (w ++ (pad w :: sep3)) := by
  let c := context w
  obtain ⟨hc,_,hmax⟩ := context_longest w
  have hc' : Avoids profile (c ++ padContext c::sep3) := by
    apply (noBan_iff _ _).1
    have h := List.all_eq_true.mp checked_pads c hc
    simpa using h
  have hw' := (avoids_iff_infix profile w ne).1 hw
  have hC := (avoids_iff_infix profile _ ne).1 hc'
  apply (avoids_iff_infix profile _ ne).2
  intro z hz hf
  rcases List.infix_append_iff_ne_nil.mp hf with hf|hf|⟨a,b,_,hb,he,ha,hr⟩
  · exact hw' z hz hf
  · exact hC z hz (List.infix_append_of_infix_right hf)
  · have hmem := suffixState_of_split profile w a b (he ▸ hz) hb ha hw' ne
    exact hC z hz (List.infix_append_iff.mpr (Or.inr (Or.inr ⟨a,b,he,hmax a hmem ha,hr⟩)))

def seam3 (u v : List Nat) : List Nat :=
  ((u ++ [pad u]) ++ sep3) ++ ([pad v] ++ v.reverse)

theorem seam (u v : List Nat) (hu : Avoids profile u) (hv : Avoids profile v) : Avoids profile (seam3 u v) := by
  have hr := avoids_reverse profile _ rev ne (one_side v hv)
  have hsep : sep3.reverse = sep3 := by decide +kernel
  apply avoids_join profile _ _ _ ne
  · simp [profile,sep3]
  · simpa [List.append_assoc] using one_side u hu
  · simpa [List.reverse_append,hsep,List.append_assoc] using hr

#print axioms checked_pads
#print axioms checked_pad_range
#print axioms context_longest
#print axioms seam
end Berstein.HazelPad
