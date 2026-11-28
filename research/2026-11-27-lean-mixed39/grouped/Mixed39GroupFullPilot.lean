import Mixed39GroupCore
namespace Berstein.Mixed39.Grouped.FullPilot
open Berstein.GraphCertificate Berstein
set_option maxRecDepth 15000
set_option maxHeartbeats 0
def rawSide : Side := ⟨false, ⟨(1229300538999 / 2199023255552), (180545962617007 / 281474976710656)⟩, 0,
  #[⟨(75345952215829 / 281474976710656), (37672976107915 / 140737488355328)⟩, ⟨(6938718774203 / 8796093022208), (222039000774497 / 281474976710656)⟩, ⟨(19668809123725 / 35184372088832), (157350472989801 / 281474976710656)⟩, ⟨(101084581235855 / 281474976710656), (6317786327241 / 17592186044416)⟩, ⟨(124276392647921 / 281474976710656), (62138196323961 / 140737488355328)⟩, ⟨(43106071067063 / 140737488355328), (86212142134127 / 281474976710656)⟩, ⟨(90272980485003 / 140737488355328), (180545960970007 / 281474976710656)⟩], #[⟨0, false, 1, ⟨(1 / 1), (1 / 1)⟩, 0, 1⟩, ⟨1, true, 0, ⟨(65427945440415 / 281474976710656), (67486749300667 / 281474976710656)⟩, 2, 1⟩, ⟨9, true, 0, ⟨(32923279057511 / 281474976710656), (33276895390965 / 281474976710656)⟩, 3, 4⟩, ⟨3, true, 2, ⟨(20168800017863 / 281474976710656), (2521100002233 / 35184372088832)⟩, 0, 5⟩, ⟨0, false, 0, ⟨(5089231898485 / 35184372088832), (10498746826119 / 70368744177664)⟩, 2, 6⟩], #[], #[]⟩
def side : Side := (prepareSide rawSide).getD default
def localInput : Input :=
  ⟨26, 5, 281, 32, -140, 0, #[⟨(0 / 1), (1 / 32)⟩, ⟨(1 / 32), (1 / 16)⟩, ⟨(1 / 16), (3 / 32)⟩, ⟨(3 / 32), (1 / 8)⟩, ⟨(1 / 8), (5 / 32)⟩, ⟨(5 / 32), (3 / 16)⟩, ⟨(3 / 16), (7 / 32)⟩, ⟨(7 / 32), (1 / 4)⟩, ⟨(1 / 4), (9 / 32)⟩, ⟨(9 / 32), (5 / 16)⟩, ⟨(5 / 16), (11 / 32)⟩, ⟨(11 / 32), (3 / 8)⟩, ⟨(3 / 8), (13 / 32)⟩, ⟨(13 / 32), (7 / 16)⟩, ⟨(7 / 16), (15 / 32)⟩, ⟨(15 / 32), (1 / 2)⟩, ⟨(1 / 2), (17 / 32)⟩, ⟨(17 / 32), (9 / 16)⟩, ⟨(9 / 16), (19 / 32)⟩, ⟨(19 / 32), (5 / 8)⟩, ⟨(5 / 8), (21 / 32)⟩, ⟨(21 / 32), (11 / 16)⟩, ⟨(11 / 16), (23 / 32)⟩, ⟨(23 / 32), (3 / 4)⟩, ⟨(3 / 4), (25 / 32)⟩, ⟨(25 / 32), (13 / 16)⟩, ⟨(13 / 16), (27 / 32)⟩, ⟨(27 / 32), (7 / 8)⟩, ⟨(7 / 8), (29 / 32)⟩, ⟨(29 / 32), (15 / 16)⟩, ⟨(15 / 16), (31 / 32)⟩, ⟨(31 / 32), (1 / 1)⟩], (((((((((((((Array.replicate 282 (default : QBounds)).set! 5 ⟨(9713742985347 / 140737488355328), (19427485970695 / 281474976710656)⟩).set! 7 ⟨(10106178201955 / 140737488355328), (20212356403911 / 281474976710656)⟩).set! 30 ⟨(7968212485225 / 70368744177664), (31872849940901 / 281474976710656)⟩).set! 33 ⟨(33823723340083 / 281474976710656), (8455930835021 / 70368744177664)⟩).set! 41 ⟨(39629882751833 / 281474976710656), (19814941375917 / 140737488355328)⟩).set! 44 ⟨(10513887153827 / 70368744177664), (42055548615309 / 281474976710656)⟩).set! 65 ⟨(63742179610385 / 281474976710656), (31871089805193 / 140737488355328)⟩).set! 68 ⟨(67643710939977 / 281474976710656), (33821855469989 / 140737488355328)⟩).set! 137 ⟨(2072188727895 / 2199023255552), (265240157170561 / 281474976710656)⟩).set! 139 ⟨(137977929760125 / 140737488355328), (275955859520251 / 281474976710656)⟩).set! 140 ⟨(1 / 1), (1 / 1)⟩).set! 142 ⟨(146423282884883 / 140737488355328), (292846565769767 / 281474976710656)⟩), #[⟨0, 1, false⟩, ⟨0, 2, false⟩, ⟨0, 3, false⟩, ⟨0, 4, false⟩, ⟨1, 1, false⟩], #[side]⟩
def vertices : Array Vertex := #[⟨2, ⟨(1 / 32), (1 / 8)⟩, 5, 6, 14, 1, 3⟩, ⟨2, ⟨(7 / 32), (13 / 32)⟩, 5, 6, 8064, 4, 8⟩, ⟨1, ⟨(1 / 32), (7 / 16)⟩, 30, 32, 16382, 5, 12⟩, ⟨2, ⟨(21 / 32), (3 / 4)⟩, 5, 6, 14680064, 12, 13⟩, ⟨3, ⟨(3 / 32), (13 / 32)⟩, 41, 43, 8184, 12, 18⟩, ⟨0, ⟨(3 / 32), (29 / 32)⟩, 65, 67, 536870904, 13, 30⟩, ⟨0, ⟨(3 / 32), (29 / 32)⟩, 65, 67, 536870904, 13, 30⟩, ⟨4, ⟨(1 / 16), (7 / 8)⟩, 137, 141, 268435452, 21, 31⟩]
def parentRatio : QBounds := ⟨(137977929760125 / 140737488355328), (1 / 1)⟩
def localKnots : Array ℚ := #[(0 / 1), (1 / 32), (1 / 16), (3 / 32), (1 / 8), (5 / 32), (3 / 16), (7 / 32), (1 / 4), (9 / 32), (5 / 16), (11 / 32), (3 / 8), (13 / 32), (7 / 16), (15 / 32), (1 / 2), (17 / 32), (9 / 16), (19 / 32), (5 / 8), (21 / 32), (11 / 16), (23 / 32), (3 / 4), (25 / 32), (13 / 16), (27 / 32), (7 / 8), (29 / 32), (15 / 16), (31 / 32)].push 1
def groups : Array Group := #[⟨⟨1/32,2/32⟩, [1], [0], []⟩, ⟨⟨4/32,29/32⟩, [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28], [1, 2, 3, 4, 5], [6, 0, 13, 14]⟩, ⟨⟨29/32,30/32⟩, [29], [6, 7], [22]⟩]
def selected : List Nat := [1, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29]

theorem all_27_assigned : assignment selected groups.toList = true := by decide +kernel
theorem arithmetic_passes :
    groups.toList.all (checkGroup (endpointLeq side side parentRatio) localInput localKnots vertices) = true := by decide +kernel
def bandOrder (a b : Nat) : Bool := decide
  ((localInput.bands[a]?.getD default).lo ≤ (localInput.bands[b]?.getD default).lo)
def used (v : Vertex) : List Nat := (List.range localInput.types).filter (typeSelected v.typeMask)
def atVertex (k : Fin 8) : Vertex := vertices[k.val]?.getD default

theorem sort_is_identity (k : Fin 8) :
    (used (atVertex k)).mergeSort bandOrder = used (atVertex k) := by
  have h : ∀ j : Fin 8, (used (atVertex j)).Pairwise (fun a b => bandOrder a b = true) := by decide +kernel
  exact List.mergeSort_of_pairwise (h k)

theorem grouped_child_bands (k : Fin 8) : checkMergedBand localInput (atVertex k) = true := by
  let v := atVertex k
  have h : ∀ j : Fin 8, let w := atVertex j
      FiniteCover.check
        (fun t => let b := localInput.bands[t]?.getD default; ⟨b.lo,b.hi⟩)
        (fun a b => decide (a ≤ b)) (typeSelected w.typeMask) w.band.lo w.band.hi (used w)
        = true := by decide +kernel
  unfold checkMergedBand
  change FiniteCover.check
      (fun t => let b := localInput.bands[t]?.getD default; ⟨b.lo,b.hi⟩)
      (fun a b => decide (a ≤ b)) (typeSelected v.typeMask) v.band.lo v.band.hi
      ((used v).mergeSort bandOrder) = true
  rw [sort_is_identity k]
  exact h k

theorem grouped_child_bins :
    vertices.toList.all (fun v =>
      let p := localInput.pairs[v.pair]?.getD default
      let a := side.transitions[p.left]?.getD default
      let b := side.transitions[p.right]?.getD default
      mappedBinsCheck localInput 139 a b v) = true := by decide +kernel
theorem missing_group_rejected : assignment selected (groups.toList.drop 1) = false := by decide +kernel

#print axioms all_27_assigned
#print axioms arithmetic_passes
#print axioms grouped_child_bands
#print axioms grouped_child_bins
#print axioms missing_group_rejected
end Berstein.Mixed39.Grouped.FullPilot
