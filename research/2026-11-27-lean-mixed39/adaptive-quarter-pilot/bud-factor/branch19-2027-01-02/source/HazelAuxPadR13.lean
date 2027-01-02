import HazelPadPilot

/-! R13 literal language seam lemma. A two-digit pad followed by
thirteen 2s is sufficient for every legal proper-prefix context.
This is independent of the 2.6M-row closure table. -/
namespace Berstein.HazelAuxPadR13
open Berstein.GuardCases Berstein.Pad20 Berstein.GuardTree
set_option maxRecDepth 50000
set_option maxHeartbeats 0

def profile : Profile := ⟨[],[],
  [[1,3,1,3],[3,1,3,1],[2,1,3,1,2],[1,1,1,3,1,2],[2,1,3,1,1,1],
   [2,1,1,3,1,2,1,2],[2,1,1,3,1,2,1,3],[2,1,2,1,3,1,1,2],[3,1,2,1,3,1,1,2],
   [1,1,1,2,1,3,1,1,2],[2,1,1,3,1,2,1,1,1],
   [3,2,1,1,2,1,3,1,1,2,3],[3,2,1,1,3,1,2,1,1,2,3]],4311667731/10^9⟩

def sep2 : List Nat := List.replicate 13 2
def padChoices : List (List Nat) := ([1,2,3] : List Nat).flatMap fun a =>
  ([1,2,3] : List Nat).map fun b => [a,b]
def padContext (c : List Nat) : List Nat :=
  (padChoices.find? fun w => !(hasBan profile (c++w++sep2))).getD []

def context (w : List Nat) : List Nat :=
  ((suffixStates profile).filter (fun a => a.isSuffixOf w)).foldl
    (fun a b => if a.length<b.length then b else a) []
def pad (w : List Nat) := padContext (context w)

theorem checked_states : (suffixStates profile).length=52 := by decide +kernel
theorem checked_pads : (suffixStates profile).all
    (fun c => decide ((padContext c).length=2) && !(hasBan profile (c++padContext c++sep2)))=true := by
  decide +kernel

theorem reversal_checked : profile.bans.all (fun b => b.reverse∈profile.bans)=true := by decide +kernel

theorem context_longest (w : List Nat) :
    context w∈suffixStates profile ∧ context w<:+w ∧
    ∀ a∈suffixStates profile, a<:+w → a<:+context w := by
  let cs := (suffixStates profile).filter (fun a => a.isSuffixOf w)
  have empty : []∈suffixStates profile := by decide +kernel
  have h0 : []∈cs := by simp [cs,empty]
  obtain ⟨hm,_,hmax⟩ := Berstein.HazelPad.fold_max cs []
  have hmem : context w∈cs := by
    change _∈cs
    rcases hm with hm|hm
    · change context w=[] at hm
      rw [hm]; exact h0
    · exact hm
  have hcs := List.mem_filter.mp hmem
  have hs := List.isSuffixOf_iff_suffix.mp hcs.2
  refine ⟨hcs.1,hs,?_⟩
  intro a ha haw
  exact List.suffix_of_suffix_length_le haw hs (hmax a (List.mem_filter.mpr ⟨ha,List.isSuffixOf_iff_suffix.mpr haw⟩))

theorem nonempty_bans : ∀ b∈profile.bans, b≠[] := by
  intro b hb
  simp [profile] at hb
  rcases hb with h|h|h|h|h|h|h|h|h|h|h|h|h <;> simp [h]

theorem append_to_hub (w : List Nat) (hw : Avoids profile w) :
    (pad w).length=2 ∧ Avoids profile (w++pad w++sep2) := by
  let c := context w
  obtain ⟨hc,_,hmax⟩ := context_longest w
  have hh := List.all_eq_true.mp checked_pads c hc
  simp only [Bool.and_eq_true,decide_eq_true_eq,Bool.not_eq_true'] at hh
  have hC : Avoids profile (c++padContext c++sep2) := (noBan_iff _ _).1 hh.2
  refine ⟨hh.1,?_⟩
  have hw' := (avoids_iff_infix profile w nonempty_bans).1 hw
  have hC' := (avoids_iff_infix profile _ nonempty_bans).1 hC
  rw [List.append_assoc] at hC' ⊢
  apply (avoids_iff_infix profile _ nonempty_bans).2
  intro z hz hf
  rcases List.infix_append_iff_ne_nil.mp hf with hf|hf|⟨a,b,_,hb,he,ha,hr⟩
  · exact hw' z hz hf
  · exact hC' z hz (List.infix_append_of_infix_right hf)
  · have hmem := suffixState_of_split profile w a b (he ▸ hz) hb ha hw' nonempty_bans
    exact hC' z hz (List.infix_append_iff.mpr (Or.inr (Or.inr ⟨a,b,he,hmax a hmem ha,hr⟩)))

#print axioms checked_pads
#print axioms append_to_hub
end Berstein.HazelAuxPadR13
