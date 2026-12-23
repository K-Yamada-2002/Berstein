import Berstein.GraphCertificateFacts
namespace Berstein.Mixed39.Cell4
open Berstein.GraphCertificate Berstein
set_option maxRecDepth 8192
set_option maxHeartbeats 6000000

def rawSide : Side := ⟨false, ⟨(1229300538999 / 2199023255552), (180545962617007 / 281474976710656)⟩, 0,
  #[⟨(75345952215829 / 281474976710656), (37672976107915 / 140737488355328)⟩, ⟨(6938718774203 / 8796093022208), (222039000774497 / 281474976710656)⟩, ⟨(19668809123725 / 35184372088832), (157350472989801 / 281474976710656)⟩, ⟨(101084581235855 / 281474976710656), (6317786327241 / 17592186044416)⟩, ⟨(124276392647921 / 281474976710656), (62138196323961 / 140737488355328)⟩, ⟨(43106071067063 / 140737488355328), (86212142134127 / 281474976710656)⟩, ⟨(90272980485003 / 140737488355328), (180545960970007 / 281474976710656)⟩], #[⟨0, false, 1, ⟨(1 / 1), (1 / 1)⟩, 0, 1⟩, ⟨1, true, 0, ⟨(65427945440415 / 281474976710656), (67486749300667 / 281474976710656)⟩, 2, 1⟩, ⟨9, true, 0, ⟨(32923279057511 / 281474976710656), (33276895390965 / 281474976710656)⟩, 3, 4⟩, ⟨3, true, 2, ⟨(20168800017863 / 281474976710656), (2521100002233 / 35184372088832)⟩, 0, 5⟩, ⟨0, false, 0, ⟨(5089231898485 / 35184372088832), (10498746826119 / 70368744177664)⟩, 2, 6⟩], #[], #[]⟩

def side : Side := (prepareSide rawSide).getD default

def localInput : Input :=
  ⟨26, 5, 281, 32, -140, 0, #[⟨(0 / 1), (1 / 32)⟩, ⟨(1 / 32), (1 / 16)⟩, ⟨(1 / 16), (3 / 32)⟩, ⟨(3 / 32), (1 / 8)⟩, ⟨(1 / 8), (5 / 32)⟩, ⟨(5 / 32), (3 / 16)⟩, ⟨(3 / 16), (7 / 32)⟩, ⟨(7 / 32), (1 / 4)⟩, ⟨(1 / 4), (9 / 32)⟩, ⟨(9 / 32), (5 / 16)⟩, ⟨(5 / 16), (11 / 32)⟩, ⟨(11 / 32), (3 / 8)⟩, ⟨(3 / 8), (13 / 32)⟩, ⟨(13 / 32), (7 / 16)⟩, ⟨(7 / 16), (15 / 32)⟩, ⟨(15 / 32), (1 / 2)⟩, ⟨(1 / 2), (17 / 32)⟩, ⟨(17 / 32), (9 / 16)⟩, ⟨(9 / 16), (19 / 32)⟩, ⟨(19 / 32), (5 / 8)⟩, ⟨(5 / 8), (21 / 32)⟩, ⟨(21 / 32), (11 / 16)⟩, ⟨(11 / 16), (23 / 32)⟩, ⟨(23 / 32), (3 / 4)⟩, ⟨(3 / 4), (25 / 32)⟩, ⟨(25 / 32), (13 / 16)⟩, ⟨(13 / 16), (27 / 32)⟩, ⟨(27 / 32), (7 / 8)⟩, ⟨(7 / 8), (29 / 32)⟩, ⟨(29 / 32), (15 / 16)⟩, ⟨(15 / 16), (31 / 32)⟩, ⟨(31 / 32), (1 / 1)⟩],
   (((((((((((Array.replicate 282 (default : QBounds)).set! 5 ⟨(9713742985347 / 140737488355328), (19427485970695 / 281474976710656)⟩).set! 7 ⟨(10106178201955 / 140737488355328), (20212356403911 / 281474976710656)⟩).set! 30 ⟨(7968212485225 / 70368744177664), (31872849940901 / 281474976710656)⟩).set! 33 ⟨(33823723340083 / 281474976710656), (8455930835021 / 70368744177664)⟩).set! 41 ⟨(39629882751833 / 281474976710656), (19814941375917 / 140737488355328)⟩).set! 44 ⟨(10513887153827 / 70368744177664), (42055548615309 / 281474976710656)⟩).set! 65 ⟨(63742179610385 / 281474976710656), (31871089805193 / 140737488355328)⟩).set! 68 ⟨(67643710939977 / 281474976710656), (33821855469989 / 140737488355328)⟩).set! 139 ⟨(137977929760125 / 140737488355328), (275955859520251 / 281474976710656)⟩).set! 140 ⟨(1 / 1), (1 / 1)⟩), #[⟨0, 1, false⟩, ⟨0, 2, false⟩, ⟨0, 3, false⟩, ⟨0, 4, false⟩], #[side]⟩

def vertices : Array Vertex := #[⟨2, ⟨(7 / 32), (13 / 32)⟩, 5, 6, 8064, 4, 8⟩, ⟨1, ⟨(1 / 32), (7 / 16)⟩, 30, 32, 16382, 5, 12⟩, ⟨2, ⟨(21 / 32), (3 / 4)⟩, 5, 6, 14680064, 12, 13⟩, ⟨3, ⟨(3 / 32), (13 / 32)⟩, 41, 43, 8184, 12, 18⟩, ⟨0, ⟨(3 / 32), (29 / 32)⟩, 65, 67, 536870904, 13, 30⟩]
def witnessPath : Path := ⟨4, [0, 1, 2, 3, 4], [6, 0, 13, 14]⟩
def selectedTypes : List (List Nat) := [[7, 8, 9, 10, 11, 12], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], [21, 22, 23], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28]]
def parentRatio : QBounds := ⟨(137977929760125 / 140737488355328), (1 / 1)⟩
def localKnots : Array ℚ := #[(0 / 1), (1 / 32), (1 / 16), (3 / 32), (1 / 8), (5 / 32), (3 / 16), (7 / 32), (1 / 4), (9 / 32), (5 / 16), (11 / 32), (3 / 8), (13 / 32), (7 / 16), (15 / 32), (1 / 2), (17 / 32), (9 / 16), (19 / 32), (5 / 8), (21 / 32), (11 / 16), (23 / 32), (3 / 4), (25 / 32), (13 / 16), (27 / 32), (7 / 8), (29 / 32), (15 / 16), (31 / 32)].push 1

/-- Kernel check of the endpoint-order/overlap part of one actual #39 path.
Does not assert mask admission, normalized analytic semantics or closedness. -/
theorem path_accepted :
    checkPath (endpointLeq side side parentRatio) localInput
      localKnots vertices witnessPath = true := by decide +kernel

theorem chosenRatioImagesFit :
    vertices.toList.all (fun v =>
      let p := localInput.pairs[v.pair]?.getD default
      let a := side.transitions[p.left]?.getD default
      let b := side.transitions[p.right]?.getD default
      mappedBinsCheck localInput 139 a b v) = true := by decide +kernel

private def ratLe (a b : ℚ) : Bool := decide (a ≤ b)

theorem selected_types_match :
    ((vertices.toList.zip selectedTypes).all fun (v, ts) =>
      ts == ((List.range 32).filter (typeSelected v.typeMask))) = true := by decide +kernel

theorem chosenChildBandsCover :
    ((vertices.toList.zip selectedTypes).all fun (v, ts) =>
      FiniteCover.check
        (fun t => let b := localInput.bands[t]?.getD default; ⟨b.lo,b.hi⟩)
        ratLe (typeSelected v.typeMask) v.band.lo v.band.hi ts) = true := by decide +kernel

/-- Conditional real coverage from the actual accepted finite successor path.
The delta and ratio hypotheses are the remaining analytic semantics here. -/
theorem path_covers_of_deltas (zl zr : Nat → ℝ) (ratio : ℝ)
    (hl : ∀ i < side.tails.size, ∀ j < side.tails.size,
      (side.delta i j).mem (zl i - zl j))
    (hr : ∀ i < side.tails.size, ∀ j < side.tails.size,
      (side.delta i j).mem (zr i - zr j))
    (hs : parentRatio.mem ratio) :
    let ev := endpointValue side side zl zr ratio
    ∀ x ∈ Set.Icc (ev (parentEndpoint ((localInput.bands[4]?.getD default).lo)))
        (ev (parentEndpoint ((localInput.bands[4]?.getD default).hi))),
      ∃ i ∈ witnessPath.vertices, i < vertices.size ∧
        x ∈ Set.Icc (ev (vertexLower localInput (vertices[i]?.getD default)))
          (ev (vertexUpper localInput (vertices[i]?.getD default))) := by
  exact checkPath_sound (endpointLeq side side parentRatio) localInput localKnots vertices
    (endpointValue side side zl zr ratio) (endpointLeq_sound side side parentRatio zl zr ratio hl hr hs)
    witnessPath path_accepted

theorem reject_no_path :
    checkPath (endpointLeq side side parentRatio) localInput
      localKnots vertices { witnessPath with vertices := [] } = false := by decide +kernel

end Berstein.Mixed39.Cell4
#print axioms Berstein.Mixed39.Cell4.selected_types_match
#print axioms Berstein.Mixed39.Cell4.chosenChildBandsCover
#print axioms Berstein.Mixed39.Cell4.path_accepted
#print axioms Berstein.Mixed39.Cell4.chosenRatioImagesFit
#print axioms Berstein.Mixed39.Cell4.path_covers_of_deltas
