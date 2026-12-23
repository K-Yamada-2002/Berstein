import W13Assemble
import W13GuardKernel

namespace Berstein.W13Receipt
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas
open Berstein.W13Assemble Berstein.W13RootData Berstein.RootBridge
open Berstein.GuardCases Berstein.Splice20

def accept (I : Input) (D : Atlas) (alive : ByteArray)
    (cells : Nat → List Cell) : Bool :=
  decide (alive.size = I.states*I.states*I.bins*I.types) &&
  checkAtlas I D w13 &&
  checkRoots I D alive w13 span roots &&
  (List.range I.states).all (fun i => SparseGraph.checkRatios (side I i)) &&
  (List.range (I.states*I.states)).all (fun g =>
    SparseGrouped.checkGeometry I alive g (cells g) || sparseGeometry I alive g (cells g))

theorem sound (I : Input) (D : Atlas) (alive : ByteArray) (cells : Nat → List Cell)
    (h : accept I D alive cells = true) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆ markovSpectrum ∩ ternaryPerronSpectrum := by
  simp only [accept,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    Bool.or_eq_true] at h
  rcases h with ⟨⟨⟨⟨_,ha⟩,hr⟩,hp⟩,hc⟩
  exact w13_interval_of_checks I D alive ha hr hp cells
    (fun g hg => (hc g hg).symm) w13_guard_receipts

#print axioms sound
end Berstein.W13Receipt
