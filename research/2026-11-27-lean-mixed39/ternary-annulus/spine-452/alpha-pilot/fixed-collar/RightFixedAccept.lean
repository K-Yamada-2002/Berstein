import FixedExceptionRoots
import RightGraftCollars

namespace Berstein.RightFixedAccept
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.DirectChart Berstein.GuardCases Berstein.GuardTree Berstein.SemanticAtlas
open Berstein.RootBridge Berstein.TernaryAnnulus.WideRoot Berstein.FixedExceptionSuffix
open Berstein.RightGraftCollars

def armOK (word : List Nat) (i : Nat) (c : RootCollar) (D : Atlas) : Bool :=
  word == c.frozen ++ c.collar && i == c.side &&
    (desc D i).suffix == c.context && check c

theorem armOK_sound (word : List Nat) (i : Nat) (c : RootCollar) (D : Atlas)
    (h : armOK word i c D = true) :
    word = c.frozen ++ c.collar ∧
      LegalCut profile c.frozen c.collar [] (desc D i).suffix := by
  simp only [armOK,Bool.and_eq_true,beq_iff_eq] at h
  obtain ⟨⟨⟨a,_⟩,b⟩,cok⟩ := h
  exact ⟨a,b.symm ▸ of_check c cok⟩

structure CertRoot where
  graft : WideGraft
  L : RootCollar
  R : RootCollar

def checkRoot (I : Input) (D : Atlas) (A : ByteArray) (z : CertRoot) : Bool :=
  checkWideRoot I D A (numericalProfile profile) z.graft.root z.graft.types &&
    armOK (z.graft.root.chart.arms.left.map Subtype.val) (leftIndex I z.graft.root) z.L D &&
    armOK (z.graft.root.chart.arms.right.map Subtype.val) (rightIndex I z.graft.root) z.R D

def checkSpan (I : Input) (D : Atlas) (A : ByteArray) (B : QBounds) (z : List CertRoot) : Bool :=
  Berstein.FiniteCover.check
    (fun a : CertRoot => ⟨a.graft.root.physical.lo,a.graft.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r)) (checkRoot I D A) B.lo B.hi z

/-- Every accepted point has a concrete marked ternary realization
with no fresh forbidden word beyond either cut. Its Markov and
Lagrange status still requires a separate noncentral guard and splice. -/
theorem spans_realize (I : Input) (D : Atlas) (A : ByteArray) (B : QBounds) (z : List CertRoot)
    (G : Good I D profile)
    (ne : ∀ b ∈ profile.bans, b ≠ [])
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (h : checkSpan I D A B z = true) {x : ℝ} (hx : B.mem x) :
    ∃ a ∈ z, ∃ u v : ℕ → PartialQuotient,
      pref u a.graft.root.chart.arms.left.length = a.graft.root.chart.arms.left ∧
      pref v a.graft.root.chart.arms.right.length = a.graft.root.chart.arms.right ∧
      (∀ k, (u k).val ≤ 3) ∧ (∀ k, (v k).val ≤ 3) ∧
      (∀ k, Avoids profile (((pref u k).map Subtype.val).drop a.L.frozen.length)) ∧
      (∀ k, Avoids profile (((pref v k).map Subtype.val).drop a.R.frozen.length)) ∧
      (3 : ℝ) + value 0 u + value 0 v = x := by
  obtain ⟨a,ma,ca,ha⟩ := Berstein.FiniteCover.check_sound
    (fun v : CertRoot => ⟨v.graft.root.physical.lo,v.graft.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r)) (checkRoot I D A)
    (fun q => (q : ℝ)) (fun _ _ e => Rat.cast_le.mpr (of_decide_eq_true e)) B.lo B.hi z h x hx
  obtain ⟨⟨hs,ls⟩,rs⟩ := by simpa only [checkRoot,Bool.and_eq_true] using ca
  have ⟨lEq,l⟩ := armOK_sound _ _ _ _ ls
  have ⟨rEq,r⟩ := armOK_sound _ _ _ _ rs
  exact ⟨a,ma,root_realize G ne prep cells checks a.graft hs lEq rEq l r ha⟩

#print axioms spans_realize
end Berstein.RightFixedAccept
