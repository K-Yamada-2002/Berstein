import OutwardSuccessor
import OutwardRootData

namespace Berstein.OutwardGuard
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas
open Berstein.RootBridge

def acceptMarkov (I : Input) (D : Atlas) (alive : ByteArray)
    (cells : ℕ → List Cell) : Bool :=
  decide (alive.size = I.states*I.states*I.bins*I.types) &&
  checkAtlas I D profile &&
  checkRoots I D alive profile OutwardRootData.span OutwardRootData.roots &&
  (List.range I.states).all (fun i => SparseGraph.checkRatios (side I i)) &&
  (List.range (I.states*I.states)).all (fun g =>
    SparseGrouped.checkGeometry I alive g (cells g) || sparseGeometry I alive g (cells g))

theorem markov_sound (I : Input) (D : Atlas) (alive : ByteArray) (cells : ℕ → List Cell)
    (h : acceptMarkov I D alive cells = true) :
    Set.Icc (OutwardRootData.span.lo : ℝ) (OutwardRootData.span.hi : ℝ) ⊆
      TernaryMarkovReceipt.ternaryMarkovSpectrum := by
  simp only [acceptMarkov,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    Bool.or_eq_true] at h
  rcases h with ⟨⟨⟨⟨_,ha⟩,hr⟩,hp⟩,hc⟩
  let G := checkAtlas_sound I D profile ha
  intro t ht
  obtain ⟨s,l,r,mem⟩ := entry_of_roots G OutwardRootData.span OutwardRootData.roots hr ht
  have order (j : ℕ) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi := by
    have h : 0 ≤ (band I j).lo ∧ (band I j).lo ≤ (band I j).hi ∧ (band I j).hi ≤ 1 :=
      of_decide_eq_true (G.bands j hj)
    exact h.2.1
  have ne : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]
  refine ternary_of_outward_rows (G.transports ne) hp cells hc order s mem l r ?_
  have eq : (profile.cap : ℝ) = (OutwardRootData.span.lo : ℝ) := by
    norm_num [profile,OutwardRootData.span]
  rw [eq]
  exact ht.1

#print axioms markov_sound
end Berstein.OutwardGuard
