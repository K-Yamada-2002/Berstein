import W13RootData
import SparseGrouped

namespace Berstein.W13Assemble
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree
open Berstein.SemanticAtlas Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.RootBridge Berstein.W13RootData Berstein.ProfilePaths Berstein.Splice20 Berstein.Pad20

/-- W13 recognition is the same symbolic atlas and grouped graph checker
as R7, with the five separately checked overlapping physical grafts. -/
theorem w13_interval_of_checks (I : Input) (D : Atlas) (alive : ByteArray)
    (hA : checkAtlas I D w13 = true) (hR : checkRoots I D alive w13 span roots = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (hC : ∀ g < I.states*I.states,
      sparseGeometry I alive g (cells g) = true ∨
        SparseGrouped.checkGeometry I alive g (cells g) = true)
    (hG : ∀ k : Int, k ≠ 0 → ∃ enc, replay w13 (regionalCase k) enc = true) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆ markovSpectrum ∩ ternaryPerronSpectrum := by
  let G := checkAtlas_sound I D w13 hA
  intro x hx
  obtain ⟨s,sl,sr,he⟩ := entry_of_roots G span roots hR hx
  have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi := by
    have h : 0 ≤ (band I j).lo ∧ (band I j).lo ≤ (band I j).hi ∧ (band I j).hi ≤ 1 :=
      of_decide_eq_true (G.bands j hj)
    exact h.2.1
  have ne : ∀ b ∈ w13.bans, b ≠ [] := by simp [w13]
  have rev : ∀ b ∈ w13.bans, b.reverse ∈ w13.bans := by
    intro b hb
    simp [w13] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  have ht : (w13.cap : ℝ) ≤ x := by
    have eq : (w13.cap : ℝ) = (span.lo : ℝ) := by norm_num [w13,span]
    rw [eq]; exact hx.1
  refine spectra_of_prefix_roots w13 x s.arms
    (fun c : RealRow I G.model alive => x ∈ c.target) RealRow.arms ⟨s,he,rfl⟩
    (fun c hc => c.physical hc order) ?_ sl sr true ne rev w13_seam (by decide +kernel) hG ht
  intro c hc
  have step := hC c.geometry c.gbound
  have H : ∃ t : RealRow I G.model alive, PrefixPath.Extends c.arms t.arms ∧
      PrefixPath.totalLength c.arms < PrefixPath.totalLength t.arms ∧ x ∈ t.target := by
    rcases step with ha | hb
    · exact next_of_sparse (G.transports ne) hP cells c ha hc
    · exact SparseGrouped.next_of_grouped (G.transports ne) hP cells c hb hc
  obtain ⟨d,ext,grow,h⟩ := H
  exact ⟨d,h,ext,grow⟩

#print axioms w13_interval_of_checks
end Berstein.W13Assemble
