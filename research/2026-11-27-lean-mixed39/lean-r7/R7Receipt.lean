import R7Assemble

/-! The single Boolean acceptance interface for the frozen R7 release.
A command-line program may stream the strictly checked geometry receipts
rather than retain the whole tape in RAM. The mathematical theorem is
independent of the representation or production of witnesses. -/
namespace Berstein.R7Receipt
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas
open Berstein.R7Assemble Berstein.R7Entry Berstein.GuardCases Berstein.Splice20

def accept (I : Input) (D : Atlas) (alive : ByteArray)
    (cells : Nat → List Cell) : Bool :=
  decide (alive.size = I.states*I.states*I.bins*I.types) &&
  checkAtlas I D r7 &&
  checkRoot I D alive &&
  (List.range I.states).all (fun i => SparseGraph.checkRatios (side I i)) &&
  (List.range (I.states*I.states)).all (fun g =>
    SparseGrouped.checkGeometry I alive g (cells g) || sparseGeometry I alive g (cells g))

theorem sound (I : Input) (D : Atlas) (alive : ByteArray) (cells : Nat → List Cell)
    (h : accept I D alive cells = true) :
    Set.Icc (releaseLo : ℝ) (releaseHi : ℝ) ⊆ markovSpectrum ∩ ternaryPerronSpectrum := by
  simp only [accept,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    Bool.or_eq_true] at h
  rcases h with ⟨⟨⟨⟨_,ha⟩,hr⟩,hp⟩,hc⟩
  exact r7_interval_of_mixed_checks I D alive ha hr hp cells (fun g hg => (hc g hg).symm)

#print axioms sound
end Berstein.R7Receipt
