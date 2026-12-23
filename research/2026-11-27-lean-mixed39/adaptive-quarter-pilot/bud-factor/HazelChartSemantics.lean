import HazelChart
import ExactTailChartShape

namespace Berstein.HazelChart
open Berstein.ExactTailChart HallRay.ContinuedFraction
set_option maxRecDepth 100000
set_option maxHeartbeats 3000000

theorem checked_shapes : shapesCheck data = true := by decide +kernel
theorem checked_language : noBansCheck data bans = true := by decide +kernel

theorem actual_extrema {i : Nat} (hi : i < data.size) :
    (∀ (u : Nat → PartialQuotient) (s : Nat → Nat),
      s 0 = i → (∀ k, s k < data.size) →
      (∀ k, edge data (s k) (u k).val = some (s (k+1))) →
      data[i]!.lo.val ≤ value 0 u ∧ value 0 u ≤ data[i]!.hi.val) ∧
    (∀ low, ∃ (u : Nat → PartialQuotient) (s : Nat → Nat),
      s 0 = i ∧ (∀ k, s k < data.size) ∧
      (∀ k, edge data (s k) (u k).val = some (s (k+1))) ∧ value 0 u = endpoint data i low) :=
  chart_extrema_actual checked hi

theorem actual_language (u : Nat → PartialQuotient) (s : Nat → Nat)
    (hs : ∀ k, s k < data.size) (he : ∀ k, edge data (s k) (u k).val = some (s (k+1))) :
    ∀ k w, w ∈ bans → ((List.range w.length).map (fun j => (u (k+j)).val)) ≠ w :=
  paths_avoid_bans checked_language u s hs he

-- Altering a single exact endpoint coefficient or one successor must be
-- rejected by the corresponding finite test, not by a literal-file hash.
def badEndpoint : Chart := data.set! 0 {data[0]! with lo := {data[0]!.lo with a := (data[0]!.lo.a + 1/1000)}}
def badChoice : Chart := data.set! 0 {data[0]! with loChoice := 1}
def badEdge : Chart := data.set! 0 {data[0]! with next := [some 99, some 15, some 13]}
def badShape : Chart := data.set! 0 {data[0]! with shape := (0, 1)}

theorem bad_endpoint_rejected : check badEndpoint = false := by decide +kernel
theorem bad_choice_rejected : check badChoice = false := by decide +kernel
theorem bad_edge_rejected : check badEdge = false := by decide +kernel
theorem bad_shape_rejected : shapesCheck badShape = false := by decide +kernel

#print axioms checked_shapes
#print axioms checked_language
#print axioms actual_extrema
#print axioms actual_language
#print axioms bad_endpoint_rejected
#print axioms bad_choice_rejected
#print axioms bad_edge_rejected
#print axioms bad_shape_rejected
end Berstein.HazelChart
