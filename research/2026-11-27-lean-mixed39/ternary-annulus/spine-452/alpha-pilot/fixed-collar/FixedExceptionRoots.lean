import FixedExceptionAddressed

namespace Berstein.FixedExceptionSuffix
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.DirectChart Berstein.GuardCases Berstein.GuardTree
open Berstein.SemanticAtlas Berstein.RootBridge Berstein.TernaryAnnulus.WideRoot

/-- A physical fixed-exception root gives the intended infinite sums
whenever its own entry and the shared closure table accept. It does not
yet assert that the marked center dominates all other positions. -/
theorem root_realize {I : Input} {D : Atlas} {p : Profile} {alive : ByteArray}
    (G : Good I D p) (ne : ∀ b ∈ p.bans, b ≠ [])
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I alive g (cells g) = true)
    (B : WideGraft) (h : checkWideRoot I D alive (numericalProfile p) B.root B.types = true)
    {fL cL fR cR : List Nat}
    (sL : B.root.chart.arms.left.map Subtype.val = fL ++ cL)
    (sR : B.root.chart.arms.right.map Subtype.val = fR ++ cR)
    (l : LegalCut p fL cL [] (desc D (leftIndex I B.root)).suffix)
    (r : LegalCut p fR cR [] (desc D (rightIndex I B.root)).suffix)
    {x : ℝ} (hx : B.root.physical.mem x) :
    ∃ u v : ℕ → PartialQuotient,
      pref u B.root.chart.arms.left.length = B.root.chart.arms.left ∧
      pref v B.root.chart.arms.right.length = B.root.chart.arms.right ∧
      (∀ k, (u k).val ≤ 3) ∧ (∀ k, (v k).val ≤ 3) ∧
      (∀ k, Avoids p (((pref u k).map Subtype.val).drop fL.length)) ∧
      (∀ k, Avoids p (((pref v k).map Subtype.val).drop fR.length)) ∧
      (3 : ℝ) + value 0 u + value 0 v = x := by
  obtain ⟨s,wl,wr,il,ir,hm⟩ := addressed_entry (numerical_atlas G) B.root B.types h hx
  have sl : s.left.map Subtype.val = fL ++ (cL ++ []) := by rw [List.append_nil,wl,sL]
  have sr : s.right.map Subtype.val = fR ++ (cR ++ []) := by rw [List.append_nil,wr,sR]
  have al : LegalCut p fL cL [] (desc D s.li).suffix := il ▸ l
  have ar : LegalCut p fR cR [] (desc D s.ri).suffix := ir ▸ r
  have ord (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
    (of_decide_eq_true (G.bands j hj)).2.1
  let c : CutRow G alive fL cL fR cR := ⟨s,[],[],sl,sr,al,ar⟩
  simpa only [c,wl,wr] using realize_cut G ne prep cells checks ord c hm

#print axioms root_realize
end Berstein.FixedExceptionSuffix
