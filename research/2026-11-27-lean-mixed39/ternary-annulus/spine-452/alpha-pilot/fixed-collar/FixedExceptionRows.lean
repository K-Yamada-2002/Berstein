import FixedExceptionTraced

namespace Berstein.FixedExceptionSuffix
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.GuardCases
open Berstein.SemanticAtlas Berstein.TernaryGraphLift Berstein.PrefixPath
variable {I : Input} {D : Atlas} {p : Profile} {alive : ByteArray}

structure CutRow (G : Good I D p) (alive : ByteArray)
    (freezeL collarL freezeR collarR : List Nat) where
  row : RealRow I (numerical_atlas G).model alive
  addedL : List Nat
  addedR : List Nat
  splitL : row.left.map Subtype.val = freezeL ++ (collarL ++ addedL)
  splitR : row.right.map Subtype.val = freezeR ++ (collarR ++ addedR)
  legalL : LegalCut p freezeL collarL addedL (desc D row.li).suffix
  legalR : LegalCut p freezeR collarR addedR (desc D row.ri).suffix

theorem next_cut (G : Good I D p) (ne : ∀ b ∈ p.bans, b ≠ [])
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I alive g (cells g) = true)
    {fL cL fR cR : List Nat} (s : CutRow G alive fL cL fR cR)
    {x : ℝ} (hx : x ∈ s.row.target) :
    ∃ t : CutRow G alive fL cL fR cR,
      Extends s.row.arms t.row.arms ∧ totalLength s.row.arms < totalLength t.row.arms ∧
      x ∈ t.row.target := by
  have noNumericalBans : ∀ b ∈ (numericalProfile p).bans, b ≠ [] := by
    intro b h
    simp [numericalProfile] at h
  obtain ⟨r,extend,grow,mem,⟨a,b,ha,hb,la,lb,da,db,wa,wb⟩⟩ :=
    grouped_with_moves ((numerical_atlas G).transports noNumericalBans)
      prep cells s.row (checks _ s.row.gbound) hx
  have splitL : r.left.map Subtype.val = fL ++ (cL ++ (s.addedL ++ (ext D a).map Subtype.val)) := by
    rw [wa,List.map_append,s.splitL]
    simp [List.append_assoc,Good.model]
  have splitR : r.right.map Subtype.val = fR ++ (cR ++ (s.addedR ++ (ext D b).map Subtype.val)) := by
    rw [wb,List.map_append,s.splitR]
    simp [List.append_assoc,Good.model]
  have al := atlas_step_cut G ne s.row.li a s.row.lbound ha la s.legalL
  have ar := atlas_step_cut G ne s.row.ri b s.row.rbound hb lb s.legalR
  rw [← da] at al
  rw [← db] at ar
  exact ⟨⟨r,_,_,splitL,splitR,al,ar⟩,extend,grow,mem⟩

#print axioms next_cut
end Berstein.FixedExceptionSuffix
