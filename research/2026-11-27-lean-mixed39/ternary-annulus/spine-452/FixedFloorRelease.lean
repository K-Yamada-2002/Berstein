import FloorNine
import FloorAtomic
import Short313Release

namespace Berstein.FixedFloorGuard
open Berstein.GuardTree Berstein.GuardCases Berstein.GuardedFamily
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.TernaryMarkovReceipt Berstein.TernaryAnnulus.WideRoot

def itemOK (choose : Bool) (guards : List GuardCase) (I : Input) (D : Atlas)
    (A : ByteArray) (z : Item) : Bool :=
  match guards[z.caseIndex]? with
  | none => false
  | some c => checkWideRoot I D A (profile choose c.left c.right) z.graft.root z.graft.types

def cover (choose : Bool) (guards : List GuardCase) (rows : List Item)
    (span : QBounds) (I : Input) (D : Atlas) (A : ByteArray) : Bool :=
  Berstein.FiniteCover.check (fun z : Item => ⟨z.graft.root.physical.lo,z.graft.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r)) (itemOK choose guards I D A) span.lo span.hi rows

theorem floor_sound (choose : Bool) (far : String) (guards : List GuardCase)
    (rows : List Item) (span : QBounds) (I : Input) (D : Atlas) (A : ByteArray)
    (cells : Nat → List Cell)
    (hk : guards.all (guardCaseOK choose far) = true)
    (hA : ∀ c ∈ guards, checkAtlas I D (profile choose c.left c.right) = true)
    (hR : cover choose guards rows span I D A = true)
    (hcap : cap choose ≤ span.lo)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  obtain ⟨z,_,hz,hm⟩ := Berstein.FiniteCover.check_sound
    (fun u : Item => ⟨u.graft.root.physical.lo,u.graft.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r)) (itemOK choose guards I D A)
    (fun q => (q:ℝ)) (fun _ _ h => Rat.cast_le.mpr (of_decide_eq_true h))
    span.lo span.hi rows hR x hx
  unfold itemOK at hz
  split at hz
  · contradiction
  · rename_i c hget
    have hmC : c ∈ guards := List.mem_of_getElem? hget
    have G := checkAtlas_sound I D _ (hA c hmC)
    obtain ⟨s, l, r, hs⟩ := wide_entry G z.graft.root z.graft.types hz hm
    have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
      (of_decide_eq_true (G.bands j hj)).2.1
    let P := readyOf choose far c (List.all_eq_true.mp hk c hmC)
    obtain ⟨a,hd,hf,hw,ul,vr,hh⟩ := realize_of_rows P (G.transports P.ne)
      hP cells (fun g hg => .inl (hC g hg)) order s hs l r
    exact rooted_both P a hd hf hw ul vr ((Rat.cast_le.mpr hcap).trans hx.1) hh

theorem nine_sound (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (hA : ∀ c ∈ Berstein.FloorNine.guards, checkAtlas I D (profile false c.left c.right) = true)
    (hR : cover false Berstein.FloorNine.guards Berstein.FloorNine.rows Berstein.FloorNine.span I D A = true)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (2234197653/500000000 : ℝ) (447197/100000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  simpa [Berstein.FloorNine.span] using floor_sound false _ _ _ _ I D A cells
    Berstein.FloorNine.guardChecks hA hR (by decide +kernel) hC hP

theorem atomic_sound (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (hA : ∀ c ∈ Berstein.FloorAtomic.guards, checkAtlas I D (profile true c.left c.right) = true)
    (hR : cover true Berstein.FloorAtomic.guards Berstein.FloorAtomic.rows Berstein.FloorAtomic.span I D A = true)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (447197/100000 : ℝ) (223607/50000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  simpa [Berstein.FloorAtomic.span] using floor_sound true _ _ _ _ I D A cells
    Berstein.FloorAtomic.guardChecks hA hR (by decide +kernel) hC hP

theorem Icc_join {S : Set ℝ} {a b c d : ℝ} (overlap : c ≤ b)
    (l : Set.Icc a b ⊆ S) (r : Set.Icc c d ⊆ S) : Set.Icc a d ⊆ S := by
  intro x hx
  by_cases q : x ≤ b
  · exact l ⟨hx.1,q⟩
  · exact r ⟨overlap.trans (lt_of_not_ge q).le,hx.2⟩

theorem joined_segment
    (older : Set.Icc (1093419197015/250000000000 : ℝ) (2234197653/500000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum)
    (nine : Set.Icc (2234197653/500000000 : ℝ) (447197/100000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum)
    (atomic : Set.Icc (447197/100000 : ℝ) (223607/50000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum)
    (short_and_annulus : Set.Icc (4472137/1000000 : ℝ) (451125527/100000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum) :
    Set.Icc (1093419197015/250000000000 : ℝ) (451125527/100000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  Icc_join (by norm_num) (Icc_join le_rfl (Icc_join le_rfl older nine) atomic) short_and_annulus

#print axioms nine_sound
#print axioms atomic_sound
#print axioms joined_segment
end Berstein.FixedFloorGuard
