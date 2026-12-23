import RightFixedSpectra
import RightFixedGuardData
import RightFixedAccept

namespace Berstein.RightFixedJoined
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.GuardCases Berstein.GuardTree
open Berstein.ProtectedRightGuard Berstein.RightProtectedSplice
open Berstein.SemanticAtlas Berstein.TernaryGraphLift Berstein.RightFixedAccept
open Berstein.FixedExceptionSuffix Berstein.RootBridge

def link (a : CertRoot) (p : Profile) : Bool :=
  p.leftRoot == a.graft.root.chart.arms.left.map Subtype.val &&
  p.rightRoot == a.graft.root.chart.arms.right.map Subtype.val &&
  p.bans == protectedBans &&
  (a.L.frozen.length+4 == p.leftRoot.length) &&
  (a.R.frozen.length+4 == p.rightRoot.length) &&
  decide (p.cap ≤ a.graft.root.physical.lo)

def links (z : List CertRoot) : Bool :=
  z.all fun a => FixedData.archive.any fun p => link a p.1

private theorem get_link (z : List CertRoot) (h : links z = true) (a : CertRoot) (ha : a ∈ z) :
    ∃ p ∈ FixedData.archive, link a p.1 = true := by
  exact List.any_eq_true.mp (List.all_eq_true.mp h a ha)

/-- Conditional on the unchanged atlas/closure replay and the accepted
physical-entry bytes, the 93 finite grafts give actual Markov and classical
Lagrange inclusion. All noncentral tree arithmetic is kernel checked. The
scale annuli above the finite span are not covered by this theorem. -/
theorem span_both (I : Input) (D : Atlas) (A : ByteArray) (B : QBounds) (z : List CertRoot)
    (G : Good I D Berstein.RightGraftCollars.profile)
    (ne : ∀ b ∈ Berstein.RightGraftCollars.profile.bans, b ≠ [])
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (h : checkSpan I D A B z = true)
    (join : links z = true) (floor : (2 : ℝ) < (B.lo : ℝ)) :
    ∀ x ∈ Set.Icc (B.lo : ℝ) (B.hi : ℝ),
      (∃ s : BiSequence, (∀ j, (s j).val ≤ 3) ∧ BddAbove (Set.range (localValue s)) ∧
        x = markovValue s) ∧ x ∈ Berstein.Perron.classicalSpectrum := by
  intro x hx
  obtain ⟨a,ma,ca,ha⟩ := Berstein.FiniteCover.check_sound
    (fun v : CertRoot => ⟨v.graft.root.physical.lo,v.graft.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r)) (checkRoot I D A)
    (fun q => (q : ℝ)) (fun _ _ e => Rat.cast_le.mpr (of_decide_eq_true e)) B.lo B.hi z h x hx
  obtain ⟨⟨hs,ls⟩,rs⟩ := by simpa only [checkRoot,Bool.and_eq_true] using ca
  have ⟨lEq,lc⟩ := armOK_sound _ _ _ _ ls
  have ⟨rEq,rc⟩ := armOK_sound _ _ _ _ rs
  obtain ⟨u, v, ul, vr, hu, hv, lu, lv, center⟩ :=
    root_realize G ne prep cells checks a.graft hs lEq rEq lc rc ha
  obtain ⟨⟨p,ts⟩,mp,ell⟩ := get_link z join a ma
  have OK := List.all_eq_true.mp FixedData.accepted (p,ts) mp
  simp only [link,Bool.and_eq_true,beq_iff_eq] at ell
  obtain ⟨⟨⟨⟨⟨el,er⟩,eb⟩,nl⟩,nr⟩,pc⟩ := ell
  have eqp : mkProfile p.leftRoot p.rightRoot p.cap = p := by
    cases p
    simp only [mkProfile]
    congr 1
    exact eb.symm
  have cutL : p.leftRoot.length-4 = a.L.frozen.length := by omega
  have cutR : p.rightRoot.length-4 = a.R.frozen.length := by omega
  have elen : p.leftRoot.length = a.graft.root.chart.arms.left.length := by simp [el]
  have eren : p.rightRoot.length = a.graft.root.chart.arms.right.length := by simp [er]
  have mu : (pref u p.leftRoot.length).map Subtype.val = p.leftRoot := by rw [elen,ul,el]
  have mv : (pref v p.rightRoot.length).map Subtype.val = p.rightRoot := by rw [eren,vr,er]
  have H : Berstein.RightGraftCollars.profile.bans = protectedBans := rfl
  have pass : checkAll (mkProfile p.leftRoot p.rightRoot p.cap) ts = true := by simpa only [eqp] using OK
  have LU : ∀ k, Avoids (mkProfile p.leftRoot p.rightRoot p.cap)
      (((pref u k).map Subtype.val).drop (p.leftRoot.length-4)) := by
    simpa only [Avoids,cutL,mkProfile,H] using lu
  have LV : ∀ k, Avoids (mkProfile p.leftRoot p.rightRoot p.cap)
      (((pref v k).map Subtype.val).drop (p.rightRoot.length-4)) := by
    simpa only [Avoids,cutR,mkProfile,H] using lv
  exact both_of_collar p.leftRoot p.rightRoot p.cap ts pass u v hu hv mu mv LU LV
    ((Rat.cast_le.mpr (of_decide_eq_true pc)).trans ha.1) (floor.trans_le hx.1) center

#print axioms span_both
end Berstein.RightFixedJoined
