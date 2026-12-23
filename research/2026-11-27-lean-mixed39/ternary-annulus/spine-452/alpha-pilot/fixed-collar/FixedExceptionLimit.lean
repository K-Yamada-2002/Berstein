import FixedExceptionRows
import PathWithPrefixes

namespace Berstein.FixedExceptionSuffix
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.GuardCases Berstein.GuardTree
open Berstein.SemanticAtlas Berstein.TernaryGraphLift Berstein.PrefixPath
variable {I : Input} {D : Atlas} {p : Profile} {alive : ByteArray}

theorem drop_prefix {α : Type} {a b : List α} (pre : a <+: b) (n : Nat) :
    a.drop n <+: b.drop n := by
  obtain ⟨z,rfl⟩ := pre
  rw [List.drop_append]
  exact List.prefix_append _ _

/-- The entire descendant path uses the fixed cuts. At the limit both
tails after their cuts are legal; the intervals therefore correspond to
physical infinite tails even when the fixed cores contain exceptions.
No all-position bound for the concrete right grafts is assumed here. -/
theorem realize_cut (G : Good I D p) (ne : ∀ b ∈ p.bans, b ≠ [])
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I alive g (cells g) = true)
    (order : ∀ j < I.types, (band I j).lo ≤ (band I j).hi)
    {fL cL fR cR : List Nat} (s : CutRow G alive fL cL fR cR)
    {x : ℝ} (hx : x ∈ s.row.target) :
    ∃ u v : ℕ → PartialQuotient,
      pref u s.row.left.length = s.row.left ∧ pref v s.row.right.length = s.row.right ∧
      (∀ k, (u k).val ≤ 3) ∧ (∀ k, (v k).val ≤ 3) ∧
      (∀ k, Avoids p (((pref u k).map Subtype.val).drop fL.length)) ∧
      (∀ k, Avoids p (((pref v k).map Subtype.val).drop fR.length)) ∧
      (3 : ℝ) + value 0 u + value 0 v = x := by
  classical
  let S := {r : CutRow G alive fL cL fR cR // x ∈ r.row.target}
  have advance (r : S) := next_cut G ne prep cells checks r.val r.property
  let next (r : S) : S := ⟨Classical.choose (advance r), (Classical.choose_spec (advance r)).2.2⟩
  let path : ℕ → S := Nat.rec ⟨s,hx⟩ (fun _ r => next r)
  let w (n : ℕ) := (path n).val.row.arms
  have hphysical (n : ℕ) : Physical (numericalProfile p) x (w n) :=
    (path n).val.row.physical (path n).property order
  have hn (n : ℕ) : Extends (w n) (w (n+1)) :=
    (Classical.choose_spec (advance (path n))).1
  have hg (n : ℕ) : totalLength (w n) < totalLength (w (n+1)) :=
    (Classical.choose_spec (advance (path n))).2.1
  obtain ⟨u,v,ul,vr,u3,v3,_,_,hval⟩ :=
    realize_path_with_prefixes (numericalProfile p) x w hphysical hn hg
  have length := arbitrarily_long (numericalProfile p) x w hphysical hg
  refine ⟨u,v,ul 0,vr 0,u3,v3,?_,?_,hval⟩
  · intro k
    obtain ⟨n,hn',_⟩ := length k
    apply avoids_prefix p (drop_prefix ((pref_nested u hn').map _) _)
    rw [ul]
    change Avoids p (((path n).val.row.left.map Subtype.val).drop _)
    rw [(path n).val.splitL]
    simpa [List.drop_append] using (path n).val.legalL.legal
  · intro k
    obtain ⟨n,_,hn'⟩ := length k
    apply avoids_prefix p (drop_prefix ((pref_nested v hn').map _) _)
    rw [vr]
    change Avoids p (((path n).val.row.right.map Subtype.val).drop _)
    rw [(path n).val.splitR]
    simpa [List.drop_append] using (path n).val.legalR.legal

#print axioms realize_cut
end Berstein.FixedExceptionSuffix
