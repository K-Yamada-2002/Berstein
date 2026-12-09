import RightBridgeGuardData
import RightBridgeRoots
import FixedFloorRelease

namespace Berstein.RightBridge
open Berstein.RightBridgeGuard Berstein.GuardTree Berstein.GuardCases Berstein.GuardedFamily
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.TernaryMarkovReceipt Berstein.TernaryAnnulus.WideRoot

def itemOK (I : Input) (D : Atlas) (A : ByteArray) (z : Item) : Bool :=
  if h : z.caseIndex < 2 then
    let i : Fin 2 := ⟨z.caseIndex,h⟩
    let c := caseAt i
    decide (cap i ≤ z.graft.root.physical.lo) &&
      checkWideRoot I D A (profile i c.left c.right) z.graft.root z.graft.types
  else false

def cover (I : Input) (D : Atlas) (A : ByteArray) : Bool :=
  Berstein.FiniteCover.check (fun z : Item => ⟨z.graft.root.physical.lo,z.graft.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r)) (itemOK I D A) span.lo span.hi rows

theorem bridge_sound (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (hA : ∀ i : Fin 2, checkAtlas I D (profile i (caseAt i).left (caseAt i).right) = true)
    (hR : cover I D A = true)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (9041483/2000000 : ℝ) (1808298717569/400000000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  have hx' : x ∈ Set.Icc (span.lo : ℝ) (span.hi : ℝ) := by simpa [span] using hx
  obtain ⟨z,_,hz,hm⟩ := Berstein.FiniteCover.check_sound
    (fun u : Item => ⟨u.graft.root.physical.lo,u.graft.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r)) (itemOK I D A) (fun q => (q:ℝ))
    (fun _ _ h => Rat.cast_le.mpr (of_decide_eq_true h))
    span.lo span.hi rows hR x hx'
  unfold itemOK at hz
  split at hz
  · rename_i bound
    let i : Fin 2 := ⟨z.caseIndex,bound⟩
    have hz' := Bool.and_eq_true_iff.mp hz
    have G := checkAtlas_sound I D _ (hA i)
    obtain ⟨s,l,r,hs⟩ := wide_entry G z.graft.root z.graft.types hz'.2 hm
    have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
      (of_decide_eq_true (G.bands j hj)).2.1
    let P := readyOf i (farAt i) (caseAt i) (guard_all i)
    obtain ⟨a,hd,hf,hw,ul,vr,hh⟩ := realize_of_rows P (G.transports P.ne)
      hP cells (fun g hg => .inl (hC g hg)) order s hs l r
    exact rooted_both P a hd hf hw ul vr ((Rat.cast_le.mpr (of_decide_eq_true hz'.1)).trans hm.1) hh
  · contradiction

theorem join_bridge {a : ℝ}
    (spine : Set.Icc a (9041483/2000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum)
    (upper : Set.Icc (9041483/2000000 : ℝ) (1808298717569/400000000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum) :
    Set.Icc a (1808298717569/400000000000 : ℝ) ⊆ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  Berstein.FixedFloorGuard.Icc_join (by norm_num) spine upper

#print axioms bridge_sound
#print axioms join_bridge
end Berstein.RightBridge
