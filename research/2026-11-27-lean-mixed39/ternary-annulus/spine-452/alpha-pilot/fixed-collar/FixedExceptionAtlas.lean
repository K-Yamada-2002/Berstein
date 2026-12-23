import FixedExceptionSuffix
import AtlasTransport

namespace Berstein.FixedExceptionSuffix
open Berstein.GuardCases Berstein.SuffixTransport Berstein.Pad20
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift

/-- The same coordinates and transitions, with exclusions checked by
a separate invariant rather than by the numerical row model. -/
def numericalProfile (p : Profile) : Profile := {p with bans := []}

theorem numerical_step {p : Profile} {c e d : List Nat}
    (h : checkStep p c e d = true) : checkStep (numericalProfile p) c e d = true := by
  have a := (Bool.and_eq_true_iff.mp h).2
  have suf := (Bool.and_eq_true_iff.mp a).1
  unfold checkStep checkSummary
  simp only [suffixStates,numericalProfile,List.flatMap_nil,List.eraseDups_nil,
    List.filter_nil,List.all_nil,Bool.and_true]
  simp [hasBan,suf]

theorem numerical_atlas {I : Input} {D : Atlas} {p : Profile}
    (G : Good I D p) : Good I D (numericalProfile p) := by
  refine ⟨G.dims,G.labels,G.cuts,G.bands,G.extensions,G.pairs,G.sides,?_⟩
  intro i hi e he
  have h := G.steps i hi e he
  by_cases hneg : (move I i e).state < 0
  · simp [checkTransition,hneg]
  · simp only [checkTransition,hneg,if_false,Bool.and_eq_true] at h ⊢
    obtain ⟨⟨⟨⟨⟨⟨a,b⟩,c⟩,d⟩,e⟩,f⟩,g⟩ := h
    exact ⟨⟨⟨⟨⟨⟨a,numerical_step b⟩,c⟩,d⟩,e⟩,f⟩,g⟩

/-- A checked move can be transported in the original language from
a valid cut, even when the full fixed prefix violates the language. -/
theorem atlas_step_cut {I : Input} {D : Atlas} {p : Profile}
    (G : Good I D p) (ne : ∀ b ∈ p.bans, b ≠ [])
    (i e : Nat) (hi : i < I.states) (he : e < (side I i).transitions.size)
    (ha : 0 ≤ (move I i e).state)
    {frozen collar appended : List Nat}
    (s : LegalCut p frozen collar appended (desc D i).suffix) :
    LegalCut p frozen collar (appended ++ ((ext D e).map Subtype.val))
      (desc D (move I i e).state.toNat).suffix :=
  step s (G.move_facts i hi e he ha).suffix ne

#print axioms numerical_atlas
#print axioms atlas_step_cut
end Berstein.FixedExceptionSuffix
