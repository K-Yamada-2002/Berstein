import Short313GuardData
import AnnulusReuse

namespace Berstein.Short313Release
open Berstein.Short313Guard Berstein.GuardTree Berstein.GuardCases Berstein.GuardedFamily
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.TernaryMarkovReceipt Berstein.TernaryAnnulus.WideRoot

def bandSpan : QBounds := ⟨cap,Berstein.Short313Roots.span.hi⟩

def itemOK (I : Input) (D : Atlas) (A : ByteArray) (z : Item) : Bool :=
  match guardCases[z.caseIndex]? with
  | none => false
  | some c => checkWideRoot I D A (profile c.left c.right) z.graft.root z.graft.types

def cover (I : Input) (D : Atlas) (A : ByteArray) : Bool :=
  Berstein.FiniteCover.check (fun z : Item => ⟨z.graft.root.physical.lo,z.graft.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r)) (itemOK I D A) bandSpan.lo bandSpan.hi items

theorem capped_short313_sound (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (hA : ∀ c ∈ guardCases, checkAtlas I D (profile c.left c.right) = true)
    (hR : cover I D A = true)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (bandSpan.lo : ℝ) (bandSpan.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  obtain ⟨z,_,hz,hm⟩ := Berstein.FiniteCover.check_sound
    (fun u : Item => ⟨u.graft.root.physical.lo,u.graft.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r)) (itemOK I D A) (fun q => (q:ℝ))
    (fun _ _ h => Rat.cast_le.mpr (of_decide_eq_true h))
    bandSpan.lo bandSpan.hi items hR x hx
  unfold itemOK at hz
  split at hz
  · contradiction
  · rename_i c hget
    have hmC : c ∈ guardCases := List.mem_of_getElem? hget
    have G := checkAtlas_sound I D _ (hA c hmC)
    obtain ⟨s, l, r, hs⟩ := wide_entry G z.graft.root z.graft.types hz hm
    have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
      (of_decide_eq_true (G.bands j hj)).2.1
    let P := guardReady c hmC
    obtain ⟨a,hd,hf,hw,ul,vr,hh⟩ := realize_of_rows P (G.transports P.ne)
      hP cells (fun g hg => .inl (hC g hg)) order s hs l r
    exact rooted_both P a hd hf hw ul vr hx.1 hh

/-- Join two unchanged numerical families and the infinite 33 bridge.
This deliberately does not move the short-313 floor down to sqrt(20). -/
theorem joined_bands
    (left : Set.Icc (4472137/1000000 : ℝ) (450929088/100000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum)
    (right : Set.Icc (28183/6250 : ℝ) (451125527/100000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum) :
    Set.Icc (4472137/1000000 : ℝ) (451125527/100000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  by_cases h : x ≤ (450929088/100000000 : ℝ)
  · exact left ⟨hx.1,h⟩
  · exact right ⟨(by norm_num : (28183/6250 : ℝ) ≤ (450929088/100000000 : ℝ)).trans
      (lt_of_not_ge h).le,hx.2⟩

#print axioms capped_short313_sound
#print axioms joined_bands
end Berstein.Short313Release
